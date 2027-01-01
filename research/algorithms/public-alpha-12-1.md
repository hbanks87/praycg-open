# From a question to a calculation

[Public 12.1.0 ZIP](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip) · [Implementation file hashes](sources-12-1.json) · [Test scope](../../workbench/docs/validation.md)

The paths below are relative to the application’s `app` folder. For each comparison, retain the input identity, units, clock, valid intervals and method version with the output.

## Supervised studies

Under `control_center/scripts/praycg_lab/`, [study visits](../protocols/pilots.md) use two different gains. Both subtract the larger model’s loss from the smaller model’s loss.

| Instrument | Outcome and method | Source |
| --- | --- | --- |
| CCRR 1.0 | Predict the intended, competing or uncertain transfer response. Compare half the sum of squared probability errors with and without the signed fit difference. The reduced model already includes mean fit and the absolute difference. | `primary.py` and `instruments.py` |
| Identical Ending | Predict a delayed choice consistent with the assigned context. Compare binary log loss with and without an early minus late gamma feature. Its unit is log power. | `ending/signals.py`, `ending/scoring.py` and `ending/model.py` |

CCRR requires at least 48 eligible rating-arm readers and at least 24 eligible rows for each of 12 stories. A reader contributes at least eight valid items. The separate competing-case coverage test asks for 16 or more observations across at least ten readers and six stories. The primary decision needs at least 1,800 valid resamples of 2,000. The promising category requires gain at least 0.010, lower bound above zero and improvement over the training-only reference.

Identical Ending averages log power over the selected channels between 30 Hz inclusive and 45 Hz exclusive. It subtracts the mean of two late two-second tiles beginning at 8 and 10 seconds from two early tiles beginning at 2 and 4 seconds. The model already includes overall and preceding gamma, theta and alpha, eye and muscle terms and behavioral controls. Review clipped channels, timestamps and coverage before accepting any gain.

## Guided studies

The `control_center/scripts/neurobench/` directory contains the task catalog, presenter, controls, decoding and exchange code. Start with `catalog.py` for the task identifier and `core.py` for the analysis entry points. Pair an injected signal with its flat control in the [guided tour](../../workbench/docs/benchmarks.md). Retain the per-task metric and support from the report. A missing estimate and a measured zero have different meanings.

## Gamma Scalpel

Under `tools/Gamma_Scalpel_v2_0/`, `regional10.py` provides the historical regional calculation. `screen20.py` and `measured_reference.py` support reference screening. `studio/position32.py`, `studio/timing32.py` and `studio/assurance32.py` support the 3.2 position and timing comparisons. The folder name alone does not identify the selected method.

Follow the [window, region and timing rules](../../workbench/docs/gamma-scalpel.md). Compare [retention and correction](../studies/gamma-scalpel/README.md) separately. The two manuscript version numbers identify studies. They do not select software modes.

[Earlier endpoint map](public-alpha-11-13.md) · [Algorithm directory](README.md) · [Timing examples](../reproducibility/timing.md)
