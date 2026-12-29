# Public Workbench 12.0.0 features

[Get the Windows ZIP](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/PRAYCG_Workbench_Public_Alpha_12_0_0.zip) · [Installation](installation.md) · [Workflow](workflow.md) · [Changelog](../CHANGELOG.md) · [Test results](validation.md)

The Workbench supports study design, synchronized recording, signal review, analysis and research exchange on Windows. You can explore the application with synthetic data or start from an existing recording.

## Choose a starting point

| Goal | Open | What you can do |
| --- | --- | --- |
| Learn without devices | **Choose Protocol → Neuroscience benchmarks → Demo** | Inspect simulated events, a result and a report for one task. |
| Check the complete analysis route | **INSTALL → Create synthetic example** | Compare a programmed 10 Hz signal with a shorter recording that lacks support for an estimate. |
| Run a protocol | **Protocol Atlas** | Review requirements, prepare materials, confirm the equipment and lock the session. |
| Review a recording | **Analysis Forge** | Inspect streams, check quality, select a plan, run supported analyses and reopen reports. |
| Inspect a contraction, blink or flash | **Live Monitor & Offline Replay → EMG Monitor** | Zoom into a shared time range and inspect signals and markers together. |
| Inspect a prior result | **Study record** | Check the source recording, attempts, outputs, exclusions and evidence for the result. |
| Compare research packages | **Research Exchange → Browse PRAYCG DATA** | Verify the contents and see which analyses a local package can support. |

## Two ways to run a study

**Protocol Atlas** has 24 studies, 30 exploratory tasks and 10 calibrations in the active catalog. Readiness and history retain 15 retired tasks and two historical instruments for older work. The [Atlas review](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/ATLAS_REVIEW.md) records the decisions. Compatibility depends on the selected equipment, the task and any required materials.

**Neuroscience benchmarks** is a separate library of 47 pilot workflows. [The complete task index](benchmarks.md) lists every study, schedule size, channel requirement and source. The benchmark workspace has its own plans, markers and reports. It does not arm the main protocol runner.

| Benchmark family | Count | Examples |
| --- | ---: | --- |
| Event-related potentials (ERP) | 13 | Visual and auditory oddballs, N400, P600, memory, feedback, anticipation and spatial attention |
| Behavior | 22 | Stroop, sustained attention, switching, paired associates, working memory, perspective, delay discounting and regulation |
| Offline decoding | 11 | Letter and object targets, executed and imagined movement, frequency tags, competing speech, gestures, EEG plus EMG and workload |
| Resting spectral power | 1 | Eyes-open and eyes-closed posterior alpha at O1 and O2 |

Each benchmark offers generated demonstration data and a practice route. Replication uses Lab Streaming Layer (LSL) markers recorded with the required signals. The workflow preserves the schedule seed, run identity, events and results. Extensions record a change and the original plan fingerprint.

### Compare and reproduce

- Read epoched MNE FIF or EEGLAB SET files with editable P3b, N400, N170, MMN, ERN, N2pc, LRP and P600 presets. Imported epochs retain their existing preprocessing assumptions.
- Recompute the paired N400 endpoint from compatible prepared tables and arrays. Compare the result with the recorded inclusion rules and electrode identity.
- Compare two compatible report ZIPs, or train a baseline on one session and evaluate the second. Inspect retained trials, shuffled labels and any available artifact channels.
- Try an optional EEGNet comparison with separately installed PyTorch. Retain the simpler model results. These are offline classifiers. There is no real-time device control.

## Study design, stimuli and session control

- Separate workspaces, equipment sessions and run identities. Review protocol requirements, setup choices, sources and session locks before launch.
- Prepare and fingerprint stimuli. Choose the optional [seven-film collection or original Lantern Bridge](../../examples/stimulus-masters/README.md) in setup when a protocol needs them. Keep the exact stimulus edition and preparation records.
- Develop a structured protocol proposal in the AI Protocol Builder. Export an input pack, review returned material and check compatibility before accepting an extension. Imported suggestions need review before execution.
- Inspect equipment status, required streams, timing evidence and recording destination. Distinguish off-body rehearsals from participant recordings. Keep incomplete sessions and launch history for troubleshooting.

## Acquisition, timing and replay

- Select a [hardware route](hardware-support.md) for EEG, EMG, EOG, cardiac, respiration, optical or event data. Direct connectors, external LSL publishers and catalog-only entries have different support levels. Check the actual outlet metadata and units.
- Use supported OpenBCI Cyton+Daisy, compact Cerelog, Muse S Athena, Polar and Vernier routes as appropriate. Inspect which channels the selected configuration really records. Sampled heart rate alone cannot supply beat-to-beat variability.
- Record selected outlets to XDF using LabRecorder 1.19.0. The [compact two-board procedure](cerelog-bench.md) checks stream identity, frame evidence, native timestamps, usable windows, both light tracks and held-out barcode edges.
- Use live views and saved replay with channel selection, transport controls and linked signal views. [EMG Monitor](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/EMG_MONITOR.md) shows raw and filtered traces, spectra, RMS, marker navigation and short bursts alongside available reference channels. Inspect gaps before measuring a response.

## Analysis Forge

- **Quality and planning** cover run integrity, event timing, EEG signal quality, line noise, eligible methods, dependencies and a locked analysis plan. Review incomplete or unavailable endpoints separately from completed calculations.
- **Visual and numerical review** includes spectra, time-frequency and event-related responses, preprocessing comparisons and exploratory modules when the source supports them. Inspect the EEG recipe, channel map, intervals, reference and exclusions.
- **Signal Quality & Cleaning Review** compares original, candidate and removed signals. Review discontinuities, exclusions and support by channel. [The signal guide](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/SIGNAL_REVIEW_GUIDE.md) explains the available methods and optional dependencies.
- **Gamma Scalpel** retains 1.0 scoring, 2.0 screening and historical plans alongside [3.2 regional comparisons](gamma-scalpel.md). Inspect independent calibration, eye and muscle associations, retained movie positions, timing shifts, variance, sensitivity to frequency resolution and prior analyses. A remaining contrast alone cannot establish its neural origin.
- **Study record** checks file fingerprints, reconnects a moved recording and links attempts to results. Review timing, alternative explanations, shared observations and follow-up visits in [study review](study-record.md) and [study tools](study-tools.md).

## Reporting, privacy and maintenance

- Review per-module reports, local explanations, a consolidated summary, source tables and method credits. The PRAYCG AI Assistant offers a guided recording workflow. Review the proposed evidence and authorize any external provider request separately. Local analyses and benchmark demos work without a provider.
- Use Research Exchange for study bundles, file ledgers and local PRAYCG DATA packages. Choose deliberately whether to include telemetry. A benchmark ZIP includes events and responses even when raw waveforms are absent. Review consent and identifiers before sharing.
- Setup includes the application, Live Monitor, supported hardware connectors and LabRecorder. Optional film packs, signal tools, event validation and Zuna reconstruction can be selected separately. Verify observed electrodes independently of reconstructed channels.
- Use **Settings → Updates** to check for signed Public updates, import a signed local ZIP or restore a previous installation. Keep old recordings and their method versions together.

[Read the workflow](workflow.md) · [Analysis details](analysis.md) · [Troubleshooting](troubleshooting.md) · [Methods and attribution](../../docs/attribution/alpha-12.0.0/README.md)
