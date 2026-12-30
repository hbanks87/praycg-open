"""Private, observational Windows error retention for the pinned pyserial backend.

The installed backend and serial.win32 module are not modified. Each port gets
its own source-loaded backend module and win32 proxy. The proxy observes only
the ClearCommError calls already made by pyserial's in_waiting, read and
out_waiting implementations; it never makes an additional clearing call.
No nonzero flag changes the original serial method's return/exception behavior.
"""
import copy
import ctypes
import hashlib
import os
from pathlib import Path
import threading
import time
import types


SUPPORTED_PYSERIAL_VERSION = "3.5"
SUPPORTED_BACKEND_SHA256 = "17681ea9a650120c71db1aae9b8881301a40d38c47b34bb0da050e3f5bfbbe00"
EVENT_LIMIT = 256
PHASES = ("configuring", "streaming", "stopping", "closed")
CALLSITES = ("in_waiting", "read", "out_waiting", "unknown")
# These five masks are the currently documented supported ClearCommError flags.
# Any other bit remains visible numerically; it is not guessed or discarded.
FLAG_NAMES = ((0x0001, "CE_RXOVER"), (0x0002, "CE_OVERRUN"),
              (0x0004, "CE_RXPARITY"), (0x0008, "CE_FRAME"),
              (0x0010, "CE_BREAK"))
KNOWN_MASK = sum(value for value, _ in FLAG_NAMES)


class WindowsSerialDiagnosticsUnavailable(RuntimeError):
    """Do not open a device if the supported observational backend is unavailable."""


class _DiagnosticState:
    def __init__(self, provenance, event_limit):
        if type(event_limit) is not int or not 0 <= event_limit <= EVENT_LIMIT:
            raise ValueError("event_limit must be an integer between 0 and 256.")
        self.provenance = copy.deepcopy(provenance)
        self.event_limit = event_limit
        self.phase = "configuring"
        self.raw_offset = 0
        self.callsite = threading.local()
        self.calls = 0
        self.nonzero_calls = 0
        self.api_failure_calls = 0
        self.api_exception_calls = 0
        self.flags_or = 0
        self.unknown_flags_or = 0
        self.unknown_flag_calls = 0
        self.calls_by_callsite = dict.fromkeys(CALLSITES, 0)
        self.phase_counts = {phase: {"calls": 0, "nonzero_flag_calls": 0,
                                    "api_failure_calls": 0, "api_exception_calls": 0,
                                    "flags_or": 0} for phase in PHASES}
        self.flag_counts = {name: 0 for _, name in FLAG_NAMES}
        self.events = []
        self.events_dropped = 0

    def set_phase(self, phase, raw_offset=0):
        if phase not in PHASES:
            raise ValueError(f"Diagnostic phase must be one of {PHASES}.")
        if type(raw_offset) is not int or raw_offset < 0:
            raise ValueError("Raw serial offset must be a nonnegative integer.")
        self.phase, self.raw_offset = phase, raw_offset

    def observe(self, flags, *, success, queue_in=None, queue_out=None,
                native_error=None, exception_type=None):
        site = getattr(self.callsite, "value", "unknown")
        phase = self.phase
        self.calls += 1
        self.calls_by_callsite[site] += 1
        per_phase = self.phase_counts[phase]
        per_phase["calls"] += 1
        if exception_type:
            self.api_exception_calls += 1
            per_phase["api_exception_calls"] += 1
        elif not success:
            self.api_failure_calls += 1
            per_phase["api_failure_calls"] += 1
        elif not flags:
            # The frequent successful zero-flag path allocates no event and
            # makes no timestamp call, disk write or JSON serialization.
            return
        names = []
        if success and flags:
            self.nonzero_calls += 1
            per_phase["nonzero_flag_calls"] += 1
            self.flags_or |= flags
            per_phase["flags_or"] |= flags
            for value, name in FLAG_NAMES:
                if flags & value:
                    self.flag_counts[name] += 1
                    names.append(name)
            unknown = flags & ~KNOWN_MASK
            if unknown:
                self.unknown_flags_or |= unknown
                self.unknown_flag_calls += 1
        if len(self.events) >= self.event_limit:
            self.events_dropped += 1
            return
        self.events.append({
            "call_index_0based": self.calls - 1,
            "callsite": site, "phase": phase,
            "monotonic_ns": time.monotonic_ns(),
            "raw_offset_before_operation": self.raw_offset,
            "clear_comm_error_succeeded": bool(success),
            "flags": flags if success else None,
            "flags_hex": f"0x{flags:08x}" if success else None,
            "flag_names": names,
            "unknown_flags": flags & ~KNOWN_MASK if success else None,
            "driver_input_queue_bytes": queue_in if success else None,
            "driver_output_queue_bytes": queue_out if success else None,
            "native_error": native_error,
            "exception_type": exception_type,
        })

    def snapshot(self):
        streaming = self.phase_counts["streaming"]
        return copy.deepcopy({
            "schema": "cerelog_windows_serial_diagnostics_v1",
            "instrumented": True,
            "mechanism": "Per-instance private backend; existing ClearCommError calls only.",
            "backend_provenance": self.provenance,
            "phase": self.phase, "raw_offset": self.raw_offset,
            "total_clear_comm_error_calls": self.calls,
            "calls_by_callsite": self.calls_by_callsite,
            "counts_by_phase": self.phase_counts,
            "nonzero_flag_calls": self.nonzero_calls,
            "streaming_nonzero_flag_calls": streaming["nonzero_flag_calls"],
            "api_failure_calls": self.api_failure_calls,
            "streaming_api_failure_calls": streaming["api_failure_calls"],
            "api_exception_calls": self.api_exception_calls,
            "streaming_api_exception_calls": streaming["api_exception_calls"],
            "flags_or": self.flags_or, "flags_or_hex": f"0x{self.flags_or:08x}",
            "flag_counts": self.flag_counts,
            "unknown_flags_or": self.unknown_flags_or,
            "unknown_flags_or_hex": f"0x{self.unknown_flags_or:08x}",
            "unknown_flag_calls": self.unknown_flag_calls,
            "event_limit": self.event_limit, "events_retained": len(self.events),
            "events_dropped": self.events_dropped, "events": self.events,
            "offset_note": "Offset is caller-supplied bytes received before the operation; flags cannot identify an exact damaged byte.",
            "limitation": "No reported flag does not prove a healthy connection. No extra error-clearing query is made at shutdown.",
        })


