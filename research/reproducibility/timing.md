# Four questions about time

| Where can the discrepancy enter? | Test | Read |
| --- | --- | --- |
| Writing the file | Compare the submitted clock and stored fields. Could two clocks produce the same fields? | [LabRecorder timestamps 0.5](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_recovery_v0_5_ed1.pdf) |
| Fitting the clock during analysis | Compare held-out light-edge rows before and after the fit. Count events that get worse as well as the mean error. | [Timestamp smoothing 0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_smoothing_v0_1_ed1.pdf) |
| Locating a sample | Compare the supplied zero-based sample column with the nearest original and smoothed timestamps. | [SMED timing 0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/SMED_Timing_v0_3_ed1.pdf) |
| Measuring a display transition | Fit one board to the other on alternate codes. Test the retained codes and compare markers to light separately. | [Dual optical timing 0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Dual_Optical_v0_3_ed1.pdf) |

### One event, three rows

In this made-up example a marker occurs at 15 ms. The original EEG timestamps are 0, 6, 12 and 22 ms. The nearest sample is row 2. On the fitted grid 0, 5, 10 and 15 ms it is row 3. A supplied zero-based row of 1 is a third answer. The voltages never changed. In the actual SMED analysis the investigators kept file order and broke equal-distance ties at the first row.

### Optical checks by recording

| Capture | Held-out 95th percentile | Worst bracket comparison |
| --- | ---: | ---: |
| 6 November, corrected replay | 7.30 ms | 18.54 ms |
| 25 November, repeat | 5.25 ms | 18.39 ms |
| Later US2 software replay | 4.49 ms | 19.90 ms |

The first two rows use the original midpoint threshold and the worst bracket comparisons across thresholds. Each six-minute check fitted 11 odd barcodes and tested 11 even barcodes. The third row belongs to a [different equipment review](../../workbench/docs/validation.md). It retained 351 of 359 common windows. None of these comparisons identifies the absolute delay from a software marker to the screen.

For the [new bench proposal](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Bench_Protocol_v1_0_ed1.pdf), retain unmatched commands and edges and keep the barcode and flash-sequence recordings separate.

### When the same count hides different people

The [NUPI paper](../publications/README.md#nupi) used successive 30-second windows and moved their start by ten seconds. A falling signed heart-rate gap can cross zero and grow in magnitude. The exploratory rule picked five of 44 at each start. One met both definitions, four appeared only at each start and 35 met neither. That is a change in membership under a change in analysis time.

[Run the worked checks](check_examples.py) · [Materials and versions](README.md)
