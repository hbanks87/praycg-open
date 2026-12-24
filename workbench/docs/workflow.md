# Study workflow

After [installing the Workbench](installation.md), choose an example, a saved recording or a new study. Use the [feature list](features.md) to find a tool. If you already have an XDF, skip the acquisition steps.

## Start with a synthetic example

For a first run, reopen **INSTALL**, select **Create synthetic example** and choose a writable parent directory. The command creates two synthetic XDF examples and runs the numerical workers. The clean recording contains a programmed 10 Hz component. The shorter recording demonstrates an unavailable endpoint. Read `START_HERE.txt` in the generated folder. In the graphical Workbench, **Try an example** opens a separate simulated recording for interactive inspection.

Check the context header for the selected source, stream, channel labels, units, interval and available participant metadata. **Choose your question → What is in this recording?** leads to source inspection. Continue with [analysis and interpretation](analysis.md) to examine support, run analyses or compare processing.

## Open an existing study package

Use **Research Exchange → Browse PRAYCG DATA** to verify a local package. Check what it contains and which operations the evidence supports. A report bundle can preserve published results without providing a raw recording. Follow the [study tools guide](study-tools.md) to examine comparisons or supervised visits.

For a new compact Cerelog and Cyton+Daisy setup, use the [off-body bench procedure](cerelog-bench.md) before the study. That procedure starts its own recorder. Standard protocol sessions use the normal recording workflow below.

## Inspect an existing recording

Choose **Inspect a recording**, select the saved source and confirm its stream/channel identities and units. Unknown participant identity stays unknown. A filename is not a participant record. **Inspect saved source…** reads metadata and samples in the background. It does not establish quality or run the analysis plan. A saved recording is distinct from the currently connected equipment and from a live or replay viewer.

### Resolve the recording identity

In **Analysis Forge → Study record**, choose **Compare files**, select the intended XDF and use **Inspect streams**. If you expect to move a file, first choose **Evidence & visits → Save recording fingerprint**. Use **Reconnect** after the move and check the match. Keep the protocol, clock records and event files alongside the study. Their contents cannot be recovered from an XDF fingerprint.

To inspect muscle and eye signals open **Live Monitor & Offline Replay → EMG Monitor**. For a dual-board recording select the two distinct optical streams as **ALS** and **ALS 2**. Check each rate and identity before comparing the traces.

## Prepare and record a study

1. Choose **Run a study**. Review the study workspace and the Equipment Session separately, and select the actual equipment before choosing a compatible task.
2. Review the task's required materials. Install optional movies only when needed. The [installation guide](installation.md) explains the installer and preparation review. Generated or installed material still needs operator review.
3. Compile, review and lock the protocol where the workflow requires it. AI proposals remain declarative and subject to review. A proposal is not an executable asset or approval to run a participant protocol. See the [protocol evidence workflow](releases/alpha-11.9.2/package/PROTOCOL_EVIDENCE_11_7.md#run-a-new-task).
4. Check stream identities, channels, units, clocks, recording ownership, output destinations and device-specific cautions in [hardware and recording support](hardware-support.md).
5. Start LabRecorder before the protocol. Select every actual outlet required by the study, including separately published optical, auxiliary, marker or RR streams. A selected profile alone does not record them.
6. Stop and save the recording, then close the XDF before running saved-recording analysis. Retain the source with the protocol, settings and contemporaneous study records.

## Analyze and review

Open the saved recording in the analysis workspace. Recommended analyses and a custom plan are separate choices. **READY BUT NOT RUN** means the current plan still needs **Run pending analyses**. Read [analysis and interpretation](analysis.md) for coverage, availability states, figures, frozen comparisons and cleaning review.

Treat operator-reported conditions as reported metadata, and check whether timing and labels support the intended comparison. Preserve historical results as historical results. A new calculation should create a separate derivative.

### Follow the result back to the recording

1. In **Study record**, open **Attempt history**. Separate completed work, failed attempts, unavailable estimates, skipped dependencies and interruptions. Resume only the pending work you intend to run.
2. Choose **Check receipts** to compare the saved plan, attempts and output files. Open the individual reports in Results for measurements, usable intervals and exclusions.
3. Use **Timing & events** to inspect gaps and unmatched events before interpreting an event. Keep device agreement separate from marker-to-light delay.
4. Choose **Save local summary**, then **Open review**. Keep the HTML, JSON and any `worker_sources_…json` map with the original reports. The map is produced when the selected recording, saved plan and structured outputs match.
5. For an optional study audit, read the [Study record guide](study-record.md). It covers the native 200 Hz gamma test, clock evidence, shared observations, comparison records and a two-visit relationship study.

### Get an explanation

For a guided route, use **PRAYCG AI Assistant → Analyze a recording → Open recording…**. Choose **Run recommended analyses** or **Choose modules…**. Check **View latest report** and **Individual module reports**. Local calculations work without a provider. Review the proposed evidence before authorizing any hosted explanation. Check generated statements against the saved tables.

## Export a reviewable package

Use Research Exchange to select the appropriate bundle or local browser inspection copy. Review consent, rights, identifiers, source scope and the file ledger before sharing. Export does not anonymize or upload the results. AI explanation is a separately configured and authorized step. Numerical analysis and local inspection can be reviewed without it.

## Detailed and historical references

- [Guided workspace](releases/alpha-11.9.2/package/GUIDED_WORKSPACE_11_8.md): entry routes, source context, frozen samples and browser export carried in 11.9.2.
- [11.9 integration](releases/alpha-11.9.2/package/INTEGRATION_11_9.md): integration details and limits recorded in 11.9.2.
- [Installation and workflow reference](releases/alpha-11.9.2/package/INSTALL_WORKFLOW.md): the 11.9.2 operational reference.
- [Release history](../../docs/release-history/README.md): exact earlier guides and publication records.

[Workbench home](../README.md) · [Installation](installation.md) · [Analysis](analysis.md) · [Hardware](hardware-support.md)
