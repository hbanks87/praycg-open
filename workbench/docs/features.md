# Public Workbench 11.18.2 features

[Download](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.18.2) · [Install](installation.md) · [Walk through a study](workflow.md) · [Changes](../CHANGELOG.md)

Use the Workbench locally on Windows. Pick a starting point based on the question you need to answer.

| I want to… | Start here | What to look for |
| --- | --- | --- |
| Learn without equipment | Synthetic example or EMG Monitor demo | A known 10 Hz signal, a short recording with an unavailable estimate, or a brief muscle burst |
| Plan an experiment | Protocol Atlas and materials | Task requirements, compatible inputs, preparation, stimulus fingerprints, readiness and history |
| Check connected equipment | Hardware profiles and preflight | Actual stream identities, rates, units, markers and optical timing where available |
| Inspect signals | Live Monitor & Offline Replay | Channel selections, replay controls, EMG detail and two distinct optical streams |
| Analyze a recording | Analysis Forge or Analyze a recording | Required quality checks, recommended or custom analysis plans, dependencies and module reports |
| Audit a previous session | Study record | File identity, attempts, saved results, missing evidence and an exportable summary |
| Review an experiment | Evidence & visits | Timing, comparator choices, shared observations, visit order and follow-up records |
| Share work | Research Exchange | Bundle contents, exclusions, analysis history and file ledger |

## Changes in 11.18.2

- Use **INSTALL** for standard setup, repair, optional components and the synthetic example. Use **START_PRAYCG** for daily work.
- Run the [compact Cerelog and Cyton+Daisy off-body check](cerelog-bench.md) with LabRecorder 1.19.0. Compare saved channels, check stream completeness and examine held-out optical edges.
- Inspect PRAYCG DATA packages in Research Exchange. The [study tools](study-tools.md) cover saved evidence, supervised visits and external comparison results.
- Select Astra 6.3 as an OpenAI API model when available for your account. Saving a model ID does not send your recording.

## Design and acquisition

- The [Protocol Atlas](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/ATLAS_REVIEW.md) offers 24 studies, 30 exploratory tasks and 10 calibrations. Readiness & history preserves 15 retired tasks and two historical instruments. Listing a task does not validate its hypothesis.
- Prepare the required materials, inspect their fingerprints and review the chosen runner configuration. The [film packages](../../examples/stimulus-masters/README.md) are optional. The protocol builder supports human review of structured AI proposals.
- [Hardware routes](hardware-support.md) include EEG, muscle, eye, cardiac, respiration, optical and event streams. The exact device and software determine which signals are present. Verify each outlet in LabRecorder before recording.
- Use [EMG Monitor](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/EMG_MONITOR.md) for live or saved traces, burst inspection, marker navigation and reference comparisons. Two light tracks can share a display. Use timing evidence to assess alignment.

## Analysis and evidence

- [Analysis Forge](analysis.md) covers run integrity and event timing, signal quality and line noise, preprocessing comparisons, spectra, time-frequency views, event-related analysis and exploratory modules. Available analyses depend on the recording, task and usable data.
- [Study record](study-record.md) checks a moved recording against a saved fingerprint, separates unavailable estimates from failed attempts, checks output files and saves a local HTML and JSON review. A source map links supported fields to original reports.
- Review event support, timing gaps, shared references, movie comparisons and alternative explanations. The optional gamma audit measures selection effects with a planted signal on supported native 200 Hz EEG. It makes no changes to the recording.
- The relationship study tools audit materials, pilot responses and return order. An investigator supplies the matching schedule and answers. They must keep those files separate from public examples.

## Reporting and exchange

Read module reports and the local summary before requesting optional AI commentary. A hosted explanation requires separate configuration and authorization. Optional Zuna reconstruction is an experiment with its own setup and limitations. Keep the observed signal for comparison.

Review the bundle contents, consent and redistribution rights before export. A report can identify someone even without raw data. The [build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/BUILD_REPORT.md) explains the software checks and their limits. This alpha is for research use.
