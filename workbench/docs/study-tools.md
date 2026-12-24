# Studies, visual review and the DATA catalog

## Start with the task

| What you have | Where to start |
| --- | --- |
| A PRAYCG DATA ZIP | Research Exchange → Browse PRAYCG DATA |
| An older Research Bundle | Research Exchange → Import & reanalyze |
| A recording and marker stream | Analysis Forge → Visual Analysis → Linked timeline & studies |
| A locked analysis with saved results | Analysis Forge → Study record → Check receipts |
| A Gamma Scalpel 2.5 result folder or NUPI tables | Study record → Study tools → Measurements |
| A new multi-visit pilot | Study tools → Study visits |
| A question about what a model will see | AI Assistant → Preview AI evidence and size |

Choose the **Results folder** button to locate the latest derivative. A workspace uses its analysis folder. A review without a workspace asks for a destination. These folders can contain sensitive files. Keep them outside public archives.

### 1. Open a study offline

The included index describes the four types of Contact attachments. No participant XDF, movie or participant response table is distributed. A local candidate can be checked with **Connect ZIP** if its hash matches. **Refresh public index online** is optional. **Download** is available only for authorized releases with a public attachment URL. If a release is withdrawn or unavailable, its catalog actions are disabled when the new index is loaded. The offline index cannot detect changes that occurred since its last refresh.

A generated-data package supports synthetic replay and rebuilding the features, scores, integrals, contrasts, candidates and quality tables from its simulated recording. The aggregate package checks three means and two differences from exported totals. Those calculations do not reanalyze a person’s EEG. The two Research Bundles open their reports as text. Imported scripts and HTML are never launched. A checksum ties a file to the selected index. It cannot establish the truth of a study.

Choose **Yes** to retain a local copy of an imported Research Bundle if you plan to clear Downloads. Choose **No** for a link to the file in place. After a move, use **Local DATA catalog → Reconnect ZIP**. A mismatched file cannot replace the original. Report-only imports do not require plan creation.

### 2. Inspect a recording

Open Study tools, choose an XDF or load the active recording. The viewer reads the file in the background. Choose a marker, drag the slider or enter a time in seconds. Choose one channel at a time for each stream. Eye and muscle references, both light paths, cardiac and respiratory streams appear only where recorded. Missing channels remain missing. Athena can be explored without applying confirmation-grade equipment requirements.

- The decoded clock keeps recorded XDF sample times. Synchronized and regularized clocks are separate pyxdf interpretations. The same event is tracked by sample identity. Each view uses its own earliest time as zero.
- Clock audit writes three timestamp arrays per stream plus a source digest, reader information and gap counts. Unavailable writer information stays unknown. Use Check timing / references to review saved dual-ALS timing records, independently paired writer logs, or optical matches. Relative board agreement does not establish absolute marker-to-display latency.
- Mark stage records a separate annotation at the cursor. Record instruction, cue, preparation, documented light edge, replay, first response, end and interruptions as available. Manual entries have operator provenance. A display timestamp cannot establish when someone understood the material.
- A local film is optional. Select the correct offset on the displayed clock. The still frame is an approximate preview. The sensor ledger takes precedence for timing.
- The four-second view uses raw gaps and optional preview exclusions. A candidate subtracts an ordinary sine/cosine fit at 50 or 60 Hz on each supported visible segment. This local preview changes with the viewed interval. The three related traces use a common amplitude scale within a view. Preview exclusions are saved separately by clock. They do not alter the locked analysis masks.
- The time-frequency preview uses a one-second Hann window without padding. It shows relative log power. It is not a trial-level inferential test. Channel values are measured samples, not estimated cortical locations. Use the full analysis workers for original estimation settings.
- The linked viewer accepts one XDF up to 512 MiB. It retains multiple time axes in memory. Close a review when finished. Cancelling discards the requested display. A third-party decoder or a file write already underway may finish in the background.

### 3. Challenge a result

In **Measurements**, open the standalone Gamma Scalpel 2.5.0 manifest. Verify the file inventory and method revision. The optional independent context is for exact source, sample block, period, channel order, rate, reference, units, montage and filter checks. Cancel the optional selection if no such evidence exists. The audit remains available for standalone inspection. A synthetic example cannot qualify a different recording.

