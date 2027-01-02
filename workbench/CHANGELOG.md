# PRAYCG Workbench changelog

> This page records an earlier Workbench edition. [Current software and guides](https://github.com/hbanks87/signalbarn) · [Upgrade instructions](https://github.com/hbanks87/signalbarn/blob/v13.0.0/docs/UPGRADE.md)

## Public Alpha 12.1.0 | 1 January 2027

[Download the Windows ZIP](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip) · [Setup](docs/installation.md) · [Verification](docs/validation.md) · [Credits](../docs/attribution/alpha-12.1.0/README.md)

- Protocol Atlas brings 64 full protocols, 52 guided tasks and eight analysis presets into one searchable view. Reopen saved attempts without changing an existing protocol lock.
- The Windows x64 runtime and offline study tools support a guided P3 tour with a flat control. Full installation still downloads dependencies.
- Find matched XDF checks run identity and marker order. Confirm the stream and units before analysis. Reopen linked guided results from Analysis Forge.
- New options cover delayed ink conflict, 0/2-back target responses, matched-cue imagery, eye and jaw checks, and forearm calibration. The forearm feedback demonstration uses replay.
- Compare Sternberg response times and paired eye-state alpha estimates. Review evidence and unavailable estimates beside each result.
- The compact Cerelog route keeps US2, allows a declared error outlet with zero events and preserves both approved light channels. Verify the profile after updating.

## Public Alpha 12.0.0 | 29 December 2026

[Download for Windows](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/PRAYCG_Workbench_Public_Alpha_12_0_0.zip) · [Installation](docs/installation.md) · [Workflow](docs/workflow.md) · [All features](docs/features.md) · [Verification](docs/validation.md)

### Changes since Public 11.18.2

**Try a study without recording.** Open **Choose Protocol → Neuroscience benchmarks → Visual P3b → Demo**, then **View report**. The same library opens from **Analysis Forge → Benchmarks**. Its 47 studies use separate run folders. Existing Protocol Atlas sessions and locked plans keep their original identities.

| Development version | What changed |
| --- | --- |
| 11.19.0 | Analysis Forge shows the active analysis beside a compact status list. Controls stack in narrower windows. Added a comparison of Gamma Scalpel 1.0 scores, 2.0 screening and the regional method, with historical access and a synthetic demonstration. |
| 11.20.0 | Gamma Scalpel 3.2.0 adds comparisons at matched movie positions, separate estimates of selection and adjustment effects, regional variance and eye and muscle maps. A prior-work check helps identify repeated analyses. Fixed a resize loop in the Forge recommendations panel that could leave a completed check waiting. |
| 11.21.0 and 11.21.1 | Compact Cerelog live acquisition requires US2. Added microsecond device times, frame and counter checks, shutdown evidence, Cyton sample logs, per-channel coverage and gap displays. The combined functional pilot also uses the verified LabRecorder 1.19.0 command-line recorder. |
| 11.22.0 | Introduced eight ERP and memory tasks with separate rehearsal, recording and scoring steps. |
| 11.23.0 | Added five offline decoding studies for letter and object selection, flicker, imagined movement and executed movement. |
| 11.24.0 | Added 27 cognition and affect studies, including attention, decisions, memory, response errors and affective scenes. |
| 11.25.0 | Added six pilots for speech attention, gestures, combined EEG and EMG, covert attention, observed errors and arithmetic load. |
| 12.0.0 | Added the posterior alpha comparison, epoched EEG review, N400 derivative reproduction, documented extensions, cross-session tests, verified report comparisons and an optional EEGNet trial. |

### Recording and compatibility

- **Compact Cerelog users** need a new reviewed profile for `CERELOG_V1_EMG3_EOG2_ALS1_1K_US2`. Setup leaves board firmware untouched. Keep earlier applications, locks and recordings together. Review [the two-board procedure](docs/cerelog-bench.md) before recording.
- The compact review now accepts a correctly declared irregular transport-event stream with zero rows. Missing streams, conflicting counts and failures in continuous data still require review.
- Hardware review displays both light sources. The new default assigns primary timing to Cerelog and supplemental timing to Cyton+Daisy. A valid explicit reverse choice is preserved. Conflicting drafts require a new review.
- LabRecorder 1.19.0, the seven-film package and the original Lantern Bridge remain available. Film downloads remain optional. The public distribution keeps the project contact link in two archived templates and removes the personal email exception in two historical validators.

### Evidence and limits

All 47 synthetic benchmark workflows completed. Four Windows checks were skipped alongside 1,240 passing checks. Saved bench evidence met one relative clock target while recording integrity still required review. See [verification](docs/validation.md) for the scope of these checks. This is research software. Pilot effects, participant performance and physical onset accuracy need independent evidence.

## Public Alpha 11.18.2 | 24 December 2026

### What changed since 11.17.0

- **Simpler installation.** Open **INSTALL** to set up the Workbench, Live Monitor, hardware connectors and LabRecorder 1.19.0. Optional film packs, Zuna, additional signal tools and event validation stay off until selected. Launch the application with **START_PRAYCG**.
- **Cerelog and Cyton+Daisy.** The joint off-body procedure checks the recorder identity and all eight stream names before starting cues. A new plan records the executable, native library and expected streams. The saved XDF is checked against decoded Cerelog frames and the Cyton auxiliary channel.
- **Study review.** Research Exchange can inspect and verify local PRAYCG DATA packages. Study tools separate reports, exported calculations and synthetic recordings, highlight unavailable results and support review of external Gamma Scalpel and NUPI comparisons.
- **Analysis and visual review.** Reopen saved results, compare views on the same time interval, inspect gaps and mark exclusions while retaining original evidence. The study station adds supervised workflows for Identical Ending and Correct and Competing Relationship Recognition. Those studies require separate materials and review.
- **AI connection.** The editable OpenAI API list includes Astra 6.3 (`gpt-6.3-astra`). Availability depends on the connected account. Model selection was tested offline with simulated responses.
- **Privacy.** The public archive uses the project link in place of a personal address in two older documents. Two earlier validation scripts also drop the personal address exception. The replay test creates its own artificial input.

### What the bench test establishes

The real Windows LabRecorder recorded eight simulated streams. A six-minute rehearsal matched all 22 optical codes. The 11 held-out codes supplied 44 test edges. The 95th-percentile absolute midpoint difference was 3.59 ms. The largest bracket-inclusive difference across nine threshold pairs was 8.09 ms. These are software test results. Physical clock agreement, display latency, electrical safety and physiological quality need separate evidence. The on-body functional pilot retains its earlier recorder requirements.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.18.2) · [Installation](docs/installation.md) · [Joint bench](docs/cerelog-bench.md) · [Software validation](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/BUILD_REPORT.md) · [Credits](../docs/attribution/alpha-11.18.2/README.md)

