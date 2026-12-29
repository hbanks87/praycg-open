# Use the PRAYCG Workbench

## Get the current public version

Download **PRAYCG_Workbench_Public_Alpha_12_0_0.zip** from the [Public Alpha 12.0.0 release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A12.0.0). Follow the [installation guide](docs/installation.md) to verify the download, extract it and start Control Center. Use **INSTALL** for setup and **START_PRAYCG** for normal use. Reopen **INSTALL** and choose **Create synthetic example** to try Analysis Forge. Its Results view shows each method, source and usable support.

[Feature list](docs/features.md) · [Study workflow](docs/workflow.md) · [Study record](docs/study-record.md) · [Changelog](CHANGELOG.md)

## New in this release

- **[47 neuroscience benchmarks](docs/benchmarks.md)**. Try a simulated oddball task, rehearse a protocol, attach signals to a recorded run or compare compatible results. Start with **Choose Protocol → Neuroscience benchmarks → Demo**.
- **[Gamma Scalpel 3.2](docs/gamma-scalpel.md)**. In **Analysis Forge → Analyze**, compare the same movie positions, check previous analyses and review the separate contributions of selection and adjustment. Keep historical comparisons with their original method versions.
- **[Compact Cerelog US2](docs/cerelog-bench.md)**. Review both light sources and rebuild the compact hardware profile before recording. LabRecorder 1.19.0 supports the joint check and functional pilot. The installer leaves firmware unchanged.
- **[Analysis Forge](docs/analysis.md)**. The selected analysis sits beside a compact list. Review completed reports, unavailable endpoints and usable time independently.

## Review a saved study

Open **Analysis Forge → Study record** to compare XDF files, inspect streams and reconnect a moved recording by content. Check the attempts, locked plan and output files before saving a local summary. **Timing & events** helps you distinguish agreement between two optical sensors from delay between a marker and a screen change. **Evidence & visits** checks study records and the order of delayed responses.

## Inspect a muscle signal

Open **Live Monitor & Offline Replay → EMG Monitor → Synthetic demo**. From the same menu, choose selected live streams, a loaded recording or a local XDF. The viewer shows muscle activity alongside available EEG, EOG, light and marker tracks. It runs separately and leaves recordings unchanged.

The two compact EMG previews now keep both extremes in each occupied display bin. The previous preview lost a 20 ms synthetic burst at 20 of 40 tested starting positions. Both revised previews retained the peaks at all 40. This checks display behavior only. See the [viewer guide](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/EMG_MONITOR.md), [synthetic example](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/EMG_Demo.png) and [methods and credits](https://github.com/hbanks87/praycg-open/blob/main/docs/attribution/alpha-11.16.0/README.md).

## Study review

The Study design and evidence review window supports multi-visit ledgers, standalone Identical Ending export previews, qualification records, exploratory measure definitions, matched-time Gamma comparisons and simpler theory comparator records.

The Protocol Atlas now offers 24 studies, 30 exploratory tasks and 10 calibrations. Fifteen tasks were retired and two older instruments remain historical. The definitions are preserved for reviewing past work. [Read all 81 decisions](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/ATLAS_REVIEW.md) or open [the research workflow](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/RESEARCH_REVIEW.md).

## Choose your next step

| Task | Guide |
| --- | --- |
| Install or update the application | [Installation and updates](docs/installation.md) |
| Try the synthetic example, then prepare a study | [Study workflow](docs/workflow.md) |
| Select hardware and record the required streams | [Hardware and recording support](docs/hardware-support.md) |
| Run analysis and interpret its evidence | [Analysis and interpretation](docs/analysis.md) |
| Resolve installation, recording or analysis problems | [Troubleshooting](docs/troubleshooting.md) |

## Materials, research and hardware

[Compact Cerelog and other hardware](../hardware/README.md) · [Stimulus masters](../examples/stimulus-masters/README.md) · [Lantern Bridge demonstration](../examples/bridge-demo/README.md) · [Research guides](../research/README.md)

## Changes and project records

Read the [cumulative changelog](CHANGELOG.md), [release history](../docs/release-history/README.md) and [attribution guide](../docs/attribution/README.md). The [12.0.0 build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/BUILD_REPORT.md) and [validation record](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/RELEASE_VALIDATION.json) describe the release checks.

[Development](development/README.md) · [Roadmap](roadmap.md) · [Repository home](../README.md)
