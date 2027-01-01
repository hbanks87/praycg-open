# Cerelog V1 compact US2 firmware

**For PRAYCG Workbench Public Alpha 12.0.0 and 12.1.0** · 3 EMG, 2 EOG and 1 light channel · 1,000 samples/s nominal

[Download the US2 firmware kit](https://github.com/hbanks87/praycg-open/raw/refs/heads/main/hardware/cerelog-emg-als/compact-us2/PRAYCG_Cerelog_V1_US2.zip) · [Checksums](SHA256SUMS.txt) · [Sketch](firmware/Cerelog_V1_EMG3_EOG2_ALS1_1k_US2/Cerelog_V1_EMG3_EOG2_ALS1_1k_US2.ino) · [Bench results](VERIFICATION.md) · [Build and relink](BUILD.md)

## Check the board before changing anything

V1 is the eight-channel Cerelog board. US2 is the firmware protocol. The Workbench compact connector checks the exact identity `CERELOG_V1_EMG3_EOG2_ALS1_1K_US2` and ADC registers. **If your board already runs the verified US2 build, leave it in place.** The Workbench installer never flashes a board.

The earlier compact build ends in `_1K_V1`. It has the same electrode layout and a different packet format. Use its original reader for recordings made with that build. The four-EMG and five-EMG profiles, Cerelog 16 and other boards require their own firmware.

| Board inputs | Role | Gain |
| --- | --- | --- |
| CH1 and CH2 | Disabled and internally shorted | — |
| CH3 and CH4 | Left and right temporalis EMG | 24 |
| CH5 | Divided ALS-PT19 light input | 1 |
| CH6 | Right frontalis EMG | 24 |
| CH7 and CH8 | Horizontal and left vertical EOG | 24 |

## What changed

US2 timestamps the data-ready interrupt in integer microseconds. Each 37-byte record carries the six measurements, ADC status, an interrupt counter, a write-attempt counter and a CRC. The two counters help distinguish skipped conversions from missing packets. The reader retains discontinuities. A faster timestamp counter alone cannot establish absolute display time or synchronize another board.

- [Wire specification](PROTOCOL.md) and [Python decoder](us2.py). Use 460800 baud throughout the session.
- [Standalone Windows reader](capture.py). This records a single off-body board locally for 30 or 360 seconds. It does not flash the board or create a Workbench session.
- [Workbench setup and two-board check](https://github.com/hbanks87/praycg-open/blob/main/workbench/docs/cerelog-bench.md). Use the Workbench connector separately from the standalone reader.

## What the download contains

The ZIP includes a **281,360-byte application image** inside `application/`, the sketch, matching reader, offline tests, notices, library source and relink inputs. The published application was rebuilt to remove local build paths and verified offline. The separate board-tested image remains private. Both use the same sketch and executable segments. [See exactly what differed](VERIFICATION.md).

This is an experimental, off-body engineering package. Keep electrodes disconnected during firmware and bench work. The application image belongs only in a verified application partition. **Never write it at address zero.** It contains no bootloader, partition table, factory backup or recovery image. Confirm the board, partition layout, recovery procedure and a private backup before considering a firmware change. Stop if any of those are unknown. The bench evidence cannot establish participant safety or physiological validity.

[Source credits and license notices](LICENSE_NOTICE.md) · [Verification data](VERIFICATION.json) · [Linked components](LINKED_INPUTS.json)