## Public Alpha 11.17.0 | 20 December 2026

### Reopening a study

- Use [Study record](docs/study-record.md) to compare XDFs, inspect stream identities and reconnect moved files by saved fingerprint.
- Follow the locked plan through attempts, retries, interruptions and output files. A failed review clears the prior report. The local HTML and JSON summary can link measurements back to their original fields.
- Retain missing measurements and unsupported events explicitly. A complete file list alone cannot establish a usable estimate.

### Signals and timing

- EMG Monitor displays two distinct light streams alongside available eye and muscle signals. This supersedes the earlier single-light description in the bundled viewer notes.
- Timing review separates board agreement from marker-to-light delay. Check gaps, unmatched codes, event support and reference reuse before interpreting a comparison.
- The offline gamma screen audit tests whether a screening rule drops known synthetic bursts at equal retained time. It requires supported six-channel native 200 Hz data. The 125 Hz movie workflow remains separate.

### Study design and follow-up

- Review calibration and historical entries in Protocol Atlas. Compare original anchors, later selected events, alternative baselines and shared observations.
- Check materials, pilot records and next-day response order in the twelve-story relationship study. Matching investigator materials are separate. The visit log records actual return timing and interruptions.

### Validation and limits

The [build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/BUILD_REPORT.md) records 973 passing checks and four skips. Two saved wearable EEG sessions each produced eight completed analyses, four unavailable estimates and one dependency skip. The workflow reopened six time-frequency views and checked 98 listed files per session. Some operations can still pause. These checks cover software behavior on saved and synthetic inputs. Live equipment, a second computer and hosted AI remain outside this validation.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.17.0) · [Features](docs/features.md) · [Installation](docs/installation.md) · [Workflow](docs/workflow.md)

## Public Alpha 11.16.0 | 15 December 2026

Open **Live Monitor & Offline Replay → EMG Monitor → Synthetic demo**. From the same menu, choose selected live streams, a loaded recording or a local XDF. The viewer shows muscle activity alongside available EEG, EOG, light and marker tracks. It runs separately and leaves recordings unchanged.

