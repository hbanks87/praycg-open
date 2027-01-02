# Protocol Atlas and guided studies

> This page records an earlier Workbench edition. [Current software and guides](https://github.com/hbanks87/signalbarn) · [Upgrade instructions](https://github.com/hbanks87/signalbarn/blob/v13.0.0/docs/UPGRADE.md)

## First session

1. Open **Protocol Atlas** and choose **Guided tour**. It saves two generated visual P3 studies. One has an injected difference. The flat control must report insufficient support. Open the report, then use **Saved studies** to reopen the other example. **Verify ZIP** checks the private example export without extracting it.
2. Search by question, task, group or channel. Try P300. Choose a full protocol for materials, equipment review, a locked run and Analysis Forge. Choose a guided task for a short study. The eight **Analysis presets** load existing epoched EEG only. They require MNE. They have no Record button.
3. Choose Demo, Practice or Record where offered. Optional spoken instructions use the installed Windows voice before starting. Use the written instructions if local speech is disabled. Confirm electrode positions and reference, contact, units, clock, active streams and the study's equipment approval before a recording. On-screen suitability is provisional.
4. In a guided recording the presenter emits markers. Start and stop LabRecorder separately. After the file closes, use **Find matched XDF** in the saved run. Confirm the stream and units. For multiple matches, inspect the paths and select one explicitly. Confirm in LabRecorder that writing has finished before opening the file. Attach an aligned array only with documented units, clock and run identity.
5. Score behavior separately. The result records its inputs, trial exclusions and software. Open **Evidence folder** for numerical records and the trial ledger. Analysis Forge → Results shows a link to the last opened guided result. Full protocols retain the existing preparation and QC sequence. Opening a task never replaces a locked session. Canceled presentations are incomplete. Restart under a fresh run ID.
6. Keep private bundles local until reviewed. Demo records are stored separately from recorded studies in this edition's local study index. Keep older installs for rollback. Select the saved run folder to open an older study. The original reports stay in place.

## Record and score a pilot

Practice first. To record, select the new marker outlet and the signal streams in LabRecorder before starting the task. After the recording closes, match the XDF to the saved attempt. Review behavior before interpreting a signal estimate. For multi-device work, retain the original timestamps and the evidence for your clock mapping.

[Full study workflow](workflow.md) · [Analysis](analysis.md) · [Equipment](hardware-support.md) · [Checks](validation.md)

## Additional pilots and checks

- **Stroop N450** uses delayed ink decisions. Compare correct incongruent minus congruent trials at Cz and Pz from 350 to 500 ms. **N-back** compares correct 2-back versus 0-back targets at Pz from 300 to 600 ms. Both subtract a 200 ms pre-event mean, retain acquisition reference, reject large excursions, require 70% accuracy per block and at least twelve eligible trials per condition. Stimulus and task demands differ. Neither contrast verifies a psychological construct. The earlier behavioral tasks are separate.
- **Sternberg** estimates the change in correct median response time between two and six digits divided by four. At least three correct times per load are needed. Use additional load levels to test linearity.
- **Eye-state alpha** retains the original all-eligible power means. The sensitivity table uses one equally weighted complete cycle per block. It reports exp(mean(log closed − log open)) and mean(closed − open) on identical positive-power cycles. Units are µV² for power and dimensionless for the ratio. Inspect rejected cycles and sign reversals.
- **Visual imagery** balances two digits and two shape assignments within each instruction and block. Compare shape classification during the cue (0–600 ms) and later (1.2–2.8 s). Each model leaves one block out. Shuffles preserve mapping, block and instruction. Inspect the ignore and visible conditions and any additional labeled peripheral channels. Chance is 50%. A high score alone cannot distinguish imagery from following the rule, gaze or muscle activity. Session transfer uses a separate fixed LDA baseline and two aligned recordings.
- **Calibration** compares centered two-second RMS for equal counts of quiet, blink, gaze or jaw intervals, or a separate forearm montage. Example traces show the original, centered waveform and removed constant. This is offset removal only. For artifact candidates and their differences use Signal Quality & Cleaning Review. No force estimate. Follow the acquisition checks for measured data.
- **Replay lamp** freezes the midpoint of the quiet and active calibration medians using the first half of forearm blocks. It evaluates the remaining windows, or a separate session with Session transfer. Gray marks a missing decision. False activations use retained quiet time. A decision needs 2.25 seconds from cue onset plus processing time. The constant-off comparison is illustrative. No live feedback, blinding, intervention or hardware control has been established.

## Cerelog

For the compact joint bench use the US2 profile. Confirm the compact optical channel as primary and Cyton AUX as supplemental. A declared error stream with zero events can be healthy. Missing streams, clock continuity and signal eligibility still require review. Timing agreement and EEG data integrity are separate findings. Keep off-body checks separate from any review of participant use.

## Interpretation


These short pilots use fixed windows and regions. The language tasks use Cz/Pz, which differs from a CPz measurement. Scoring converts the supplied units, uses a 200 ms baseline and resamples trials. It applies no extra filter or reference.

For a research study, plan independent items and participants beyond the software minimum of two trials per class. Some items repeat and the language items lack independent norms. Source memory needs both outcomes. The delayed response separates movement from target timing. Pitch still varies with rarity. Simple count accuracy is only a task check. For a claim about comprehension or empathy, collect a separate behavioral outcome.

The square is a timing aid. These are desktop callbacks and software command timestamps. Independently qualify physical onset, including sound, display and response latency. No automatic physical qualification or therapeutic use. Use a private folder outside the installation. Retain the schedule, software, setup and source files together.

## Reproduce, replicate and extend

**ERP epochs** reads locally prepared, epoched EEGLAB .set or MNE -epo.fif files. Select event names exactly as exported. Choose an EEG region and a half-open interval. The presets offer P3b, N400, N170, MMN, ERN, N2pc, LRP and P600. The seven [ERP CORE](https://pubmed.ncbi.nlm.nih.gov/33099010/) components provide a research reference. These are editable pilot windows. Verify baseline, alignment and prior rejection in the source. For lateralized N2pc and LRP choose left-cue or left-hand trials first and left electrode first. The software reverses sides for the second condition and weights the two contrasts equally. The reference review creates a separate result and waveform table. It never changes the task plan.

**Reproduce N400** accepts PRAYCG Study 1 derivatives named trials.csv and epochs.npz. Input arrays are uv (trial × instrument × time), t_ms (−200 to 800 at 4 ms), devices (BA, CY), people and marker, with no pickle. The CSV fields are person, marker_row, method (primary), target, exposure (1 or 2), relation (associated or unassociated), B_peak and C_peak in µV. Recompute the CPz mean on [300,500) ms. Exclude both partners if either instrument reaches 100 µV on either presentation. Weight presentation orders equally within each person and then average people. This reproduces the final estimator from derivatives. It does not reconstruct onset, check electrode placement or replace the original timing audit. Input source [D’Amico and de Sa](https://doi.org/10.3390/s26041153). Their [original recordings](https://github.com/ollie-d/brainamp_cyton/tree/285354a609ce5dcfd6073b6f397a9523cb1f86e4) need the Study 1 preparation. No research recordings are bundled.

**Replicate with LSL** uses the pilot design on your own equipment. **Extend** freezes a parent hash, written change, schedule seed and repeats. Repeated words or stories are not independent evidence. **Compare ZIPs** displays differences between compatible reports from different runs. **Session transfer** fits an LDA baseline on the first session and scores only the second. Use different seeds for simulations, or aligned NPZ files for real data. **EEGNet trial** is an optional post hoc CPU comparison. It requires a separate PyTorch installation in this copy's core environment. No dependency on a reconstruction runtime. It uses 8 temporal, 16 depthwise, separable temporal and pointwise filters, pooling, dropout and 12 epochs. It is an adaptation of [Lawhern et al.](https://pubmed.ncbi.nlm.nih.gov/29932424/), without their full training protocol. Run the simpler models first. Missing optional support leaves earlier reports intact.

Rest power uses posterior O1/O2, four-second Hann Welch segments, 50% overlap, frequencies 8 through 12 Hz. The largest bin is descriptive. The existing rest rehearsal is behavioral.

## Cognitive and affective studies

These independent sketches are for rehearsal and item development. The affective task uses original written scenes, the error task uses arrows and the deck and allocation exercises use simulated outcomes. Fixed material has no clinical norms. Interpret choice proportions, no-go performance, response times and intensity ratings separately. Errors have to occur for an error contrast. CDA uses contralateral minus ipsilateral P3/P4. CNV compares anticipation before the imperative cue. Delay, rate and luminance require external measurements before interpreting masking, blink and visual effects.

## Multimodal pilots

The two-speaker route requires two distinct rights-cleared 64 s mono PCM WAV files (16-bit, same rate). Local stereo copies are written inside your private run. Each section belongs to one test block only. The offline ridge model compares reconstruction of the attended amplitude envelope against both sources. Short windows, acoustics, audio latency and side cues limit interpretation. This tests attention instructions, not comprehension.

Choose forearm EMG1 and EMG2 for gesture labels. The hybrid comparison uses those two channels plus C3, Cz and C4 from the same person on one verified timeline. Supply a reviewed aligned NPZ for separate devices. No clock fit is inferred from shared labels. The comparison reports EEG, EMG and combined classifiers. Never route the scores to equipment. The visual attention, observed-error and arithmetic decoders assess assigned conditions only.

## Offline BCI

Score later against entire unseen blocks. Six-choice serial letter and object-word tasks use three presentations per item and average target probabilities only for complete groups. The xDAWN-style filter uses the covariance of the training target average relative to epoch covariance. Motor comparisons use log variance, two extreme CSP projections, 8–12/13–20/20–30 Hz filter banks and a log-Euclidean covariance centroid. SSVEP uses two harmonics and three subbands in its filter-bank variant. Visual flicker is optional. No flicker is shown by Demo. Measure the actual display or acoustic timing when the endpoint depends on it. No real-time control or assistive operation is enabled.

Inputs, scaling and supervised projections are fold-specific. Additional aligned EOG and EMG channels provide a separate nuisance-only comparison. Compare against the shuffled training baseline. All rates refer to retained trials and are not held-out participants. The trials repeat familiar stimuli. Repetition, motor behavior, artifacts and position can carry condition information.

## Available tasks

- **Visual P3b · delayed response** (p3) · 160 items including study and check events · erp · Pz · https://pubmed.ncbi.nlm.nih.gov/33099010/
- **Three-tone oddball · distractor** (p3a) · 164 items including study and check events · erp · Fz Cz · https://pubmed.ncbi.nlm.nih.gov/10348317/
- **Auditory P3b · targets** (aud) · 164 items including study and check events · erp · Pz · https://pubmed.ncbi.nlm.nih.gov/10348317/
- **N400 · same word, two contexts** (n400) · 48 items including study and check events · erp · Cz Pz · https://pubmed.ncbi.nlm.nih.gov/33099010/
- **P600 · revising a sentence** (syntax) · 24 items including study and check events · erp · Cz Pz · https://doi.org/10.1016/0749-596X(92)90039-Z
- **N400 and late response · context** (context) · 12 items including study and check events · erp · Cz Pz · https://pubmed.ncbi.nlm.nih.gov/32582884/
- **Recognition · studied or new** (old) · 96 items including study and check events · erp · Pz · https://pubmed.ncbi.nlm.nih.gov/10683669/
- **Source memory · location** (source) · 128 items including study and check events · erp · Pz · https://pubmed.ncbi.nlm.nih.gov/10683669/
- **P300 · six-letter speller** (letters) · 432 items including study and check events · decoder · Cz Pz Fz · https://pubmed.ncbi.nlm.nih.gov/19174332/
- **P300 · object selector** (objects) · 432 items including study and check events · decoder · Cz Pz Fz · https://pubmed.ncbi.nlm.nih.gov/19174332/
- **SSVEP · four targets** (ssvep) · 48 items including study and check events · decoder · O1 O2 · https://pubmed.ncbi.nlm.nih.gov/26035476/
- **Motor · imagine movement** (imagery) · 48 items including study and check events · decoder · C3 Cz C4 · https://pubmed.ncbi.nlm.nih.gov/22010143/
- **Motor · execute movement** (movement) · 48 items including study and check events · decoder · C3 Cz C4 · https://pubmed.ncbi.nlm.nih.gov/22010143/
- **LPP · affective and everyday scenes** (lpp) · 32 items including study and check events · erp · Cz Pz · https://pubmed.ncbi.nlm.nih.gov/10699350/
- **Reward · two doors** (rewp) · 160 items including study and check events · erp · Fz Cz · https://pubmed.ncbi.nlm.nih.gov/32450114/
- **Pe · response errors** (pe) · 192 items including study and check events · erp · Cz Pz · https://pubmed.ncbi.nlm.nih.gov/11577898/
- **CNV · anticipation** (cnv) · 192 items including study and check events · erp · Fz Cz · https://www.nature.com/articles/203380a0
- **CDA · spatial memory** (cda) · 192 items including study and check events · erp · P3 P4 · https://pubmed.ncbi.nlm.nih.gov/15085132/
- **Stroop · color conflict** (stroop) · 96 items including study and check events · behavior ·  · Stroop (1935), DOI 10.1037/h0054651
- **Sustained attention · digit go/no-go** (sart) · 96 items including study and check events · behavior ·  · Robertson et al. (1997), DOI 10.1016/S0028-3932(97)00015-8
- **Posner · spatial cueing** (posner) · 96 items including study and check events · behavior ·  · Posner (1980), DOI 10.1080/00335558008248231
- **Attentional blink · two digits** (blink) · 192 items including study and check events · behavior ·  · Raymond et al. (1992), DOI 10.1037/0096-1523.18.3.849
- **Working memory · 2-back** (nback) · 96 items including study and check events · behavior ·  · Kirchner (1958), DOI 10.1037/h0043688
- **Sternberg · memory search** (stern) · 96 items including study and check events · behavior ·  · Sternberg (1966), DOI 10.1126/science.153.3736.652
- **Simon · spatial conflict** (simon) · 96 items including study and check events · behavior ·  · Simon and Rudell (1967), DOI 10.1037/h0024643
- **Task switching · numbers** (switch) · 96 items including study and check events · behavior ·  · Rogers and Monsell (1995), DOI 10.1037/0096-1523.121.2.207
- **Probabilistic reversal · two choices** (reverse) · 96 items including study and check events · behavior ·  · Independent two-option probabilistic learning exercise
- **Delay discounting · choices** (discount) · 96 items including study and check events · behavior ·  · Independent hypothetical intertemporal choice exercise
- **Four decks · uncertain outcomes** (decks) · 96 items including study and check events · behavior ·  · Simplified four-deck task informed by Bechara et al. (1994). No clinical scoring.
- **Paired-associate learning** (pairs) · 48 items including study and check events · behavior ·  · Independent cued paired-associate exercise
- **False recognition · related lures** (false) · 36 items including study and check events · behavior ·  · Roediger and McDermott (1995), DOI 10.1037/0278-7393.21.4.803
- **Subsequent memory · word encoding** (subsequent) · 108 items including study and check events · behavior ·  · Independent subsequent recognition exercise
- **Affective priming · words** (prime) · 96 items including study and check events · behavior ·  · Independent evaluative priming exercise
- **Perspective taking · belief** (perspective) · 16 items including study and check events · behavior ·  · Independent belief-location stories after Wimmer and Perner (1983)
- **Social inclusion · fictional allocation** (social) · 32 items including study and check events · behavior ·  · Independent written scenarios, no deception or live peers
- **Emotion regulation · reframing** (regulate) · 32 items including study and check events · behavior ·  · Independent text-based reappraisal exercise
- **Ambiguous figure · cube** (ambiguous) · 16 items including study and check events · behavior ·  · Independent Necker cube percept report
- **Visual masking · letters** (mask) · 96 items including study and check events · behavior ·  · Independent masking demonstration requiring photodiode calibration
- **Narrative prediction · endings** (predict) · 16 items including study and check events · behavior ·  · Independent short context exercise
- **Eyes open / closed · reports** (rest) · 32 items including study and check events · behavior ·  · Behavioral rehearsal of the paired resting-state study
- **Two speakers · attention** (speech) · 16 items including study and check events · decoder · Fz Cz Pz C3 C4 · https://pubmed.ncbi.nlm.nih.gov/25570209/
- **EMG · hand gestures** (gesture) · 96 items including study and check events · decoder · EMG1 EMG2 · PRAYCG independent feasibility pilot
- **EEG and EMG · paired movement** (hybrid) · 64 items including study and check events · decoder · C3 Cz C4 EMG1 EMG2 · PRAYCG independent feasibility pilot
- **Covert visual attention** (attention) · 64 items including study and check events · decoder · P3 P4 O1 O2 · PRAYCG independent feasibility pilot
- **Observed computer errors** (errp) · 128 items including study and check events · decoder · Fz Cz Pz · https://pubmed.ncbi.nlm.nih.gov/11577898/
- **Arithmetic workload** (load) · 64 items including study and check events · decoder · Fz Cz Pz · PRAYCG independent feasibility pilot
- **Rest · posterior alpha** (alpha) · 16 items including study and check events · alpha · O1 O2 · Independent eyes open and closed power comparison
