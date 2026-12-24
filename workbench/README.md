# Use the PRAYCG Workbench

## Get the current public version

Download **PRAYCG_Workbench_Public_Alpha_11_18_2.zip** from the [Public Alpha 11.18.2 release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.18.2). Follow the [installation guide](docs/installation.md) to verify the download, extract it and start Control Center. Use **INSTALL** for setup and **START_PRAYCG** for normal use. Reopen **INSTALL** and choose **Create synthetic example** to try Analysis Forge. Its Results view shows each method, source and usable support.

[Feature list](docs/features.md) · [Study workflow](docs/workflow.md) · [Study record](docs/study-record.md) · [Changelog](CHANGELOG.md)

## New in this release

Open **Research Exchange → Browse PRAYCG DATA** to verify a local package or reconnect one you moved. Use [Study tools](docs/study-tools.md) to check saved comparisons and supervised visits. The editable OpenAI API list now includes Astra 6.3.

Standard setup includes LabRecorder 1.19.0. For a compact Cerelog and Cyton+Daisy setup, follow the [new joint bench procedure](docs/cerelog-bench.md). Confirm your hardware separately from the [synthetic validation](docs/validation.md).

## Review a saved study

Open **Analysis Forge → Study record** to compare XDF files, inspect streams and reconnect a moved recording by content. Check the attempts, locked plan and output files before saving a local summary. **Timing & events** helps you distinguish agreement between two optical sensors from delay between a marker and a screen change. **Evidence & visits** checks study records and the order of delayed responses.

## Inspect a muscle signal

Open **Live Monitor & Offline Replay → EMG Monitor → Synthetic demo**. From the same menu, choose selected live streams, a loaded recording or a local XDF. The viewer shows muscle activity alongside available EEG, EOG, light and marker tracks. It runs separately and leaves recordings unchanged.

The two compact EMG previews now keep both extremes in each occupied display bin. The previous preview lost a 20 ms synthetic burst at 20 of 40 tested starting positions. Both revised previews retained the peaks at all 40. This checks display behavior only. See the [viewer guide](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/EMG_MONITOR.md), [synthetic example](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/EMG_Demo.png) and [methods and credits](https://github.com/hbanks87/praycg-open/blob/main/docs/attribution/alpha-11.16.0/README.md).

## Study review

The Study design and evidence review window supports multi-visit ledgers, standalone Identical Ending export previews, qualification records, exploratory measure definitions, matched-time Gamma comparisons and simpler theory comparator records.

The Protocol Atlas now offers 24 studies, 30 exploratory tasks and 10 calibrations. Fifteen tasks were retired and two older instruments remain historical. The definitions are preserved for reviewing past work. [Read all 81 decisions](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/ATLAS_REVIEW.md) or open [the research workflow](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/RESEARCH_REVIEW.md).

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

Read the [cumulative changelog](CHANGELOG.md), [release history](../docs/release-history/README.md) and [attribution guide](../docs/attribution/README.md). The [11.18.2 build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/BUILD_REPORT.md) and [validation record](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/RELEASE_VALIDATION.json) describe the release checks.

[Development](development/README.md) · [Roadmap](roadmap.md) · [Repository home](../README.md)
