# Public Alpha 12.1.0 verification

[Application ZIP](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip) · [SHA-256](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip.sha256) · [Build results](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/RELEASE_VALIDATION.json) · [Previous release](../../docs/release-history/validation-12.0.0.md)

The Windows archive contains 2,721 files in 169,848,666 bytes. Its SHA-256 is `2b394ec0f52eef7295f86b0b7501b588daecd7e5a763e54f3c0545f454061529`.

## Software checks

| Check | Result |
| --- | --- |
| Guided studies | All 52 synthetic results matched the expected task counts and outcome states. Accelerated practice covered 5,180 scheduled items. |
| Offline tour | A generated P3 contrast and a flat recording tested the positive and insufficient-support paths. The exported bundle reopened. |
| Development checks | 1,240 passes and four skips in 14 groups, plus 291 Atlas checks. Three skips required link privileges and one needed a separate visual fixture. |
| Analysis Forge | Two existing recordings completed the candidate workflow. Each produced eight complete outputs, four unavailable estimates and a dependent skip. Six time-frequency datasets reopened per recording. |
| Distribution | The public file inventory, archive checksum and signed update were checked against the previous release. |

The recording replays preceded final UI and file-handling changes. Those paths were retested separately. Synthetic tasks exercise software behavior. Physical timing, human performance and transfer across computers require separate measurements.

## What the saved equipment checks showed



The 45-second off-body replay had all eight expected streams and 44 common windows out of 44. An EEG sample-spacing warning remained. In the six-minute replay, 351 of 359 windows had common support. The 95th percentile of the held-out midpoint difference was 4.49 ms. The worst bracket-inclusive result was 19.90 ms. The relative timing targets were met, while the recording-integrity decision remained **review required**.

These are replays of saved evidence. They cannot establish absolute display or sound delay, electrical safety, response quality or timing on another system. Follow the [off-body procedure](cerelog-bench.md) with your actual setup before relying on synchronization. No participant session was conducted for this release check.


## Release rehearsal

On 1 January 2027 the offline setup installed its bundled packages in a fresh directory. The launcher, Protocol Atlas, P3 example, flat control and bundle check passed. The guided tests matched all 52 expected task counts and outcome states, and accelerated practice traversed 5,180 items. These checks used generated inputs.

We also moved and renamed eight generated XDF files. All eight reopened with the original recording hash and result state. Duplicate matches, incomplete markers, unexpected markers and an incorrect run identifier exercised the rejection and disambiguation paths.