class _Win32Proxy:
    def __init__(self, native, state, restore_last_error):
        self._native = native
        self._state = state
        self._restore_last_error = restore_last_error

    def __getattr__(self, name):
        return getattr(self._native, name)

    def ClearCommError(self, handle, flags_pointer, stat_pointer):
        try:
            result = self._native.ClearCommError(handle, flags_pointer, stat_pointer)
        except BaseException as exc:
            self._state.observe(0, success=False, exception_type=type(exc).__name__)
            raise
        if not result:
            # Preserve the original backend's immediately-following WinError:
            # retain the native error before logging, then restore its value.
            error = int(self._native.GetLastError())
            try:
                self._state.observe(0, success=False, native_error=error)
            finally:
                self._restore_last_error(error)
            return result
        flags = int(ctypes.cast(flags_pointer, ctypes.POINTER(self._native.DWORD)).contents.value)
        if flags:
            stat = ctypes.cast(stat_pointer, ctypes.POINTER(self._native.COMSTAT)).contents
            self._state.observe(flags, success=True,
                                queue_in=int(stat.cbInQue), queue_out=int(stat.cbOutQue))
        else:
            self._state.observe(0, success=True)
        return result


def _instrument_backend(backend, provenance, restore_last_error, event_limit=EVENT_LIMIT):
    """Instrument an already-private module; shared serial modules are never accepted."""
    state = _DiagnosticState(provenance, event_limit)
    base_serial = backend.Serial
    backend.win32 = _Win32Proxy(backend.win32, state, restore_last_error)

    class DiagnosticSerial(base_serial):
        def diagnostics_snapshot(self):
            return state.snapshot()

        def set_diagnostic_phase(self, phase, raw_offset=0):
            state.set_phase(phase, raw_offset)

        def _diagnostic_invoke(self, site, method, *args):
            previous = getattr(state.callsite, "value", "unknown")
            state.callsite.value = site
            try:
                return method(self, *args)
            finally:
                state.callsite.value = previous

        @property
        def in_waiting(self):
            return self._diagnostic_invoke("in_waiting", base_serial.in_waiting.fget)

        @property
        def out_waiting(self):
            return self._diagnostic_invoke("out_waiting", base_serial.out_waiting.fget)

        def read(self, size=1):
            return self._diagnostic_invoke("read", base_serial.read, size)

    return DiagnosticSerial


def _verified_private_backend():
    if os.name != "nt":
        raise WindowsSerialDiagnosticsUnavailable("Windows serial diagnostics require Windows; refusing an uninstrumented device.")
    import serial
    import serial.serialwin32 as original
    if serial.VERSION != SUPPORTED_PYSERIAL_VERSION or serial.Serial is not original.Serial:
        raise WindowsSerialDiagnosticsUnavailable("Only the verified pyserial 3.5 Windows Serial backend is supported.")
    path = Path(original.__file__).resolve()
    source = path.read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    if digest != SUPPORTED_BACKEND_SHA256:
        raise WindowsSerialDiagnosticsUnavailable(f"Unsupported serialwin32.py hash: {digest}; device not opened.")
    # Execute exactly the bytes just verified, avoiding a second loader read.
    backend = types.ModuleType("_cerelog_private_serialwin32")
    backend.__file__ = str(path)
    backend.__package__ = "serial"
    exec(compile(source, str(path), "exec"), backend.__dict__)
    native_path = Path(backend.win32.__file__).resolve()
    provenance = {
        "pyserial_version": serial.VERSION,
        "backend_path": str(path), "backend_sha256": digest,
        "win32_path": str(native_path),
        "win32_sha256": hashlib.sha256(native_path.read_bytes()).hexdigest(),
        "backend_source_verified": True,
        "installed_modules_modified": False,
        "clear_comm_error_reference": "https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-clearcommerror",
    }
    # Only used to preserve failure semantics; this is not a serial query and
    # does not clear driver communication flags.
    restore_error = ctypes.WinDLL("kernel32").SetLastError
    restore_error.argtypes = [backend.win32.DWORD]
    restore_error.restype = None
    return backend, provenance, restore_error


def make_serial(*args, **kwargs):
    """Same construction arguments as Serial; instrumentation failure is fatal."""
    backend, provenance, restore_error = _verified_private_backend()
    serial_type = _instrument_backend(backend, provenance, restore_error)
    return serial_type(*args, **kwargs)
