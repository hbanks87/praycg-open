# Compact Cerelog and Cyton+Daisy with LabRecorder 1.19.0

**INSTALL** sets up or verifies LabRecorder 1.19.0 for this Windows account. The GUI and the command-line recorder share a verified installation in `%LOCALAPPDATA%\Programs\LabRecorder\1.19.0`. Setup checks the official Windows archive, the installed components and the local configuration. It stops if that folder contains a different or damaged copy. Keep it for inspection before attempting a repair. If the recorder download is unavailable, place the original [LabRecorder-1.19.0-Win_x86_64.zip](https://github.com/labstreaminglayer/App-LabRecorder/releases/download/v1.19.0/LabRecorder-1.19.0-Win_x86_64.zip) beside INSTALL and retry. Other dependencies may still require internet access.

For ordinary recording, check the path in Settings. **Find LabRecorder** prefers the verified 1.19.0 copy. For the combined off-body check, the Workbench starts the verified command-line recorder itself. Leave the standalone GUI closed.

## Before taking a new recording

The [compact US2 firmware kit](../../hardware/cerelog-emg-als/compact-us2/README.md) contains the sketch, application, reader and offline checks. The compact connector displays the firmware ID required by this build. Live capture requires **`CERELOG_V1_EMG3_EOG2_ALS1_1K_US2`**. V1 identifies the board. The panel reads the connector’s verified metadata without opening a serial port. The worker checks the board reply at capture start. The installer never writes firmware. If the board already runs this build of US2, leave the board as it is. Older recordings retain their original timing format.

**After updating** enable **Bench Test Mode (no participant)** in Monitor, Record & Arm for the off-body check. Select **Cerelog compact / 3 EMG + 2 EOG + ALS / 1000 Hz** from the current Hardware Library, use **Validate and Add Selected Device**, then **Create hardware setup…** and review the new hardware lock. Leave the protocol disarmed and its session unlocked. Preserve earlier profiles with their studies. The ZIP includes the compact guide and wire specification in `app/tools/Acquisition/Cerelog_V1_EMG_EOG_ALS_v1_0/`. Keep prior device layouts with their original documentation.

CH1 and CH2 are inactive. CH3 and CH4 measure left and right temporalis, CH5 is light, CH6 right frontalis, CH7 horizontal EOG and CH8 left vertical EOG. The physiological channels report nominal microvolts and the light channel reports volts. Review legacy files with their original profile.

Create a fresh hardware draft with both approved devices. Review **CerelogCompactALS** as the default primary and **ALS_PT19_Timing** as supplemental. A valid previously chosen reverse order is retained. Refresh any ambiguous draft. Check both roles before accepting the lock.

## Run a fresh off-body check

This procedure is for the compact Cerelog profile at 1 kHz with three EMG channels, two EOG channels and a light sensor on CH5. The second board is Cyton+Daisy at 125 Hz with 16 EEG channels and light measured on D12/A6. The combined US2 software rehearsal used simulated signals. Keep the independent physical checks separate.

1. Keep both boards off the body. Use the existing equipment checklist and confirm the actual connections, power and recording conditions. Stop if any of the required conditions cannot be verified.
2. In the equipment workflow, enable **Off-body Bench Test Mode**. Keep the protocol disarmed and its session setup unlocked. Stop any active connectors or acquisition. Review and lock the compact Cerelog hardware profile again. The updated file fingerprints invalidate an older lock. Keep earlier plans and evidence with the software version that created them.
3. From the compact Cerelog panel choose **Record compact Cerelog + Cyton/Daisy off-body check…**. Verify the two ports and the optical preview. Start with **Record 45-second equipment check**. Check that eight expected streams were saved, both boards closed cleanly and the saved light and Cerelog channels match their sources. This short check alone cannot qualify the timing.
4. In Analysis Forge open **Recorded streams and hardware qualification…**. Set **Intended recording duration in minutes** to **6** for the barcode test. The field initially shows 120. Choose **Prepare full-duration off-body plan…** and keep the resulting `qualification_plan.json`. Preparing a plan starts no devices.
5. Return to the off-body panel. Click **Choose prepared full-duration off-body plan…**, select the new plan and confirm the current setup. Use **Record prepared off-body qualification**. Do not edit or reuse a claimed plan, including after a cancelled start. Prepare a fresh one for another attempt.
6. In the resulting session, check the files below. For a later review, use **Review completed qualification evidence…**. If a file is missing or an identity differs, keep the originals and investigate. A successful save alone does not establish that relative timing passed.

| File | What to check |
| --- | --- |
| `launch.json` and `recorder_start.json` | Recorder 1.19.0 identity, run identity and the eight stream selections |
| `Readiness.html` and `Readiness.json` | Common and per-channel windows, exclusion indices, contrast and next steps |
| `recording_qc.json` | Stream inventory, overlap, missing or duplicate identities, timing anomalies |
| `independent_xdf_review.json` and `session_result.json` | Decoded Cerelog samples, D12/A6 comparison, actual duration and shutdown |
| `timing_review_v2.json` | Paired and missing codes, contrast, gaps, held-out edges and the nine threshold combinations |
| `qualification_review.json` | Combined evidence, issues and scope of the decision |

For six minutes, the schedule contains 22 long–short barcodes. Odd codes fit the relative clock mapping. Even codes test it. At least 21 paired codes, at least ten per split and coverage of at least 80% of the recording in each split are required. The held-out midpoint error at the 95th percentile must be at most 10 ms. The bracket-inclusive maximum must be at most 20 ms for all nine threshold combinations using the same mapping. Review any low contrast or unmatched edges even if the thresholds pass.

This measures relative agreement for that recording. Testing absolute display latency requires separate software markers and observed light edges. A six-minute check cannot establish performance over a longer study. For a full-session equipment check choose the actual intended duration. A synthetic pass never qualifies physical sensors or authorizes a participant session.

## Empty transport events

A declared, zero-rate transport marker stream can be present with no event rows. The review still checks stream identity, string format, width and footer count. A missing stream or inconsistent count needs investigation. Never fabricate a marker to fill a quiet interval.

## Interpret the equipment check

Select **View channel readiness** after a check. In the saved recording folder, open Readiness.html for channel counts and Timing.html for clock evidence. The JSON companions retain the numerical results. Missing evidence remains unavailable. Preserve the entire session folder for later checks.

A 45-second check has 44 overlapping two-second windows with a one-second stride. A six-minute check has 359. The clock and continuity checks use native timestamps without gap filling. The interval review flags gaps over 1.5 sampling periods, repeated or reversed times, rate differences over 5% and p95 regular interval deviations over 15%. A window must contain at least 95% of the expected samples, continuous support and finite values. Reported compact reference rails exclude the corresponding support. Where an optical map is qualified, inspect support at the fitted time and with each reference shift of ±20 ms. These are sensitivity probes, not a confidence interval.

A recording can pass a relative clock test while providing zero usable reference windows. Check device counters, CRC and the stop record before attributing gaps to sample loss. The older millisecond clock cannot resolve every boundary. Check host receipt and published times before attributing an interval change to a recorder. Low light contrast and absolute display delay are separate questions.

## Reading the joint recording

A declared error outlet can legitimately contain zero events. Check that the expected outlet exists and review the source counters separately. In a two-board profile, keep the primary optical source and the approved secondary source. Confirm both assignments before saving. A timing comparison and an EEG integrity check answer different questions.

## Functional pilot

Use a fresh three-minute pilot plan. The pilot uses verified LabRecorder 1.19.0 and logs Cyton samples. Require independent review of the complete electrical configuration before any participant use. Earlier checks cannot grant that approval. Review the three EMG, two EOG and EEG responses separately in pilot_review.md or pilot_review.json. A completed task schedule does not establish that a person performed every movement. Inspect task response, quiet baseline, exclusions, reference shifts and the clock comparison. Four codes estimate relative timing for this recording only. A missing alignment leaves descriptive measurements on XDF time and prevents claims of qualified synchronization.

The single-board local writer retains its independent evidence path. A 30-second and a six-minute off-body source passed offline replay with the new reader. Review the [archived software checks](validation.md) separately from the equipment check required on your own setup.

[Installation](installation.md) · [Hardware support](hardware-support.md) · [Software checks](validation.md)
