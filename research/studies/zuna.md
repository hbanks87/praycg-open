# Predicting a withheld EEG channel

A spline predicted the withheld measurements better in the first recording. Zuna did better in the second. That reversal is the main result.

| Recording | Spline error | Zuna error |
| --- | ---: | ---: |
| First, corrected full comparison | 0.675071 | 1.175655 |
| Second, full comparison | 4.190243 | 1.087064 |

Lower mean normalized squared error is better. The initial, guided and corrected analyses of the first recording reuse the same measurements. A short test on that recording favored Zuna, but the advantage disappeared over the full recording. This is why a credible comparison needs the full planned intervals and fresh data.

The target is what the electrode recorded, including any noise. Agreement with that measurement cannot establish the clean neural waveform.

[Preserved analysis tables and run history](../../Zuna/README.md) · [Methods](../../Zuna/METHODS_AND_LIMITATIONS.md)
