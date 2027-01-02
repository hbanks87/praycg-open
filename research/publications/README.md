# Research papers

How much does a timestamp change a result? Can a screen remove the response we hope to measure? Does the connection a reader sees in a story predict what they choose next? These are the questions behind the PRAYCG studies.

Hoyt Banks · Public research drafts awaiting peer review. Each entry links to the paper and its exact edition. [Reproduction guide](../reproducibility/README.md) · [Citations and checksums](CATALOG.json) · [Study directory](../studies/README.md)

**[Download the 19 PDFs together](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/PRAYCG_Research_Reading_Edition_1_0_0.zip)** · [Reading edition 1.0.0](https://github.com/hbanks87/praycg-open/releases/tag/praycg-research-edition-v1.0.0-20270102) · 2 January 2027

The twelve studies below keep their original dates, methods and results. The new edition shortens repeated qualifications and places limitations beside the findings they affect. Each paper title opens the edited PDF. The version beside it links to the original deposit.

[Timing and measurement](#timing-and-measurement) · [Gamma and artifact control](#gamma-and-artifact-control) · [Theory and commentary](#theory-and-commentary)

## Timing and measurement

### LabRecorder timestamps

**[When can an omitted XDF timestamp be recovered?](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_recovery_v0_5_ed1.pdf)** · [0.5](https://github.com/hbanks87/praycg-open/releases/tag/labrecorder-timestamps-v0.5-20261224) · [Recovery examples S1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/S1_Recovery_limits_ed1.pdf)

24 Dec 2026 · Writer simulations, a masked challenge and 49 public XDF files

The rule recovered 940 of 1,173 timing errors in a masked challenge. All 233 missed errors were ambiguous. Two different input sequences can produce identical stored fields. None of 49 public recordings justified a correction.

### Timestamp smoothing

**[When timestamp smoothing moves an EEG event to the wrong sample](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_smoothing_v0_1_ed1.pdf)** · [0.1](https://github.com/hbanks87/praycg-open/releases/tag/timestamp-smoothing-v0.1-20261224) · [Bench protocol 1.0](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Bench_Protocol_v1_0_ed1.pdf)

24 Dec 2026 · Five people, 1,406 visual events and simulated timing disruptions

Smoothing reduced average error from 9.93 to 4.33 rows but worsened 265 of 1,406 predictions. The best treatment depended on whether rows disappeared or timestamps shifted. The proposed physical experiment tests that distinction.

### SMED timing

**[One marker, three sample indices](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/SMED_Timing_v0_3_ed1.pdf)** · [0.3](https://github.com/hbanks87/praycg-open/releases/tag/smed-timing-v0.3-20261224)

24 Dec 2026 · SMED recordings, two per participant

Matching by onset time reproduced every smoothed visual prediction. The supplied row and fitted time differed by a median 2.017 seconds on the last visual trial. The analysis compared 44 recordings from 22 people. Changing the time convention affected phase consistency and classification differently.

### Dual optical timing

**[Two light sensors and two acquisition clocks](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Dual_Optical_v0_3_ed1.pdf)** · [0.3](https://github.com/hbanks87/praycg-open/releases/tag/dual-optical-timing-v0.3-20261224)

24 Dec 2026 · Two off-body Cerelog and Cyton+Daisy captures with ALS-PT19 sensors

The two historical held-out 95th percentiles were 7.30 and 5.25 ms. All six comparisons using the higher Cyton crossing exceeded 10 ms. The sensors observed the same light. Their agreement leaves the absolute display delay open.

### Burst morphology

**[How burst morphology can reverse apparent gamma–theta temporal order](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Burst_Morphology_v0_5_ed1.pdf)** · [0.5](https://github.com/hbanks87/praycg-open/releases/tag/burst-morphology-v0.5-20261224)

24 Dec 2026 · Constructed burst pairs and a secondary motor-imagery comparison

Changing burst shape reversed the lag score with both peak times fixed. Each sampled pipeline passed 45 of 98 conditions. They shared 44 passes. Interpreting the sign as the order of two neural events goes beyond that test.

## Gamma and artifact control

### Gamma Scalpel screening

**[When EEG artifact screening rejects the response under study](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Gamma_Scalpel_Screening_v2_1_ed1.pdf)** · [2.1](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-screening-v2.1-20261224)

24 Dec 2026 · EESM19, Cardiff, speech and phantom comparisons

Adding a gamma burst made some windows less likely to survive screening. Peak-to-peak screening had lower amplitude error on a phantom. The quota comparison had 10,480 eligible windows from 10,500 initial windows. Accuracy, retention and remaining contamination answer different questions.

### Gamma Scalpel correction

**[When timing errors turn gamma subtraction into a source of false detections](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Gamma_Correction_v0_3_ed1.pdf)** · [0.3](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-correction-v0.3-20261224)

24 Dec 2026 · Speech data from OpenNeuro ds005403 and two simulated clocks

With two simulated clocks, recovery reached 53.22% and 34.04% at the two frequencies. Both missed the sham criterion. Selection stayed fixed. The timing challenge used imposed transfers and the earlier experiments reused speech recordings.

## Stories, physiology and prediction

### MRED

**[When the competing connection wins](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/MRED_v0_6_ed1.pdf)** · [0.6](https://github.com/hbanks87/praycg-open/releases/tag/mred-research-v0.6-20261224)

24 Dec 2026 · Grob and colleagues’ animation study, 232 episodes from 61 viewers

Relationship ratings improved prediction of a later choice by 36.69%. The gain fell to 0.27% after removing eight observations and refitting. The crossed interval ran from −5.92% to +65.24%. The planned criterion failed. The next question is whether readers use their chosen relationship in a new situation.

### NUPI

**[Timing sensitivity of paired heart-rate classifications](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/NUPI_Window_Stability_20261224_ed1.pdf)** · [24 Dec 2026](https://github.com/hbanks87/praycg-open/releases/tag/nupi-window-stability-20261224)

24 Dec 2026 · Heart-rate comparisons across four datasets

In the quiet-rest comparison, five of 44 people met the rule at each of two starting times. Only one person met it at both. The membership analysis was exploratory. The signed difference, its magnitude and a reversal are separate outcomes.

### CET-R

**[How much acoustic information survives an EEG encoding model?](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/CET_R_v0_5_ed1.pdf)** · [0.5](https://github.com/hbanks87/praycg-open/releases/tag/cetr-research-v0.5-20261224)

24 Dec 2026 · Continuous speech and a separate degraded-speech comparison

The best mean error reduction was 0.23411% in continuous speech. Acoustic features still predicted residual activity. The continuous-speech comparison covered 374 recordings from 19 people. In the separate degraded-speech comparison all six adjusted intervals included zero.

### API-A

**[Does a cardiac index improve forecasts of game performance?](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/API_A_v0_4_ed1.pdf)** · [0.4](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.4-20261224)

24 Dec 2026 · CEPAV game performance records

The index improved on a simpler training-selected rival by 0.062%, far short of the 5% target. The interval ranged from −0.132% to +0.256% across 1,307 forecasts for 272 players. Discriminating activities and predicting performance are different tests.

### Action or relationship

**[Does neural activity follow an action or its narrative relationship?](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/04_Action_or_Relationship_v0_2_ed1.pdf)** · [0.2](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.16.0)

15 Dec 2026 · Two edits of each film in the same 34 viewers

When each viewer had equal weight, two films pointed in opposite directions. The primary film’s two edits also disagreed. This revision compares saved summaries. Read the two update pages before the earlier text.

## Theory and commentary

These documents cover proposals and their history. The [current theory guide](../theory/master/README.md) follows the revisions to the original framework.

- [PRAYCG working theoretical paper · 0.6](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/PRAYCG_Working_Theory_v0_6_ed1.pdf). An early account of the three film conditions. The current theory guide tracks the later revisions.
- [State-locked handoff compendium · 1.0](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/State_Locked_Handoff_Compendium_v1_0_ed1.pdf). Read this first for both the model and the analysis. The two shorter notes below present its parts separately.
- [State-locked handoff model · 1.0](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/State_Locked_Handoff_Model_v1_0_ed1.pdf). The hypothesis behind aligning responses to an individual transition.
- [State-locked handoff analysis · 1.0](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/State_Locked_Handoff_Analysis_v1_0_ed1.pdf). The rules for comparing transition time with film time, including failure criteria.
- [Schrödinger’s Protocol · 1.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Schrodingers_Protocol_v1_1_ed1.pdf). A personal essay on why it took so much equipment to ask whether care leaves a trace.

## Film pilot

[Arrival · Paper I](../studies/reports/Arrival_LatestMods/README.md) examines a remembered scene and a possible later recurrence in one viewer. The film summary keeps that question separate from the film-wide event tests.

## Citation and earlier editions

Cite Hoyt Banks, the original year, paper title and study version. For this text, add “Reading edition 1.0.0, 2 January 2027” and the [collection link](https://github.com/hbanks87/praycg-open/releases/tag/praycg-research-edition-v1.0.0-20270102). The [bibliography](../bibliography/README.md) records upstream data and method sources. [Earlier research deposits](../../docs/release-history/README.md#research-releases) retain their own scope and dates.