The two compact EMG previews now keep both extremes in each occupied display bin. The previous preview lost a 20 ms synthetic burst at 20 of 40 tested starting positions. Both revised previews retained the peaks at all 40. This checks display behavior only. See the [viewer guide](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/EMG_MONITOR.md), [synthetic example](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/EMG_Demo.png) and [methods and credits](https://github.com/hbanks87/praycg-open/blob/main/docs/attribution/alpha-11.16.0/README.md).

The installer now checks the viewer dependencies. The public release retains the 11.15.0 Atlas and includes the [updated studies](https://github.com/hbanks87/praycg-open/blob/main/research/studies/README.md). [Test report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/BUILD_REPORT.md) · [Release validation](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/RELEASE_VALIDATION.json)

## Public Alpha 11.15.0 | 12 December 2026

The Protocol Atlas now offers 24 studies, 30 exploratory tasks and 10 calibrations. Fifteen tasks were retired and two older instruments remain historical. The definitions are preserved for reviewing past work. [Read all 81 decisions](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/ATLAS_REVIEW.md) or open [the research workflow](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/RESEARCH_REVIEW.md).

[Public release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.15.0) · [Test results](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/BUILD_REPORT.md) · [Research manuscripts](../research/studies/README.md)

## Public Alpha 11.14.2 | 12 December 2026

[The maintenance release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.14.2) adds recording fingerprints and detached archive checks. It corrects evidence handling for response dates, shared support, Gamma comparisons and comparator receipts. Public 11.15.0 includes these changes.

## Repository documentation — 9 December 2026

- Links Gamma Scalpel methods v1.5, CET-R v0.2 and API-A v0.1 from the project, studies, reproduction and citation indexes; adds the API-A study entrance.
- Adds the December 6 Contact anchor correction beside unchanged pilot files and links it from TSP, MRED and CET-R.
- Updates existing theory pages with dated research status and measurement limits. Later Gamma and API-A follow-ups are distinguished from the December 6 deposits.
- Reconciles bibliography and attribution navigation with Workbench 11.14.1; retains upstream method, software, optical, literary and dataset credits.
- Adds a runnable documentation checker for local links, heading targets, current release references and excluded paths, with historical documents reported separately.
- Refreshes contributor and Cerelog evidence guidance. Preserves original/core source documents, active pilot guides, published packages, stimulus companions and the parked-research exclusions.

This is a repository documentation update. Public Workbench remains 11.14.1; its binaries, signed updater, tags and release assets are unchanged.


## Public Alpha 11.14.1 — GUI responsiveness

Released 29 November 2026.

- Updates existing Running Tools rows as processes start, exit or change status, preserving selection and process controls.
- Resolves each repeated input path once per analysis snapshot. Fresh verifications continue to detect changed files and reject stale approval.
- Moves validated, atomic workspace saves to a background worker while the interface processes redraws and timers. Study edits and native dispatch wait for the durable save; errors retain the current workspace, and closing waits for completion.
- Passed 225 regression tests (one skip) and a complete saved-recording workflow with original inputs and app sources unchanged. The release validation record reports measured timings and coverage.
- Carries forward 11.14.0 features, all 234 third-party notices and the active attribution registry. Both optional stimulus packs are attached unchanged.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.14.1) · [Validation](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.14.1/RELEASE_VALIDATION.json) · [Build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.14.1/BUILD_REPORT.md)


## Public Alpha 11.14.0 — workflow reliability and study review

Released 29 November 2026.

- Repairs natural movie completion through PsychoPy's public playback API and records the runner source fingerprint.
- Identifies historical Atlas instruments, adds Literary v3 Athena compatibility, distinguishes runnable protocols from prospective orders, and explains changed extension files.
- Presents stream presence, board timing, physical-display timing and pending on-body response tests as separate hardware qualification findings.
- Adds read-only visit ledgers, standalone Identical Ending import previews, qualification records, versioned exploratory definitions, matched-time Gamma comparisons and simpler theory comparator records.
- Retains completed Analysis Forge reports alongside unavailable estimates and dependency outcomes. Carries forward the corrected Gamma, Decoder Gate, optical and upstream credits.
- Publishes the signed update offer, checksums, execution validation and both cleared stimulus companions with this release.

The exact public ZIP is **47,425,580 bytes**, SHA-256 `7cf903cce028925e36b322897f73ecca88f224d74fa6d1ae3fcdfc04552aea00`. The release validation includes a saved Athena workflow, real movie decoding/cue callbacks and the recorded regression groups. AI handoff checks used labeled offline fixtures. The native public workflow recorded a brief GUI heartbeat gap of about 2.45 seconds. On-body Cerelog qualification, human materials testing and independent-person replay need further observations.

[Download and release notes](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.14.0) · [Validation record](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.14.0/RELEASE_VALIDATION.json)

## CET-R Research Snapshot v0.1 — standard research release

On 29 November 2026, promoted the existing snapshot from prerelease to a standard GitHub research release. Its portable report, source notices, archival evidence and checksums remain identified by the original v0.1 tag. [CET-R release](https://github.com/hbanks87/praycg-open/releases/tag/cetr-research-v0.1-20261128)


## Repository documentation — 28 November 2026

- Simplifies the project README and removes the obsolete Docs reorganization/update folders and standalone ladder index.
- Moves Collections into `research/archive/collections` and updates the relative links.
- Adds 14 theory areas, eight concept guides, current algorithm interpretations and reviewed source documents.
- Updates Opto-PING and adds Gamma Scalpel's published paper and CET-R's research deposit to the study and reproduction indexes.
- Reviews NIP's attention/response distinction, MRED dissociation, Micro timing, after-state geometry, cardiac availability, and the TTI/NAST interpretation recommendations with their versioned sources.


## Public Alpha 11.13.1 — analysis and protocol credits

- Repaired the Gamma Scalpel source binding and the Muthukumaraswamy paper link in the registry and Cue-Locked Gamma report.
- Added version-specific Decoder Gate credits and tests for the generated output. The package includes a current offline citation guide. Protocol-evidence receipts can identify trial admission, Wilson intervals and stop-signal integration when those methods run.
- Added theory development pages, a versioned implementation map and the early Opto-PING redistribution review. Updated the installation, hardware and stimulus entrances.

[Attribution erratum](../docs/attribution/README.md#11130-erratum) · [Theory development](../research/theory/extensions/README.md) · [Opto-PING](../research/optoping/README.md)

## Public Alpha 11.13.0 — evidence selection and Analysis Forge

- Corrects CAI/SID source selection, quality masks before future-window calculations and full delayed A-MRED support. Recognition remains readable when encoding cannot be estimated. NIP, NAST, EET, TTI/NUPI and Peak/Resolution handoffs retain available support and reasons for unavailable inputs.
- Adds source, method version, support, shared-input relationships and report links to Results. Explanation review carries required source limitations into a separate review copy and preserves the original provider response.
- Adds Gamma Scalpel 2.1 broad-band correction, five 5-Hz and ten 2.5-Hz inspection exports, and required-reference and line-quality decisions. Continuous Autonomic can save the experimental API-A component and baseline comparisons. Zuna review adds explicit comparators and distortion diagnostics.
- Adds independent DGA item-review intake, explicit endpoint qualification, saved stimulus-delivery evidence review and start/middle/end marker-to-light diagnostics.
- Repairs exclusive Windows bundle/review publication, literal braces in analysis paths and transient DGA checkpoint-save locks. Adds `CREATE_SYNTHETIC_EXAMPLE.bat` for a clean and a short unavailable-data example.

Open **Analysis Forge** for saved-run QC, plan execution, persistent Results and linked reports. Open **Gamma Scalpel** for band inspection, **Continuous Autonomic** for the optional API-A report, or the **DGA study** window for matching item-review import. **Study design and evidence review → delivery** opens stimulus evidence review. **Hardware evidence and qualification** opens the saved marker-to-light review.

Two recent Athena recordings completed the native Forge workflow in both editions. The build report lists overlapping regression groups, unavailable module outcomes and observed interface delays. All nine weak-probe SPAR preservation cases failed their criteria. API-A construct validation, a narrow-band advantage, new Zuna inference and physical hardware qualification remain prospective work. [Release changelog](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.13.0/CHANGELOG.md) · [Build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.13.0/BUILD_REPORT.md) · [Installation and workflow](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.13.0/INSTALL_WORKFLOW.md) · [Delivery checklist](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.13.0/COMBINED_CHECKLIST.md)

## Public Alpha 11.12.0 — November research tools

- **Literary Reading and Memory Pilot v3 (Decoder Gate).** Adds a separately versioned managed pilot with Natural Reading and Comparison profiles, human-authored passages, self-paced exposure, delayed visits, explicit scoring and reviewable bundles. Earlier v1 visits retain their original instrument identity.
- **CET-R research pilot tools.** Adds a sensory calibration presenter and saved-XDF verification, plus a separate context and persistence pilot with blind scoring export and delayed-outcome analysis. The context pilot uses a separately prepared media package supplied by the operator.
- **Model evidence review.** Adds versioned records for mathematical counterexamples, synthetic recovery, observational equivalence, held-out prediction and joint cost/performance tests. Records retain failed and unavailable criteria and distinguish a completed software run from evidence for a model.
- **Combined Cerelog/Cyton pilot.** Adds portable preparation, exact equipment and source identity, deliberate operator start, cancellation and saved-data review. Recording gaps and recovery boundaries remain visible, and unsupported windows are flagged.
- **Workflow hardening.** Runs preparation and analysis in the background, writes new outputs without overwriting earlier studies, and preserves explicit cancellation outcomes and report source identity.

The build passed 1,416 core checks, with 18 skipped. Additional checks covered the two Decoder Gate profiles, CET-R tools, review panels and simulated hardware lifecycle. Physical acquisition and human outcome validation remain separate research work. [Release changelog](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.12.0/CHANGELOG.md) · [Build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.12.0/BUILD_REPORT.md) · [Installation guide](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.12.0/INSTALL_WORKFLOW.md) · [Research integration](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.12.0/RESEARCH_INTEGRATION.md)

## Included 11.11.0 changes since the 11.10.1 GitHub release

- Adds expected-versus-recorded stream review, frozen dual-ALS threshold review, and study-duration off-body qualification planning and saved evidence review.
- Adds per-channel cleaning preservation and linked cleaning/replay review, with exact recording-identity checks and authenticated paired time–frequency results.
- Adds advisory study design, behavioral outcome and follow-up review, grouped comparisons with ordinary baselines, and versioned measurement definitions.
- Adds module and study outcome explanations and explicit Zuna source, configuration and baseline evidence. Adds regression checks for source identity, split leakage, unknown counts, support masks, saved-receipt handoff and native window callbacks.

## Public Alpha 11.10.1 — combined off-body EEG and facial-signal recording

A single Workbench check records the compact Cerelog’s three EMG channels, two EOG channels and light input alongside the Cyton/Daisy’s 16 EEG channels and D12 light input. The two sensors share a screen patch. The Workbench reopens the saved XDF for review. [Release notes](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.10.1/RELEASE_NOTES.md) · [Build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.10.1/BUILD_REPORT.md)

## Public Alpha 11.10.0 — compact Cerelog and Decoder Gate

- Adds managed acquisition for the compact Cerelog profile with three EMG, two EOG and one ALS channel at 1,000 Hz. The experimental participant route records transport faults and supports separately selected companion devices.
- Adds passive comparison of two light-sensor clocks using matched events and held-out checks. Simultaneous physical Cyton/Cerelog timing qualification remains open.
- Adds the multi-visit Reading, Attention and Memory — Decoder Gate Pilot with a behavioral runner, interrupted-visit recovery, response-save retries and reviewed manual scoring. Behavioral reports can be created without an XDF. Private study bundles preserve source identity when reopened.
- Adds versioned evidence exports for Cerelog and Decoder Gate that omit raw telemetry and written answers.

The Public build records **1,028 selected checks passed and one Windows directory-symlink check skipped**. Separate evidence covers closed-capture replay, synthetic timing checks and a scripted behavioral walkthrough. See the build report for the scope of those checks. [Public release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.10.0) · [Packaged changelog](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.10.0/CHANGELOG.md) · [Build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.10.0/BUILD_REPORT.md)

## Public Alpha 11.9.2 — Results reliability and guided research workflows

[Published release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.9.2), including the cumulative 11.7, 11.8 and 11.9 changes since the prior public 11.6.0 Revision 1 release. Download **PRAYCG_Workbench_Public_Alpha_11_9_2.zip**.

- Preserves unchanged Results presentations, native layout and expanded child results during background refresh. Changes to relevant source/context/evidence/actions or the widget lifecycle still rebuild the presentation.
- Adds mutation, callback, lifecycle and no-op refresh regressions. Windows developer tests use Python-stream capture to avoid the reproduced file-descriptor-capture interaction; the installed Tcl/Tk runtime is unchanged. Synthetic fixture callbacks are cancelled before teardown, and native timing thresholds remain intact.
- Carries forward 11.9.1 SVNA/NATVIEW generator corrections, stable physiology method attribution, bounded sampling/duration roundoff handling and current protocol/catalog verification. New reports retain processing provenance; historical reports and fingerprints are preserved.
- Adds current Athena catalog/source bindings with explicit acquisition-versus-endpoint support, per-endpoint cardiac/respiration checks, verified native paired Original/Processed views and offline compact 3-EMG/2-EOG/ALS Cerelog review with separate provenance-bound exports.
- Adds the guided study/recording/synthetic-example Home paths, persistent source context, frozen same-sample comparisons, question-first navigation, read-only evidence review and explicit measurement/estimate/exploratory labels. Local Research Bundle HTML export does not upload or anonymize content; browser rendering remains unverified.
- Adds eight original research task packages with frozen materials and response evidence, recording-bound signal selections, independent short-window numerical checks, optional isolated HED validation and processing-history review. Unsupported measurements remain unavailable.
- Retains the optical-credit correction and repository attribution, signed same-edition update support, optional media, public research programs, external settings, recordings, historical results and Zuna contracts. The Public AI Assistant runs independently.

The Public build records **979 passed, 1 skipped and 10 installer-wrapper checks refused by the isolated test guard**. The refused cases remain unverified; repeated GUI qualifications overlap the selected cases and are not additional distinct passes. Fifteen synthetic data scenarios, a 1,335-check protocol/hardware contract matrix and eight-stream synthetic Athena readback supply separate bounded evidence. No fresh-machine installation, physical acquisition, real provider request, Zuna inference or browser rendering was performed for this build. The archive's original manual-build documents remain exact mirrors; the separately published signed updater companion and publication verification are described in the [release guide](docs/releases/alpha-11.9.2/README.md).

See the [packaged changelog](docs/releases/alpha-11.9.2/package/CHANGELOG.md), [build report](docs/releases/alpha-11.9.2/package/BUILD_REPORT.md), [guided workspace](docs/releases/alpha-11.9.2/package/GUIDED_WORKSPACE_11_8.md), [protocol evidence guide](docs/releases/alpha-11.9.2/package/PROTOCOL_EVIDENCE_11_7.md) and [integration guide](docs/releases/alpha-11.9.2/package/INTEGRATION_11_9.md). Software regression and scripted rehearsal do not establish physiological validity, device safety or every physical protocol/hardware combination.

## Public Alpha 11.6.0 Revision 1 — processing comparisons and report continuity

[Published release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.6.0), including the cumulative 11.5.0 changes since the prior public 11.4.1 release. Download **PRAYCG_Workbench_Public_Alpha_11_6_0_Revision_1.zip**.

- Fixes the real Windows PowerShell startup-check failure encountered during signed update preparation. Revision 1 supplies the Python probe through standard input while preserving its checks and failure exits.
- Adds paired canonical CAI/SID feature regeneration with the original reference frozen across branches and explicit feature-source mappings. Missing montage, baseline, events and temporal support remain unavailable; historical exports are not relabeled or rewritten.
- Registers processing comparisons separately from locked-plan results, with source-bound per-module explanations and explicit original/current-preview/reviewed-candidate identity.
- Clarifies current-plan versus prior-results selection, adds module-level report coverage, preserves zero-valued measurements and maps supported Gamma findings to exact evidence.
- Adds measured EMG/EOG coverage, recorded phase boundaries and explicitly matched dual-ALS timing evidence without redefining the historical Gamma proxy.
- Adds a separately authorized, bounded experimental Cerelog participant-pilot software route. Existing off-body bench evidence retains its original scope; this is not new physical-device qualification.
- Carries forward 11.5 RR timestamp/reconnect semantics, explicit ICA convergence evidence, conservative versioned SPAR preservation, bounded MATLAB fixture review, fixed-scale playback, reviewed references and paired TFR/gamma-theta comparisons.
- Retains the 11.4.1 optical-credit correction and upstream attribution, signed same-edition updates, optional media, research programs, external settings, recordings, historical results and Zuna contracts.

The build records **1,500 passed / 15 skipped selected application checks** as inherited evidence after exact application-byte comparison, plus **10 passed Revision 1 launcher checks**. These are distinct scopes; the application workflows were not all rerun for Revision 1. See the [release guide](docs/releases/alpha-11.6.0/README.md), [packaged changelog](docs/releases/alpha-11.6.0/package/CHANGELOG.md), [build report](docs/releases/alpha-11.6.0/package/BUILD_REPORT.md) and [current processing workflow](docs/releases/alpha-11.6.0/package/WORKFLOW_COMPLETION_11_6.md). Software completion does not establish physiological validity, MATLAB equivalence, neural preservation or physical hardware safety.

## Public Alpha 11.4.1 — optical credits and current citations

- Corrects required metadata for the relative-hemoglobin reference used by Optical Signal Review, restoring automatic method/software credits in new affected receipts.
- Preserves optical numerical calculations, instrument requirements, unavailable outcomes and historical results. Existing receipts are not silently backfilled.
- Updates repository attribution, the method bibliography, upstream notice navigation and current release/install links. Earlier source reviews and original scientific records retain their version-specific scope.
- Retains the 11.4.0 Signal Review, report workflow, optional media and signed same-edition update features.

See the [11.4.1 release guide](docs/releases/alpha-11.4.1/README.md), [packaged changelog](docs/releases/alpha-11.4.1/package/CHANGELOG.md), [current verification record](docs/releases/alpha-11.4.1/package/BUILD_REPORT.md) and [attribution supplement](../docs/attribution/alpha-11.4.1/README.md). This focused correction does not extend earlier device or scientific validation.

## Public Alpha 11.4.0 — Signal Review and signed updates

[Published release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.4.0), including the intervening 11.3.2 changes.

- Requires measurable event-window support, compatible declared clocks and verified selected annotation/candidate sources.
- Adds saved comparison playback, source-linked cursors and experimental delayed SPAR replay with bounded loading and cancellation.
- Hardens guided QC, analysis handoffs, background refresh, receipt finalization and report selection; stale results remain rejected.
- Binds Athena report explanations to exact result identities, hashes, values, methods and limitations.
- Adds signed same-edition updates, offline ZIP import, guarded restart and compatible previous-version recovery through Settings → Updates.
- Adds exact unchanged SPAR controls and a frozen synthetic preservation benchmark; adverse results remain disclosed.

The 11.4.0 release disclosed the inherited optical-credit metadata defect corrected in 11.4.1. Its build evidence and testing limits remain part of that release's record.

## Public Alpha 11.2.2 — workflow hardening and optional media

Historical sealed build record; [GitHub publication subsequently completed](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.2.2). The [versioned guide](docs/releases/alpha-11.2.2/README.md) and [byte-exact build report](docs/releases/alpha-11.2.2/package/BUILD_REPORT.md) record 545 unique selected targeted checks passed, zero final failures/errors/skips, and byte-verified extraction. This is not fresh hardware or scientific validation.

- Repairs catalog/core identity agreement and the resulting Materials dead end.
- Makes recorded figures and saved TFR accessible independently of unavailable advanced state estimates, with source-bound choices and local error feedback.
- Separates worker completion, descriptive support, strict endpoints and missing modality requirements in reports and guided analysis.
- Expands structured numerical evidence and scope information for the public AI Assistant; preserves original measurements and historical explanations.
- Completes governed protocol-rating handoff and repairs its credit-record launch defect; historical scoring remains explicitly post hoc where required.
- Adds an opt-in seven-film plus original Lantern installer with pinned manifests, default release URLs, local archives, storage preflight, tamper rejection and verified repeat behavior. Original Lantern media bytes are unchanged.
- Carries forward the cumulative 11.2.1 changes below and the full public research update: Opto-PING, ladders, reproduction programs, five concept guides, implementation map, bibliography and retained notices.
- Preserves existing settings, recordings, source studies, Zuna environments and prior release evidence. Private assistant technology and study records are not public release assets.

These are software and workflow improvements, not new device, timing, clinical or scientific validation. See the [combined repository update](../docs/README.md).

## Proposed Public Alpha 11.2.1 — cumulative update since 10.5.4

Prepared for review; this entry does not declare a GitHub release.

- Retains the 10.6-series Study / Prepare / Run / Analyze / Share navigation, recording/viewer controls, measured-sensor displays and detailed protocol design workflow.
- Adds the independent public PRAYCG AI Assistant for optional explanations, drafts and passive snapshots, with explicit provider requests and local receipts.
- Guides saved recordings through recommended analyses, results and dated local/AI report history.
- Adds Signal Quality & Cleaning Review and four registered modules for signal support, ECG/HRV, respiration/RSA and line-noise comparison.
- Separates Atlas recording compatibility from the intended endpoint and preserves scoped Athena channel/pair reporting when a full-montage endpoint is unavailable.
- Adds source-bound descriptive rating analysis; the private study protocol, media and participant data are excluded from Public.
- Includes runner/recording identity, replay, media preparation, interval-adjacency, report-handoff and preprocessing-isolation fixes.
- Restores prominent repository navigation to Opto-PING, documented ladders/rungs and public reproducibility materials.

See the [cumulative proposal and validation limits](docs/proposed-alpha-11.2.1.md), [package documentation](docs/releases/alpha-11.2.1/README.md) and [research update coverage](../docs/README.md). The package records 535 targeted checks; these existing receipts do not establish a fresh install, hardware retest or independent scientific replication.

## Alpha 10.5.4 — visual entry points and Athena admission packaging

- Places Visual Analysis beside Time–Frequency in Live Monitor and immediately after Analyze in the Forge.
- Repairs the recorded-XDF Visual sources dialog workflow and exposes source-selection errors.
- Adds an explicit calibration start offset from the unchanged recording origin, with versioned v1.1 experimental streaming methods and unchanged minimum valid-support requirements.
- Restores the exact retained Athena acquisition admission receipt required by Human connected profile validation.
- Audits recursive hash dependencies and runtime configuration paths in source, public layout and extracted delivery.
- Keeps admission checks intact; missing or changed evidence is rejected. Adds packaged positive and negative regression coverage.
- Preserves private-data exclusions, prior releases, all 35 scientific registry modules and the strict current-source full regression gate.
- Retains prior device evidence at its original scope; this release creates no new physical or physiological qualification.

## Alpha 10.5.3 — shared Visual Analysis

- Adds native PRAYCG 3 Review, Time–Frequency, State landscape and Timescale inspector with one source-bound cursor.
- Adds verified completed JSON attachment, recorded prefix replay and passive live feeds with explicit mapping, calibration, support and availability.
- Keeps completed CAI/NIP separate from experimental Autonomic state; raw EEG/RR leaves unsupported CAI/NIP/SID components unavailable.
- Separates gamma threshold events, fast and slower theta response availability, media landmarks and inspection bookmarks.
- Preserves original review/TFR workflows through optional cursor links and records source/method/display context.
- Provides START.bat, current offline/native engineering evidence and complete packaging without private study payloads or screenshots.
- Retains prior hardware, SDK, reconstruction and installation evidence as historical; makes no new physiological or physical timing claim.


## Alpha 10.5.2 — Gamma Scalpel 2.0 and simpler optical exploration

- Adds one governed Gamma Scalpel action with measured EEG and optional Cerelog or compatible EOG/EMG references.
- Checks participant, source, units, continuity and timing; rejects ambiguous metadata and explains missing or unusable references.
- Uses measured references for the corresponding artifact assessment, retaining EEG integrity checks and the original legacy method comparison.
- Reports original and screened gamma, retained duration and supported condition comparisons using matched portions without reusing windows.
- Limits Athena gamma outcomes to its measured TP9, AF7, AF8 and TP10 electrodes.
- Makes optical review default to the whole recording, independently of EEG QC; saves source, scope and settings with each attempt.
- Adds automatic 30-, 10- or 5-second spectral windows with matching full/screened resolution, gap handling and explicit frequency support.
- Adds reusable versioned instrument profiles and automatic recording bindings/baselines; verified profiles can enable relative HbO/HbR. The bundled Athena profile remains raw-only because required conversion facts are unresolved.
- Keeps recording selection and progress visible, with optional optical settings under Details.
- Corrects migration of saved tools from prior public Workbench folders to the current release.
- Includes complete installers, public method/workflow guides, regression evidence and checksums; original recordings and prior releases stay intact.

## Alpha 10.5.1 — Recording with cautions, Forge organization and optical/replay review

- Adds source-bound scoped Athena EEG acquisition/recording admission, separately identifying transport verification and other unvalidated capabilities.
- Makes the thirty-second signal check optional, with brief actual-data recording readiness and retained connector startup timing calibration.
- Allows finite signal-quality cautions through one Record with cautions action; saves findings for analysis and removes repeated quality confirmation/freeform override.
- Separates slow electrical baseline movement from timing uncertainty and retains actual capture, identity, units and write-failure correction requirements.
- Keeps recording purpose independent of quality; historical bench labels and evidence are preserved.
- Reorganizes Forge into Recording / Analyze / Results with persistent recording context, analysis cards, result shortcuts and one current-operation area.
- Makes eligible dedicated Muse Zuna comparison visible; keeps generated signals and hardware QC distinct.
- Enables full-rate Time–Frequency XDF replay with history rebuilding, gaps and presentation-only playback speed.
- Adds raw optical trends and slower spectra to live, replay and Forge; relative HbO/HbR requires verified source-bound metadata.
- Ships complete installers and public installation, recording, Forge, replay/optical and release documentation. Current acceptance artifacts retain their observed scope.

## Alpha 10.5.0 — Live Time–Frequency and Forge Explorer

- Adds an optional Live Time–Frequency popup using the full-resolution EEG already received by the Live Monitor. A bounded rolling spectral history supports electrode heatmaps and a rotatable three-dimensional categorical-channel view.
- Adds a separate exploratory Time–Frequency Explorer module to the Analysis Forge, retaining the selected recording, original timeline, quality evidence and actual-condition notes.
- Shares viewer controls for live and recorded data, including fixed color scales, electrode labels, source selection, visual pause, inspection and export.
- Supports continuous measured-signal exploration and eligible saved event-related results with their original estimator, baseline and trial-support information.
- Shows per-electrode accepted support, gaps and recorded quality reasons. Compatible conventional and saved Zuna derivatives retain source labels and generated-sample provenance.
- Adds compatible recording comparisons and portable interactive HTML, static-image and numerical reports with source and processing information.
- Uses independently implemented Workbench code. The upstream eeg-tfr-volume project informed the requested visual concept; its code and example recording are not bundled.
- Provides the complete installers and current source-bound validation. Historical acquisition and reconstruction qualifications keep their original scope.

## Alpha 10.4.10 — Forge quality, comparisons and consistent Zuna processing

- Exploratory full-recording reporting remains available when accepted coverage is insufficient for an outcome.
- Per-electrode and per-analysis eligibility, paired-channel windows, and separate recording-integrity, signal-quality and coverage descriptions.
- Versioned Athena QC recipe, retained prior recipe, and local artifact guards in place of blanket neighboring-window exclusion; amplitude and clipping screens remain explicit engineering choices.
- Median, variability, large-burst influence and consistent full/accepted/equal-duration recording comparisons.
- Consistent preprocessing and baseline for optional Zuna comparisons, sample-aligned generation masks and audited joins.
- Optional Zuna comparison with actual generated coverage, processing duration, distortion metrics and checked supported-device metadata.
- Actual recording-condition notes, stable recording selection and progress for long operations.
- Complete installers and fresh release validation. No change to existing recordings or prior releases.

## Alpha 10.4.9 — Cerelog off-body bench controls and bundled timing-patched recorder

- Promotes the patched 10.4.8 Workbench into a separate complete release, retaining the normal installers, 91 protocol definitions, 20 Athena editions and existing Forge/Muse workflows. Earlier releases and user studies are not merged or rewritten.
- Adds the exact Cerelog V1 **5 EMG / 2 EOG / 1 ALS** off-body recording controls through **Hardware Selection → reviewed and locked Hardware Profile → Connect & Launch**. Eight physical channels publish three signal feeds plus Timing diagnostics. Generic Home connector management does not authorize a recording.
- Requires explicit Bench Test Mode, battery-only/off-body and trusted-network/local-recording consent, an unlocked equipment session and matching run/launch/firmware/stream identities. Each recording uses a new output path and remains non-participant equipment data without task markers.
- Gives owned bench recordings a graceful-stop lifecycle, independent file-closure check and raw timing audit. Connector stop, generic force-close and session replacement remain guarded while recording or evidence finalization is unfinished. Failure evidence is preserved without claiming successful closure or timing.
- Bundles the timing-patched LabRecorder GUI and CLI, required runtime, per-binary build identity and synthetic qualification summaries. Launch rejects an unverified selection; GUI configuration is hash-bound and explicit, with AutoStart and remote control disabled and online synchronization unset. GUI remote control remains **NOT QUALIFIED**.
- Fresh settings use the bundled recorder; nonblank saved recorder selections are preserved. **Use Bundled Paths** explicitly selects the current bundle. Protocol recording through the LabRecorder GUI remains an operator action, separate from the owned Cerelog equipment recorder.
- Retains twelve synthetic recorder trials from the unchanged 10.4.8 patch build, covering both shutdown orders three times per binary. CLI evidence does not qualify the GUI, and synthetic qualification does not establish physical synchronization, electrical safety, participant approval or scientific validity. Raw generated XDF fixtures are excluded from the public Workbench; the bundled distribution note identifies the full companion archive.
- Does not change Bench Test Mode's protocol/hardware compatibility boundary. A four-channel Muse profile still cannot satisfy a sixteen-measured-channel reconstruction protocol. No automatic firmware flash, reconnect, optical alignment or cross-board synchronization approval is added.
- New 10.4.9 acceptance is source-bound offline contract/regression checking only. Copied 10.4.8 full-install, saved-recording and model acceptance remain historical; no fresh full installation, model execution, physical acquisition, manual whole-workflow or second-machine validation is claimed. Consult the current build record for exact results.
- See the [10.4.9 installation and workflow guide](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_A10.4.10).

Earlier release entries are preserved in the [complete packaged changelog](docs/releases/alpha-10.5.4/CHANGELOG.md) and the [GitHub release history](https://github.com/hbanks87/praycg-open/releases).
