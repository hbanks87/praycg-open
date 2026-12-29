# Neuroscience benchmarks for Public 12.0.0

[Features](features.md) · [Setup](installation.md) · [Study workflow](workflow.md) · [Verification](validation.md)

Start in **Choose Protocol → Neuroscience benchmarks** or **Analysis Forge → Benchmarks**. These 47 studies have their own runs and reports. Existing Protocol Atlas locks and Forge analysis plans remain separate.

## Try Visual P3b first

1. Search for `p3` and select **Visual P3b · delayed response**. Review the instructions, required channel and planned measurement. Leave the seed at its initial value.
2. Select **Demo**. Open **View report** and check the simulated origin, trial counts, retained data and difference at Pz. The example has a deliberately strong effect to make software errors easier to spot.
3. Use **Private bundle** and **Verify ZIP…** to check the exported report. Use **Open saved run…** to revisit a run. A report bundle contains events and responses. Keep it private pending review.

## Record and score a pilot

1. Use **Practice** to rehearse. Check the signal source, montage, sampling rate, units, timing and study requirements before recording. A benchmark does not start the main Workbench runner.
2. Start your acquisition streams separately. Select **Replicate with LSL…**. In LabRecorder select the new `PRAYCG_NB_` marker outlet for this run and the actual signal outlets. Start recording, verify activity and then press Space. Escape marks a run incomplete. Stop LabRecorder separately and close the saved XDF.
3. Select **Score run** to review responses. Use **Attach recording…** for signal analysis of the corresponding completed LSL run. Match its unique marker stream and verify the selected signal stream, labels and units. The XDF path uses clock correction without timestamp smoothing.
4. If sensors are on separate devices, prepare one reviewed time-aligned input first. For NPZ use `data` (sample × channel in µV), `names` (Unicode array), `times` (seconds on the original presenter clock), `fs` (scalar) and the exact `uid` from `lock.json`. Keep source identities, transforms and alignment evidence. A shared name cannot establish synchronized signals.
5. Open **View report**. Check event counts, response accuracy, excluded intervals and timing before reading an estimate. Each review writes a separate result. **Verify ZIP…** checks file integrity. It cannot certify the origin, scientific validity or permission to publish.

## Interpretation

These are short, original pilot adaptations. Some materials repeat. Language items lack independent norms. Source memory needs both outcomes. Two trials per class is a software minimum only. Plan more independent items and participants before inference. Windows and region labels are fixed before presentation. The language pilots use Cz/Pz. They cannot reproduce a CPz endpoint. Scoring uses raw supplied units after declared conversion, no additional filter or reference, a 200 ms baseline and trial resampling. Never interpret an ERP difference as proof of semantic integration or empathy. The delayed response helps separate movement from target timing. A pitch contrast still confounds rarity and frequency. Simple counts have a fixed expected answer and cannot establish attention. Practice and behavior-only reports make no physiological claim.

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

Score later against entire unseen blocks. Six-choice serial letter and object-word tasks use three presentations per item and average target probabilities only for complete groups. The xDAWN-style filter uses the covariance of the training target average relative to epoch covariance. Motor comparisons use log variance, two extreme CSP projections, 8–12/13–20/20–30 Hz filter banks and a log-Euclidean covariance centroid. SSVEP uses two harmonics and three subbands in its filter-bank variant. Visual flicker is optional. No flicker is shown by Demo. A desktop scheduler cannot certify the intended refresh or acoustic timing. No real-time control or assistive operation is enabled.

Inputs, scaling and supervised projections are fold-specific. Additional aligned EOG and EMG channels provide a separate nuisance-only comparison. Compare against the shuffled training baseline. All rates refer to retained trials and are not held-out participants. The trials repeat familiar stimuli. Repetition, motor behavior, artifacts and position can carry condition information.


## Task index

Counts include study and check events. They are schedule lengths, not numbers of independent observations. The last column identifies background reading or the scope of a local adaptation. Use the task instructions to check required equipment and responses.

### Event-related potentials (13)

