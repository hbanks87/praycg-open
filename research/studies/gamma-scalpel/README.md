# Gamma Scalpel studies

Gamma Scalpel evaluates EEG artifact screening against recorded peripheral activity and signal preservation at equal retained duration.

## Research manuscripts • 19 December 2026

The two Gamma Scalpel papers supersede the combined v1.8 draft. Screening asks which windows survive selection. Correction asks which detections survive processing of a fixed selection. The correction experiments repeatedly use eight speech recordings. The burst study and SMED timing study also share motor imagery data. Reused observations count once.

[Gamma Scalpel screening v2.0](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Screening_v2_0.pdf) · The protected screen met both held-out criteria. Peak-to-peak screening had lower amplitude error and muscle leakage on a conductive phantom.

[Gamma Scalpel correction v0.2](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Correction_v0_2.pdf) · Shared timing helped under a common delay but failed to track the jaw with opposing offsets. No estimated correction met every sham criterion.

[Current Gamma Scalpel release and verification files](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-studies-20261219)

[December 15 archive, including the other three papers and historical versions](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/Six_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/SHA256SUMS.txt)

## Earlier combined paper v1.8 | 15 December 2026

[Gamma Scalpel methods v1.8](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Gamma_Scalpel_Methods_v1_8.pdf) · [Editable papers, figure tables, code and checks](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Five_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/SHA256SUMS.txt)

At 75% retained time the broad screen lost 4.30 and 8.78 percentage points of assigned 53.75 Hz bursts at 2 µV. The MNE muscle comparison used a 110–140 Hz band unavailable at 125 Hz sampling. The new detection comparison reused eight speech recordings. Its false-alarm bounds and timing stress tests preclude recommending automatic correction.

## Earlier methods paper v1.7 | 15 December 2026

[Gamma Scalpel methods v1.7](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Gamma_Scalpel_Methods_v1_7.pdf). A detector can preserve a signal during screening and still miss it in the retained data. In speech EEG, weak simulated bursts were barely distinguishable from background even after pooling 16 repetitions.

The experiment adds bursts after selection. A screen that retains a window and a detector that finds a signal in it answer different questions. See the [aggregate tables and checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Research_Evidence_20261215.zip).

## Earlier methods paper v1.6 — 11 December 2026

The paper incorporates the completed 80-person reserved evaluation, later dual-band development, reference geometry and speech transfer. The first reserved evaluation passed 9 of 13 gates and failed the joint criterion; later analyses reused that cohort. Preserving average added response per retained second does not mean preserving every burst. The eight-person speech test preserved selected-window membership but did not establish reliable individual amplitudes or cortical origin.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.6-20261211) · [Paper PDF](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/Gamma_Scalpel_Methods_v1_6.pdf) · [Supplement PDF](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/Gamma_Scalpel_Supplementary_Information_v1_6.pdf) · [Checksums](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/SHA256SUMS.txt) · [Citation](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/CITATION.cff)

[Publication package](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/Gamma_Scalpel_v1_6_Publication_Package.zip) · [Previous v1.5 deposit and v1.4 base archive](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.5-20261206)

Extract v1.6 and run `python verify_publication.py` to check the listed files. Run `python manuscript_source/derive.py` in a working copy to rebuild Table 9 and the Figure 9 data. The earlier archives remain separate. Raw recordings and model caches require separate access.

Original PRAYCG code is MIT licensed; the manuscript and original figures are CC BY 4.0. Dataset and upstream software terms remain separate. [Rights and attribution](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/RIGHTS_AND_ATTRIBUTION.txt)

## Known additions and background choice

In 15 participants with enough data for 16-window averages, the local measurement covered its own known spectral response at both electrodes in 96.5% and 96.6% of estimates at 38.75 and 53.75 Hz. For total injected power those rates were 81.3% and 78.6%. Nearby controls lowered average error for a different, wider band measurement, but individual estimates remained imprecise.