Read the numbers in each method's original units. Compare retained windows, correct measurements out of all assigned targets, changes in window membership, error in amplitude, and available nuisance measures. The verified local result includes source tables and changed probe indices. Native and matched estimates stay separate. A frozen selection cannot establish how an injection would affect selection. **Failure examples** demonstrates a fully retained yet distorted response and a removed response. No method is selected for you.

For **NUPI rest tables**, choose LEVELS.csv and SESSIONS.csv for the same participant, then open the NUPI report. NUPI anchors accepts a single compatible export. No raw data or physical interpretation is inferred from those tables. A signed change and a change in distance to baseline can point in opposite directions. Check timing, beat adjacency and respiratory availability independently.

Use **Save example inputs** for the prediction, rest and edge comparisons. Check timing / references also accepts an independent paired timestamp log with equal-length source_timestamps and saved_timestamps arrays in seconds. A missing source leaves writer behavior unresolved. A rest file can include aligned rr and breaths arrays. Use seconds, original observation order, and missing values where measurements are unsupported. The adjacency check counts usable consecutive pairs. It does not produce clinical HRV.

**Compare predictions** takes a primary endpoint name and one observed value, proposed prediction and simple baseline prediction per held-out item. Report the real unit and baseline definition in the question. Identical acquisition/item observations count once. A conflict needs version resolution. The omission range is descriptive. Keep model fitting, selection, calibration and uncertainty estimation in the analysis worker. **Check evidence preview** verifies saved fields locally. In AI Assistant the size and evidence preview is separate from sending. A provider request remains an explicit action under the configured allowance.

### 4. Plan a supervised visit

Use **Study visits** for research pilots, **Artifact Evidence Calibration** for eye and muscle controls, and the established Atlas for ordinary protocols. Use **Check study reuse** to log a pseudonymous study, material, method and outcome, including unfavorable outcomes. It checks only the chosen local register. A different identifier can conceal previous exposure. Check the study records.

**Rehearse example** creates two simulated XDFs, including a cancellation, a restart, a programmed gap and a late recorder tail. The saved plan can be edited as a new file and run with **Rehearse my plan**. Times are in seconds. List a start at zero, increasing transitions and an end at the duration, with each stream specified by name, Hz and channel count. Simulation accelerates the clock and does not demonstrate actual packet delivery, light output, sensor performance or participant safety. Check those separately with the exact equipment.

Two supervised pilots require the separate investigator materials. Never distribute the keys to readers. Keep a dedicated study workspace. Delivery, local review, privacy, inclusion criteria, stopping procedures and consent are the investigator's responsibility. Test with no participant before enrollment.

1. For **Identical Ending**, select the ending folder. Open its operator panel, initialize a fresh folder, check the independent materials instrument and record its evidence before Stage B. Use pseudonymous codes to resume. Keep the same edition at return. Review PsychoPy, marker delivery and mapping before a measured run. The frozen schedule and scoring rules remain authoritative.
2. For **CCRR 1.0**, select the ccrr folder. The 12-story instrument is distinct from the earlier eight-story pilot. Complete the practice and display checks in the protocol. Record operator and reader codes separately. Allocate independent materials slots before pilot participants. Review ambiguity and mapping errors manually. Record the materials decision only after passing the checks.
3. Use F and J for left and right, U for unsure, S to skip, the number keys for ratings and Space to continue after minimum reading times. Esc pauses the station. Lost focus, repeated exposure and interrupted presentations need review. The investigator handles breaks, rehearsal questions, and return scheduling. Close or withdraw a visit explicitly. Withdrawal clears responses in the active station. Review earlier exports and backups separately.
4. At return, complete every new decision before the direct prompts. The primary window is 20–28 hours. An early return is held. Late responses stay distinguishable. Use the score button to generate coded analysis tables in a separate folder. Keep the original allocation, study and audit files. Planned checks do not imply that an effect was observed.

A recording can support a descriptive review without supporting a proposed mechanism. Keep unavailable endpoints, failed controls and results that conflict with the primary hypothesis in the study record.

[Study workflow](workflow.md) · [Study record](study-record.md)
