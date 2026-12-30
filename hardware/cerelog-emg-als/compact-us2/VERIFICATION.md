# Compact US2 verification

**Scope** · Single-board timing, transport, software fault handling and release integrity. The physical observations came from two off-body recordings on one Cerelog V1. The publication check reused both recordings in their original order. It did not acquire new data.

## What the bench showed

| Recorded quantity | 30 seconds | 360 seconds |
| --- | ---: | ---: |
| Interrupts observed | 29,988 | 359,771 |
| Data writes attempted | 29,988 | 359,771 |
| Verified sample frames | 29,988 | 359,771 |
| Channel values checked | 179,928 | 2,158,626 |
| Min / median / max interval in µs | 995 / 1,000 / 1,005 | 994 / 1,001 / 1,006 |
| Intervals over 1,500 µs | 0 | 0 |
| Nonpositive steps | 0 | 0 |
| Unmatched attempts or untrusted bytes | 0 | 0 |

The decoder reproduced both original transport reviews. A separate fixed-width check read the CRC, timestamps, counters and all six signed 24-bit values directly from each saved packet. All values agreed. The observed frame counts reflect the measured device clock. They cannot exclude interrupts that the processor never observed.

CH5 went from a higher level to a lower level about 169 seconds into the longer recording. No light cues were logged for this run. Packet timing remained continuous, and the reason for the change is unresolved. These tests cannot establish optical response, absolute latency, cross-board alignment, electrode safety or biological signal quality.

## Software and release checks

- [16 native scenarios](evidence/native_results.json) compiled the actual sketch with simulated peripherals. These included 167 injected register-bit failures, time boundaries, partial writes, stalls and stop conditions.
- [659 offline checks](evidence/offline_checks.json) included 17 simulated USB recordings, packet loss, reordering, bit flips and interrupted sessions. The 24-hour case checked the counter range with simulated time.
- The standalone decoder and Windows serial diagnostics matched the compact backend files in the Public Alpha 12.0.0 ZIP byte for byte.
- The original private application matched the application portion of the saved board readback. Two offline links with the distributed inputs produced the same public application bytes. Esptool 5.3.1 verified the image checksum and appended digest.

## Which build was tested

| Image | SHA-256 |
| --- | --- |
| Board readback, private bench build | `a1690bc101334692dfe1fed1c01f71dff966ac3501cd6968721348cd865e6f9e` |
| Public application, offline rebuild | `d8d18ae00cb98aeb1f35fe407cc5ead7700348a44e2d4b4ba87513dcfbed531c` |

Both images contain 281,360 bytes. The 261 differing bytes are confined to two source-path prefixes, compile time and date, ELF digest, image checksum and appended digest. The executable segments match exactly. **The public rebuild has not been flashed or physically tested.** Retain the precise image identity with each run.

[Machine-readable results and byte ranges](VERIFICATION.json) · [Build instructions](BUILD.md) · [Wire format](PROTOCOL.md)
