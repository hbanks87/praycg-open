# Study record and evidence review

For a guided task, open **Protocol Atlas → Saved studies** and select an attempt. **Find matched XDF** checks marker identity. For a full analysis, follow the recording and plan below.

## Reopen the right run

In Analysis Forge, select a run, then open **Study record**. Use **Compare files** to inspect recordings in a folder and explicitly choose one. **Inspect streams** lists stream names, rates and sample counts. Selecting a file prepares a fresh review. Existing locks and earlier files retain their identity.

For a recording that may move, open **Evidence & visits** and **Save recording fingerprint** while the original is available. Later use **Reconnect** with that saved fingerprint and the moved XDF. Confirm only after the contents match. You still need the original event, protocol and timing files to recover their evidence.

Check the suggested next step. **Attempt history** distinguishes completion, unavailable estimates, dependency skips, retries and interrupted work. **Check receipts** reads the saved plan, attempt receipts and listed output files in the workspace. A verified file can still contain an uninformative result. **Save local summary** makes a separate HTML and JSON record. **Open review** opens the latest successful review of this selection. Use Results for the underlying worker reports. Cancel a long read or reopen the window after switching studies.

## Match a moment to evidence

**Timing & events** reads the selected XDF on its recorded time axes. To include an existing review, place a copy of the matching timing_review_v2.json, REVIEW.json or moment_companion.json beside the matching XDF in a review folder. Respect declared units, origins and the recording fingerprint. Preserve the source verdict and any unmatched or duplicate codes. Board agreement and marker-to-light differences answer different questions. A local gap can invalidate an event even when an overall fit is good.

For a trace view, open **Live Monitor & Offline Replay → EMG Monitor**. Confirm separate EMG, EOG, ALS and ALS 2 streams and each device rate. Resolve ambiguous sources manually. A missing or mixed outlet needs an explicit, supported mapping. Review timing before interpreting simultaneous activity. Live acquisition needs its own equipment checks.

Use **Evidence & visits** to review imported research records. The examples/research folder has small synthetic records. reference_reuse.json checks per-channel support and action trials. movie_comparison.json keeps the original anchor separate from a peak selected during analysis. Record the media edition, recording, origin, comparator and uncertainty for each event. The timeline and file comparisons are diagnostic. They cannot establish direction of information transfer.

## Compare gamma screens

**Gamma screen audit** is an optional offline sensitivity test. It requires one continuous native 200 Hz EEG source, uniquely named F3, C3, O1, F4, C4 and O2 channels in microvolts and a documented upper passband of at least 55 Hz. Supply the actual bandwidth from acquisition records. Cancel if unknown. Support starts at 28 seconds with limits of roughly one hour and 512 MiB. The 125 Hz movie route remains separate. No resampling is used to manufacture eligibility.

Try zero dose first, then the 0.5, 2 or 5 µV probe on a copy in memory. Compare retained targets, selection overlap, available eye and muscle references, and amplitude error at equal retained time. Example screen_windows.json illustrates the paired comparison. The probe tests what a selection rule can discard. It cannot certify cortical activity or remove artifacts from your recording.

## Review a study design

In **Evidence & visits**, use the twelve-story Correct and Competing Relationship Recognition (CCRR) 1.0 materials and pilot controls with the exact corresponding investigator schedule and response table. These require separate study materials. Keep keys, participant codes and answers private. The earlier eight-story task has its own review. A calibration or a completed calculation never upgrades a hypothesis automatically.

**Record visit** is an investigator log. Use a consistent pseudonym and review folder. Identify the materials file, register the arm, record exposures and end day one. Log the actual return and rehearsal status. The target interval is 20 to 28 hours. Record transfer decisions for all twelve stories before any direct reminder. Log interruptions, missed visits and withdrawals explicitly. Reopen the same log to continue. The investigator controls presentation, consent and individual identity. This log cannot tell whether someone saw material outside the task.

Use return_order.json to inspect visit timing, reuse.json to check shared observations, and primary.json for a declared primary comparison, alternative baselines and influence estimates. Supply those estimates from the analysis that produced them. The review does not fit a new model or establish independent replication. Use Protocol Atlas **Readiness & history** to inspect retired and calibration entries without unlocking them for a new study.

## Keep results local

A provider is optional. Preserve original reports and quality findings when a summary is cancelled or fails. Check the export preview, file list, path contents and disclosure risk before sharing. Even a report without raw signals may contain identifying details. These research tools have no clinical qualification.


## Reading the source map

Save local summary checks the recording against the workspace. When the recording, plan folder and structured reports match, the summary names a worker_sources_…json file beside the review directory. Each recorded field uses its original JSON key. The map keeps partial and missing measurements visible. Keep the map and original reports together. A map can contain research details. Inspect it before sharing.

[Workflow](workflow.md) · [Analysis](analysis.md) · [Troubleshooting](troubleshooting.md)
