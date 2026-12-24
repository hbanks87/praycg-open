# Cerelog and Cyton+Daisy with LabRecorder 1.19.0

**INSTALL** sets up or verifies LabRecorder 1.19.0 for this Windows account. The GUI and the command-line recorder share a verified installation in `%LOCALAPPDATA%\Programs\LabRecorder\1.19.0`. Setup checks the official Windows archive, the installed components and the local configuration. It stops if that folder contains a different or damaged copy. Keep it for inspection before attempting a repair. If the recorder download is unavailable, place the original [LabRecorder-1.19.0-Win_x86_64.zip](https://github.com/labstreaminglayer/App-LabRecorder/releases/download/v1.19.0/LabRecorder-1.19.0-Win_x86_64.zip) beside INSTALL and retry. Other dependencies may still require internet access.

For ordinary recording, check the path in Settings. **Find LabRecorder** prefers the verified 1.19.0 copy. For the combined off-body check, the Workbench starts the verified command-line recorder itself. Leave the standalone GUI closed.

## Run a fresh off-body check

This procedure is for the compact Cerelog profile at 1 kHz with three EMG channels, two EOG channels and a light sensor on CH5. The second board is Cyton+Daisy at 125 Hz with 16 EEG channels and light measured on D12/A6. All signals in the software rehearsal were simulated. The following steps check a real setup separately.

1. Keep both boards off the body. Use the existing equipment checklist and confirm the actual connections, power and recording conditions. Stop if any of the required conditions cannot be verified.
2. In the equipment workflow, enable **Off-body Bench Test Mode**. Keep the protocol disarmed and its session setup unlocked. Stop any active connectors or acquisition. Review and lock the compact Cerelog hardware profile again. The updated file fingerprints invalidate an older lock. Keep earlier plans and evidence with the software version that created them.
3. From the compact Cerelog panel choose **Record compact Cerelog + Cyton/Daisy off-body check…**. Verify the two ports and the optical preview. Start with **Record 45-second equipment check**. Check that eight expected streams were saved, both boards closed cleanly and the saved light and Cerelog channels match their sources. This short check alone cannot qualify the timing.
4. In Analysis Forge open **Recorded streams and hardware qualification…**. Set **Intended recording duration in minutes** to **6** for the barcode test. The field initially shows 120. Choose **Prepare full-duration off-body plan…** and keep the resulting `qualification_plan.json`. Preparing a plan starts no devices.
5. Return to the off-body panel. Click **Choose prepared full-duration off-body plan…**, select the new plan and confirm the current setup. Use **Record prepared off-body qualification**. Do not edit or reuse a claimed plan, including after a cancelled start. Prepare a fresh one for another attempt.
6. In the resulting session, check the files below. For a later review, use **Review completed qualification evidence…**. If a file is missing or an identity differs, keep the originals and investigate. A successful save alone does not establish that relative timing passed.

| File | What to check |
| --- | --- |
| `launch.json` and `recorder_start.json` | Recorder 1.19.0 identity, run identity and the eight stream selections |
| `recording_qc.json` | Stream inventory, overlap, missing or duplicate identities, timing anomalies |
| `independent_xdf_review.json` and `session_result.json` | Decoded Cerelog samples, D12/A6 comparison, actual duration and shutdown |
| `timing_review_v2.json` | Paired and missing codes, contrast, gaps, held-out edges and the nine threshold combinations |
| `qualification_review.json` | Combined evidence, issues and scope of the decision |

For six minutes, the schedule contains 22 long–short barcodes. Odd codes fit the relative clock mapping. Even codes test it. At least 21 paired codes, at least ten per split and coverage of at least 80% of the recording in each split are required. The held-out midpoint error at the 95th percentile must be at most 10 ms. The bracket-inclusive maximum must be at most 20 ms for all nine threshold combinations using the same mapping. Review any low contrast or unmatched edges even if the thresholds pass.

This measures relative agreement for that recording. Testing absolute display latency requires separate software markers and observed light edges. A six-minute check cannot establish performance over a longer study. For a full-session equipment check choose the actual intended duration. A synthetic pass never qualifies physical sensors or authorizes a participant session.

The separate functional pilot keeps its previous recorder and plan requirements. The single-board local bench writer also retains its own recording path.

[Installation](installation.md) · [Software validation](validation.md) · [Hardware support](hardware-support.md)
