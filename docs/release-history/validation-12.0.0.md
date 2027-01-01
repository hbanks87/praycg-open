# Public Alpha 12.0.0 verification

[Windows application and source](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/PRAYCG_Workbench_Public_Alpha_12_0_0.zip) · [SHA-256](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/PRAYCG_Workbench_Public_Alpha_12_0_0.zip.sha256) · [Machine-readable checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/RELEASE_VALIDATION.json) · [Changelog](../../workbench/docs/../CHANGELOG.md)

The published ZIP contains 51,444,739 bytes and 2,696 files. Its SHA-256 is `41d37eb5947abe4b358d6d5903ded3073e74548a1c49dd0c03fe55d52a1ae537`.

## What ran

| Check | Observed result | What remains open |
| --- | --- | --- |
| Simulated studies | All 47 tasks completed with 4,700 scheduled entries. The release check repeated all 47 on the publication copy and matched their expected item counts and result types. | Simulated signals, accelerated callbacks and generated answers cannot estimate human performance. |
| Report integrity | Saved reports reopened. Modified reports, unlisted ZIP members, a mismatched run identifier, an invalid time sequence and a cancelled run were rejected on their respective paths. | Authenticity, consent and dataset quality require independent review. |
| Imports and comparison | Eight synthetic FIF presets, an EEGLAB P3b fixture and marker joins on simulated XDFs. Session transfer and extension checks included rejection of a repeated session ID. | External data need independent checks of identity, units, filtering, reference and alignment. |
| N400 reference calculation | Recomputed the final CPz estimator from 282 saved pairs across five people. One timing requirement remains open. | Reprocessing raw recordings and recording a new sample are separate tests. |
| Decoders | Synthetic data included easy positive examples and noise controls. The optional CPU PyTorch route was tested separately. The basic reports remained available without it. | Hardware timing, participant generalization and real-time control remain unqualified. |
| Application and setup | The main application opened under disposable settings. Both benchmark entry points worked. Tests checked 63 setup choices and the guard for missing environments. | A fresh dependency installation on a second PC was outside this check. |
| Publication | The public file allowlist passed. The previous 11.18.2 update client accepted the signed package with the intended URL and rejected a mismatched link. | These checks concern distribution integrity. |

## Additional software checks

The Public build recorded **1,240 passes and 4 skips across 14 groups**. Skipped checks are excluded from the pass count. Publication removed a personal address from two historical templates and two validator exceptions and refreshed three integrity files. All analysis, acquisition and presentation code is byte-identical to the tested 12.0.0 build.

| Test group | Passed | Skipped |
| --- | ---: | ---: |
| Compact | 24 | 0 |
| Deploy | 65 | 0 |
| Display | 54 | 0 |
| Evidence | 62 | 0 |
| Exchange | 77 | 1 |
| Gamma | 223 | 0 |
| Hardware | 87 | 0 |
| Integration | 3 | 0 |
| Paired | 123 | 0 |
| Protocol | 72 | 0 |
| Reports | 49 | 0 |
| Response | 123 | 1 |
| Sensors | 88 | 1 |
| Workflow | 190 | 1 |

## What the saved equipment checks showed

The 45-second off-body replay had all eight expected streams and 44 common windows out of 44. An EEG sample-spacing warning remained. In the six-minute replay, 351 of 359 windows had common support. The 95th percentile of the held-out midpoint difference was 4.49 ms. The worst bracket-inclusive result was 19.90 ms. The relative timing targets were met, while the recording-integrity decision remained **review required**.

These are replays of saved evidence. They cannot establish absolute display or sound delay, electrical safety, response quality or timing on another system. Follow the [off-body procedure](../../workbench/docs/cerelog-bench.md) with your actual setup before relying on synchronization. No participant session was conducted for this release check.
