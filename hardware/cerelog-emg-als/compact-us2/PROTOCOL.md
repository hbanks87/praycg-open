# US2 wire specification

Firmware ID `CERELOG_V1_EMG3_EOG2_ALS1_1K_US2`. V1 refers to the board. US2 is the compact wire protocol. Integers are unsigned big-endian unless otherwise stated. All ranges below include both endpoints. Every message ends in CRC-16/IBM-3740 (CCITT-FALSE) over all earlier bytes, polynomial 0x1021, initial 0xffff, no reflection, final XOR zero. The check value for ASCII 123456789 is 0x29b1.

## Session

Use UART0 at 460800 baud, 8N1, one acquisition per reset. The receiver allows boot to finish, then clears the boot output before sending P. Each 14-byte command uses bytes 0–1 ASCII CM, 2 ASCII operation, 3 version 2, 4–7 duration in seconds (1 through 86400), 8–11 nonzero session number, 12–13 CRC. Session numbers separate runs and do not authenticate a sender.

- **P** configures and verifies the ADC. The 71-byte reply has ASCII CMR and byte 2 at offsets 0–3, duration at 4–7, session at 8–11, success byte at 12, registers 0 through 23 at 13–36, 32-byte ASCII firmware identity at 37–68 and CRC at 69–70. Check every field including the session and success byte. The recorder accepts 30 or 360 seconds.
- **G** must match the prepared duration and session within 10 seconds. The board verifies registers again. Failure produces a failed configuration response and shuts down the converter. On success the board sends the start record, waits for startup conversions, enables continuous reads, establishes a new origin and attaches the falling-edge interrupt.
- **S** with the matching duration and session requests an early stop. The board also ends at the duration limit, on a data-ready stall of at least 500 ms, or on a reported failed data write. A reset is needed for another run.

The expected register bytes in address order are `3e b4 d0 e8 00 81 81 60 60 00 60 60 60 00 00 00 00 00 00 00 0f 00 00 00`. Compare ID and addresses 1–17 and 21–23. Ignore read-only CONFIG3 bit 0 and omit status/GPIO registers 18–20 from the comparison. The settings derive from the restored compact firmware. See the [ADS1299 register definitions](https://www.ti.com/lit/ds/symlink/ads1299.pdf).

## Records

All start, sample and end records are 37 bytes. CRC occupies bytes 35–36. A start has D6 A2 at 0–1, session at 2–5, duration at 6–9, readback at 10–33 and version 2 at 34.

| Sample bytes | Meaning |
|---|---|
| 0 | D6 |
| 1–3 | Unmodified ADC status, upper nibble C |
| 4–8 | Microseconds since origin, 40 bits |
| 9–12 | Observed data-ready interrupt count starting at 1 |
| 13–16 | Data write-attempt count starting at 1 |
| 17–34 | CH3, CH4, CH5, CH6, CH7, CH8 in that order, each signed 24-bit two's complement |

The ISR snapshots the time and count together under a lock. A read crossing an interrupt discards the ambiguous conversions. A read taking at least 1,000 µs from its observed interrupt, or with invalid status, is also discarded. Gaps remain in the time series. The timestamp records interrupt service time with microsecond resolution. Interrupt latency, ADC filter delay and oscillator drift remain relevant. See the [ESP Timer reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/esp_timer.html).

| End bytes | Meaning |
|---|---|
| 0–1 | D6 E2 |
| 2–5 | Session |
| 6–10 | Device elapsed microseconds |
| 11–14 | Total observed data-ready interrupts |
| 15–18 | Total data write attempts |
| 19–22 | Interrupts skipped before SPI service |
| 23–26 | Edges discarded during ambiguous or late SPI reads |
| 27–30 | Invalid ADC status count |
| 31–33 | Worst observed interrupt-to-read-completion lag in µs, saturates at 0xffffff |
| 34 | Stop code 0 duration reached, 1 stall, 2 UART write failure, 4 early stop. Bit 6 flags pending in-range data at normal shutdown. Bit 7 flags failed final register verification. |

For a complete run reconcile interrupts with write attempts + skipped + ambiguous/late + invalid + pending. One pending edge at or beyond the cutoff is allowed. No pending in-window edge is cleared silently. Check for a missing first or last sample, even if the remaining counters are consecutive.

## Interpreting a gap

- If the data-ready count advances by more than the write count, the board observed edges without submitting samples. Use the end counts to classify the discarded conversions.
- A jump in the write count means an attempted record is absent from the accepted sequence. Corruption, serial transport and reader losses are possible. The UART driver reports local acceptance. It cannot confirm PC delivery. See [ESP-IDF UART](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/uart.html).
- A timestamp gap with both counters consecutive can indicate an unobserved interrupt or an acquisition delay. No software counter can count an interrupt it never received.
- The decoder preserves arrival order. After misalignment it requires a second CRC-valid record or a matching end. Untrusted bytes, discontinuities, register faults and incomplete sessions are reported. Boundaries include the retained samples beside a gap. There is no gap filling or uniform retiming.

Keep device time as integer µs until clock mapping. The offline adapter uses seconds since the device origin. For synchronized streams, map the difference from a device anchor into a measured common time base and retain the original values. Do not treat the device origin, diagnostics receipt clock or a single host arrival as a shared hardware clock. Nominal scaling uses a 4.5 V reference and 8,388,607 positive counts. EMG and EOG are in µV and CH5 is in volts at the ADC input.