The two-control follow-up used the original eight development participants. Across all retained time, it improved error by only 1.1% and 2.2%. See Supplement S19 for support and selection limits.

## Earlier repeated-measurement study, 8 December 2026

Repeated power averaging improved recovery of a known added component in six qualifying, previously unused participants from the public speech dataset. Moving from one to sixteen target windows reduced mean current-reference power error by 62.1% at 38.75 Hz and 64.9% at 53.75 Hz. Sixteen windows pool 32 seconds of target recording; this does not establish that precision for a single brief natural event.

Matching independent background periods showed no clear advantage over random backgrounds in that six-person comparison. The later test of nearby controls changed the distance in time between target and reference. The two comparisons answer different questions.

## Earlier methods paper v1.3

The 29 November 2026 revision retains the EESM19/Cardiff/Flicker benchmark and adds the later development and external-audit findings, including failed warning transfer, response-preservation trade-offs and limits on identifying artifact sources. No new automatic veto or replacement policy is adopted.

The deposit contains a 22-page manuscript, 14-page supplement, editable documents, figures, tables and 24 dated follow-up archives. The standard-library verifier checks 764 archived-file identities and reproduces the reported decisions from saved scores and derived tables. This is distinct from a new full raw-waveform replay or independent-investigator replication.

[Release and complete publication package](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.3-20261129) · [Paper PDF](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.3-20261129/Gamma_Scalpel_Methods_v1_3.pdf) · [Supplement PDF](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.3-20261129/Gamma_Scalpel_Supplementary_Information_v1_3.pdf) · [Changelog](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.3-20261129/CHANGELOG.txt) · [Checksums](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.3-20261129/SHA256SUMS.txt)

Cite Banks, H. (2026), *EEG artifact screening across datasets using peripheral recordings and gamma response preservation*, version 1.3. Original benchmark code is MIT licensed; the manuscript and original figures are CC BY 4.0. Upstream materials retain their own terms and notices. The deposit includes citation metadata and the rights/replay scope. Earlier releases and their stated evidence remain available.

## Methods paper v1.2

The paper adds a recorded 40 Hz audiovisual-flicker evaluation to the EESM19/Cardiff benchmark, with a three-person MultiModal Vigilance supplement. The primary flicker EEG comparison includes 68 usable participants, including 24 in the 40 Hz arm. Primary EEG and matched EEG/eye analyses retain their separate support.

Neither finer Gamma score established a joint benefit over broad Gamma in recorded-response preservation and measured eye activity. The evaluation reports both response strength and time-standardized total response. The small MMV pilot supports an 8–11 Hz fundamental response and leaves gamma-preservation validation open.

The publication package contains the manuscript, supplement, figures, tables, code, frozen models, source inventories, notices and verification records. Raw Flicker and MMV downloads are acquired separately. Use the package's `SHA256SUMS.txt` and reproduction instructions. [Publication and downloads](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.2-20261125)

Original benchmark code is MIT licensed. The manuscript and original figures are CC BY 4.0. Datasets and upstream software retain their own terms. Cite Banks, H. (2026), *EEG artifact screening across datasets using peripheral recordings and gamma response preservation*, version 1.2. AI-assisted implementation and drafting are disclosed in the deposit. [Paper and licensing record](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-methods-v1.2-20261125)

## Earlier development — November 2026

The completed November 28 separate-risk comparison retained 283 versus 275 planted 38.75 Hz bursts in EESM19, while 53.75 Hz retention fell from 299 to 290, across 390 assigned bursts per frequency and nine participants. The MMV comparison retained more bursts at both frequencies, while measured muscle exposure and amplitude preservation remained mixed. This is development evidence, with participant-separated fitting and substantial prior exposure to evaluation recordings.

The [Gamma Scalpel topic](../../theory/gamma-scalpel/README.md) tracks the research question and current interpretation. The [Workbench endpoint map](../../algorithms/public-alpha-11-13.md) identifies the shipped worker and its measured-reference requirements.