| Task | Search ID | Items | Channels or input | Basis |
| --- | --- | ---: | --- | --- |
| Visual P3b · delayed response | `p3` | 160 | Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/33099010/) |
| Three-tone oddball · distractor | `p3a` | 164 | Fz Cz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/10348317/) |
| Auditory P3b · targets | `aud` | 164 | Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/10348317/) |
| N400 · same word, two contexts | `n400` | 48 | Cz Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/33099010/) |
| P600 · revising a sentence | `syntax` | 24 | Cz Pz | [Method reference](https://doi.org/10.1016/0749-596X%2892%2990039-Z) |
| N400 and late response · context | `context` | 12 | Cz Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/32582884/) |
| Recognition · studied or new | `old` | 96 | Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/10683669/) |
| Source memory · location | `source` | 128 | Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/10683669/) |
| LPP · affective and everyday scenes | `lpp` | 32 | Cz Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/10699350/) |
| Reward · two doors | `rewp` | 160 | Fz Cz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/32450114/) |
| Pe · response errors | `pe` | 192 | Cz Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/11577898/) |
| CNV · anticipation | `cnv` | 192 | Fz Cz | [Method reference](https://www.nature.com/articles/203380a0) |
| CDA · spatial memory | `cda` | 192 | P3 P4 | [Method reference](https://pubmed.ncbi.nlm.nih.gov/15085132/) |

### Posterior power (1)

| Task | Search ID | Items | Channels or input | Basis |
| --- | --- | ---: | --- | --- |
| Rest · posterior alpha | `alpha` | 16 | O1 O2 | Independent eyes open and closed power comparison |

### Behavior (22)

| Task | Search ID | Items | Channels or input | Basis |
| --- | --- | ---: | --- | --- |
| Stroop · color conflict | `stroop` | 96 | Responses | Stroop (1935), DOI 10.1037/h0054651 |
| Sustained attention · digit go/no-go | `sart` | 96 | Responses | Robertson et al. (1997), DOI 10.1016/S0028-3932(97)00015-8 |
| Posner · spatial cueing | `posner` | 96 | Responses | Posner (1980), DOI 10.1080/00335558008248231 |
| Attentional blink · two digits | `blink` | 192 | Responses | Raymond et al. (1992), DOI 10.1037/0096-1523.18.3.849 |
| Working memory · 2-back | `nback` | 96 | Responses | Kirchner (1958), DOI 10.1037/h0043688 |
| Sternberg · memory search | `stern` | 96 | Responses | Sternberg (1966), DOI 10.1126/science.153.3736.652 |
| Simon · spatial conflict | `simon` | 96 | Responses | Simon and Rudell (1967), DOI 10.1037/h0024643 |
| Task switching · numbers | `switch` | 96 | Responses | Rogers and Monsell (1995), DOI 10.1037/0096-1523.121.2.207 |
| Probabilistic reversal · two choices | `reverse` | 96 | Responses | Independent two-option probabilistic learning exercise |
| Delay discounting · choices | `discount` | 96 | Responses | Independent hypothetical intertemporal choice exercise |
| Four decks · uncertain outcomes | `decks` | 96 | Responses | Simplified four-deck task informed by Bechara et al. (1994). No clinical scoring. |
| Paired-associate learning | `pairs` | 48 | Responses | Independent cued paired-associate exercise |
| False recognition · related lures | `false` | 36 | Responses | Roediger and McDermott (1995), DOI 10.1037/0278-7393.21.4.803 |
| Subsequent memory · word encoding | `subsequent` | 108 | Responses | Independent subsequent recognition exercise |
| Affective priming · words | `prime` | 96 | Responses | Independent evaluative priming exercise |
| Perspective taking · belief | `perspective` | 16 | Responses | Independent belief-location stories after Wimmer and Perner (1983) |
| Social inclusion · fictional allocation | `social` | 32 | Responses | Independent written scenarios, no deception or live peers |
| Emotion regulation · reframing | `regulate` | 32 | Responses | Independent text-based reappraisal exercise |
| Ambiguous figure · cube | `ambiguous` | 16 | Responses | Independent Necker cube percept report |
| Visual masking · letters | `mask` | 96 | Responses | Independent masking demonstration requiring photodiode calibration |
| Narrative prediction · endings | `predict` | 16 | Responses | Independent short context exercise |
| Eyes open / closed · reports | `rest` | 32 | Responses | Behavioral rehearsal of the paired resting-state study |

### Offline decoding (11)

| Task | Search ID | Items | Channels or input | Basis |
| --- | --- | ---: | --- | --- |
| P300 · six-letter speller | `letters` | 432 | Cz Pz Fz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/19174332/) |
| P300 · object selector | `objects` | 432 | Cz Pz Fz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/19174332/) |
| SSVEP · four targets | `ssvep` | 48 | O1 O2 | [Method reference](https://pubmed.ncbi.nlm.nih.gov/26035476/) |
| Motor · imagine movement | `imagery` | 48 | C3 Cz C4 | [Method reference](https://pubmed.ncbi.nlm.nih.gov/22010143/) |
| Motor · execute movement | `movement` | 48 | C3 Cz C4 | [Method reference](https://pubmed.ncbi.nlm.nih.gov/22010143/) |
| Two speakers · attention | `speech` | 16 | Fz Cz Pz C3 C4 | [Method reference](https://pubmed.ncbi.nlm.nih.gov/25570209/) |
| EMG · hand gestures | `gesture` | 96 | EMG1 EMG2 | PRAYCG independent feasibility pilot |
| EEG and EMG · paired movement | `hybrid` | 64 | C3 Cz C4 EMG1 EMG2 | PRAYCG independent feasibility pilot |
| Covert visual attention | `attention` | 64 | P3 P4 O1 O2 | PRAYCG independent feasibility pilot |
| Observed computer errors | `errp` | 128 | Fz Cz Pz | [Method reference](https://pubmed.ncbi.nlm.nih.gov/11577898/) |
| Arithmetic workload | `load` | 64 | Fz Cz Pz | PRAYCG independent feasibility pilot |
