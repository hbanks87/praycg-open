# Gamma Scalpel 3.2.0

[Research papers](../../research/studies/gamma-scalpel/README.md) compare which events are retained and what happens to a retained event. Gamma Scalpel 1.0, 2.0 and 3.2 identify analysis modes. Each paper has its own revision number.

[Analysis Forge](analysis.md) · [Workflow](workflow.md) · [Software checks](validation.md)

Open **Analysis Forge → Analyze → Gamma Scalpel**. Expand **Validation and historical plans** for the demonstration or timing inspection. The active regional worker identifies itself as 3.2.0. Retain the original version when reopening older reports.

## First run

Start with the generated demonstration. Open the 3.2 report and locate Same movie positions, Timing and window support, Measured eye and muscle associations, and the regional stress tests. The demo uses simulated clocks, EEG, two eye channels and three muscle channels. Synthetic results are for learning and software verification.

## Comparing the same positions

1. Select one recording and a verified electrode map. A uses Cz, C3, C4, P7 and P8. B uses Fz, F3, F4, Pz, P3 and P4. T5 and T6 are aliases of P7 and P8. Missing groups stay unavailable.
2. Identify the calibration and test intervals from recorded evidence. Select the two conditions in the order you intend to subtract. A blank selection defaults to Target minus Override when available. Confirm independent calibration only if it was actually separate. Unconfirmed calibration preserves the raw route.
3. Open Positions and prior work. Use Template to create a new CSV. Complete the rows from independent playback evidence. Never fill in positions by finding interesting EEG. Load CSV, then use these details and save the choices. The saved copy is frozen. Reimport after any change.
4. Review the status for every position before interpreting any contrast. Compare the supplied playback times against the independent log. If the evidence is missing, leave the map empty. The older condition averages remain available.

## Movie position CSV

Use UTF-8 with a header. One row describes one two-second presentation. Supply matching rows for the other viewing, including exclusions when known.

    source_sha256,clip_sha256,label,start_s,position_s,status,uncertainty_ms,evidence

| Column | Meaning |
| --- | --- |
| source_sha256 | SHA-256 of the recording file. Enter it if the field is blank. |
| clip_sha256 | SHA-256 of the identical movie edition shown in both viewings. Different encodings must be reconciled independently before designing a comparison. |
| label | Exact spelling of the test condition in the interval records. |
| start_s | Recorded seconds from the first EEG sample, even when the selected analysis starts later. This differs from the Forge manual interval editor, which uses the prepared window start. |
| position_s | Movie time at the start of those two seconds. Use the same value in both viewings. The maximum precision for both time columns is six decimal places. |
| status | Use continuous only for uninterrupted normal-speed presentation supported by playback records. Use review for pauses, drops, rejected flashes or unknown evidence. |
| uncertainty_ms | Documented nonnegative bound on mapping uncertainty. Values above 100 ms are withheld. Zero requires justification. Use the measured timing uncertainty for the analysis. |
| evidence | Short reference to the independent playback or optical record. Avoid names or personal notes. |

Use a distinct comparison for a repeat of the same material. Provide no overlapping recording or movie intervals. The same clip and movie time must appear once in each viewing. The two-second period including its timing margin must lie inside the designated block. A missing partner or interrupted viewing excludes the pair. Keep a separate record of planned positions to catch any absent from both viewings. A mismatched recording, duplicate or overlapping window invalidates the map.

## How to read the outcome

Power is the mean native Hann periodogram density for the chosen bins, averaged over electrodes in linear units, then transformed to log10. The primary band spans 30 Hz up to but excluding 45 Hz. D is the left-minus-right change in A minus that change in B. D above zero means A changed more positively. Both groups can fall. The stronger opposing result requires A to rise and B to fall.

| View | Interpretation |
| --- | --- |
| All raw | Complete matched scalp positions with usable EEG. |
| EEG range and eye plus muscle screens | Each comparator retains the floor of 75% of a usable pool of at least four pairs. One ranks maximum EEG peak-to-peak. The other ranks the worse of the eye and muscle ranks, using maximum burden across each pair. Ties follow clip and position order. Both use the reference pool when it is large enough. These are additional paired sensitivity comparisons, distinct from retained historical screens. |
| Same pairs raw | Unadjusted measurements for the exact pairs eligible for the primary model. |
| Predicted | The log-power contribution predicted by the fixed calibration. |
| Adjusted | Observed minus predicted. The raw-to-common change reflects selection. The common-to-adjusted change reflects the model. Their sum equals the full change. |
| Local and same-band sensitivity | Alternative fits, each shown alongside the primary calculation on the same positions. A sign change warrants investigation. No automatic selection. |

The primary map retains 3.1's role-pooled reference features, using 1 to below 15 Hz for EOG and 65 to below 90 Hz for EMG where supported. Mark missing modalities as unassessed. Inspect the model name and reference list. A common fit needs at least 20 calibration and eight evaluation windows plus variation and full support. The standardized ridge penalty is 0.10 times the number of calibration rows. No evaluation mean is subtracted. The primary model checks the nominal alignment and both supplied offset bounds. Review intermediate shifts separately. Channel-level secondary fits use nominal alignment. Inspect extrapolation counts.

PairedViews gives per-condition sample variance of log power, residual variance and the separate variance of paired D. Variance requires at least two pairs. Report pair coverage separately from the number of participants. The reported sign is descriptive. Generalization requires new participants, counterbalanced order and independently checked task performance.

## Evidence underneath the report

- PositionReview and PairedWindows preserve pairing, screen membership, exclusions and available predictions. Selection separates support effects from model effects. Check missing electrode or reference evidence and the supported duration for each band.
- Clocks, WindowSupport and Windows separate timestamp evidence, annotations, native support and range problems. A timestamp review can prevent a paired estimate. Raw intervals over 1.5 nominal are diagnostic flags. Inspect individual gaps alongside the median.
- Pickup shows calibration and held-out Spearman associations between log power and each reference, including individual sites. LocalFit and LocalScores show joint channel-level sensitivity. Common task responses may create these associations.
- OrderTrials and OrderTests use copies with a 400 ms cosine-squared envelope in A alone, B alone, equally or unequally in both. The central carrier is 38.75 Hz. Extended mode adds 33.75 and 43.75 Hz. The reference-pickup challenge also adds a 2 µV waveform to each reference. Fixed-reference cancellation is algebraic. Equal added voltages can produce unequal power changes.
- Resolution compares broad, 5 Hz and 2.5 Hz windows on identical supported copies, including off-target change and distortion. A single broad band has no adjacent-bin localization test. A fine band still needs independent evidence of better discrimination and preservation.
- Plain_English and Decisions preserve a local explanation, with the saved data tables available for checking. Effects, Conditions and the original comparison panels still describe whole conditions. Only the explicitly paired tables use identical positions.

## Timing and limits

Inspect XDF timing can run before a spectral analysis. It loads native XDF timestamps twice with smoothing off, once with clock synchronization off and once with it on. The interval review uses the 95th percentile of absolute relative deviation from the positive median among intervals up to 2.5 times that median. The existing limits are 15% deviation and 5% difference between inferred and nominal rate. The inspector reports repeats, reversals and long gaps separately. A host timestamp is a receipt time. Unobserved ADC timing and absolute display delay remain unresolved.

A region may still contain eye, muscle, motion, reference and task effects after adjustment. A remaining difference cannot identify the cortical source, psychological meaning or a successful artifact removal. The next validation needs a measurable driven response, independent eye and muscle channels, separate calibration and matched control periods in the same people. Keep findings exploratory until tested.

Prior-work search covers the current workspace. Search other sources separately.
