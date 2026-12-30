# Compact US2 credits and distribution

**Cerelog Inc., 2025.** The PRAYCG sketch derives from the [Cerelog V1 special differential firmware](https://github.com/Cerelog-ESP-EEG/ESP-EEG/blob/af1a56e0127e71606afdc7e7ddf0ca831715e09c/firmware/other/V1_special_differential_fw/V1_special_differential_fw.ino) through the PRAYCG compact and diagnostic revisions. The [upstream license](https://github.com/Cerelog-ESP-EEG/ESP-EEG/blob/af1a56e0127e71606afdc7e7ddf0ca831715e09c/LICENSE) designates the firmware directory MIT and includes a literal placeholder for part of that text. The [original notice](notices/CERELOG_UPSTREAM_LICENSE.txt) is preserved as supplied. The [standard MIT reference](notices/MIT_STANDARD_REFERENCE.txt) is separate. Cerelog's hardware and schematic terms remain distinct. No PCB layouts or schematic files are supplied.

**Hoyt Banks, PRAYCG, 2026.** The [project license](notices/PRAYCG_REPOSITORY_LICENSE.md) covers original PRAYCG contributions under its stated terms. US2 adds integer interrupt timestamps, separate interrupt and write counts, session and register checks, a revised wire format, the matching decoder and simulated fault tests. This is a project adaptation. No manufacturer endorsement is implied.

## Compiled application

The [downloadable kit](https://github.com/hbanks87/praycg-open/raw/refs/heads/main/hardware/cerelog-emg-als/compact-us2/PRAYCG_Cerelog_V1_US2.zip) includes the actual application, corresponding Arduino ESP32 core and SPI source, replaceable objects, build settings, link recipes, `RUNTIME.md` and `runtime-notices/`. Keep these together. [Build and relink instructions](BUILD.md) explain how to use modified libraries. The linker inventory covers 45 inputs and 335 contributing object entries in the six serialized image segments. [Linked inputs](LINKED_INPUTS.json) · [Toolchain versions and checksums](TOOLCHAIN.json)

The core and SPI library carry their own [LGPL terms](https://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html). The ESP-IDF, Xtensa, FreeRTOS, C and C++ runtimes and other linked components retain their own licenses and notices. The separately installed Python, NumPy, pySerial and compiler tools remain under their own terms.

When reporting an acquisition, identify PRAYCG compact US2, the application hash, the Cerelog V1 board, the firmware source revision, the decoder or Workbench version and the clock mapping used. Record local changes separately.
