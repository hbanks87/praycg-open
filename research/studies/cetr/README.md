# CET-R: sensory calibration, timing and interpretation

## What remains after predicting sound?

[CET-R 0.5](../../publications/README.md#cet-r) · The best mean error reduction was 0.23411% in continuous speech. Acoustic features still predicted residual activity. The continuous-speech comparison covered 374 recordings from 19 people. In the separate degraded-speech comparison all six adjusted intervals included zero.

## Earlier paper v0.4 | 15 December 2026

[CET-R v0.4](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/CETR_Research_Paper_v0_4.pdf). Viewers who correctly anticipated the original action more often remembered a changed ending one week later. Adding neural measurements produced small, uncertain gains across separate studies.

The ending analysis estimates prediction error on ten held-out viewers. The confidence interval includes zero. The separate spoken and imaging studies use different samples. See the [aggregate tables and checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Research_Evidence_20261215.zip).

## Earlier research paper v0.3 — 11 December 2026

The original audiobook benchmark through analysis v0.6 included 19 people and 374 recordings, calibration and regularization comparisons, residual acoustic probes and unsuccessful personal penalty selection. Its highest mean predictive skill is **0.23411% error reduction**, not 23.4% or a percentage of meaning. Acoustic information remains detectable in the residual.

In a separate experiment, all 19 listeners reported a clarity benefit from matching text. All six adjusted intervals for the EEG cue effects included zero. Scaling the predicted EEG on separate sentences moved forward skill from −0.0912% to +0.0314%. The positive average concealed opposite errors across the two speech formats. Sound still predicted part of the residual.

Subtracting the same sensory prediction from two conditions leaves their difference unchanged. Such a residual contrast cannot by itself establish meaning-specific activity. Sensory prediction, context effects and retained learning need distinct endpoints and evidence.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/cetr-research-v0.3-20261211) · [Paper PDF](https://github.com/hbanks87/praycg-open/releases/download/cetr-research-v0.3-20261211/CETR_Research_Paper_v0_3.pdf) · [Revised research package](https://github.com/hbanks87/praycg-open/releases/download/cetr-research-v0.3-20261211/CETR_v0_3_Publication_Package_Privacy_1.zip) · [Checksums](https://github.com/hbanks87/praycg-open/releases/download/cetr-research-v0.3-20261211/SHA256SUMS.txt) · [Citation](https://github.com/hbanks87/praycg-open/releases/download/cetr-research-v0.3-20261211/CITATION.cff) · [Rights](https://github.com/hbanks87/praycg-open/releases/download/cetr-research-v0.3-20261211/RIGHTS_AND_ATTRIBUTION.txt)

Use the revised ZIP checksum on the release page. The original checksum list covers the initial deposit. Run `python verify_publication.py` from the extracted package to check the shipped file and source-export identities. Full analysis replay also needs the pinned source datasets, recorded environments and omitted model arrays/caches. Paper v0.3 covers benchmark versions through 0.9. [The preceding deposit](https://github.com/hbanks87/praycg-open/releases/tag/cetr-research-v0.2-20261206) retains the earlier material.

Read the [December 6 Contact anchor correction](../contact-pilot/PROVENANCE_CORRECTION_2026_12_06.md) with the historical snapshot. The original anchors were predeclared and participant-blinded; missing runner registration does not override that provenance.

## Historical research snapshot v0.1

The 44-page [research snapshot PDF](https://github.com/hbanks87/praycg-open/releases/tag/cetr-research-v0.1-20261128) covers results through 10 November and subsequent interpretation corrections. The supporting ZIP was withdrawn because it included individual study records.

The tested models have yet to establish dependable sensory subtraction that transfers across the movie recordings. Contact A2/A3 residuals retain their meaning as activity unexplained by the fitted models. [Current theory account](../../theory/cetr/README.md)


CET-R is a research methodology for checking what a fixed sensory model can predict before interpreting what remains. A signed residual is unassigned response; it does not isolate narrative meaning.

Download the [synthetic calibration reproduction](cetr-synthetic-calibration-20261110.zip) and check [SHA256SUMS.txt](SHA256SUMS.txt). It contains the original calibration engine, 144-event known-answer generator, independent numerical/adverse-input audit, pinned dependencies, expected outcomes and source hashes. No real EEG or derived recording caches are included. Its fresh software checks are recorded inside the archive.

The engine uses training-only templates, reserved presentations, independent eye/muscle screens when available, fixed spectral/waveform definitions, all-channel/region reporting and explicit unavailable states. Physical acquisition, delivery, model prediction, artifact limits and interpretation remain separate gates. The existing Workbench Research Pilot Tools expose calibration preparation/analysis and the separate randomized context/delayed-outcome pilot; no human effect is established by their synthetic workflow tests.

## Turn Around: scoped historical evidence

The November 9 reconstruction preserved 82,644 source rows and signal values. It used retained acquisition timestamp endpoints and same-chunk host Unix/LSL associations, interpolating internal rows. This is acquisition-associated timing, not authenticated onboard hardware time. Its held-out light intention-marker mean absolute edge error fell from 543.049 to 62.436 ms. A separate Control-A-only 56 ms effective sensor/display offset, frozen for the other five pulses, produced 6.436 ms mean and 11.639 ms maximum held-out absolute error. That constant is **not an EEG timestamp correction**. These were previously inspected historical recordings, not fresh prospective confirmation.

The November 10 EEG positive-control comparison trained on two Control flashes and reserved four later flashes. All 192 event/channel supports passed its fixed gross/source screen. Nevertheless, equal-channel mean skill versus zero event-related change was negative for raw onset/offset (-56.99%/-146.49%) and coarse alpha onset/offset (-37.88%/-45.38%). A central-group raw onset result of +72.83% became -0.11% under the fixed linear-detrend sensitivity. This sensitivity does not identify neural or artifact origin. Six flashes and differing histories/durations do not establish a general sensory encoder or absence of neural responses.

[Evidence provenance](EVIDENCE.json) binds the historical method/summary sources by SHA256 without exposing recording IDs or machine paths. The real-data clock and EEG results are documentary evidence here; the downloadable generated example does not reproduce them. Original recordings, EEG windows, source-identity logs, movie files and historical numerical caches remain separate.

The calibration presenter and context/persistence experiment answer different questions. The latter manipulates excerpt order, which also changes transitions/sensory history, and uses draft delayed measures with two-rater scoring and missing-outcome limits. Persistent physiology alone is not evidence of understanding. Independent physical timing, participant outcomes, measure validation and genuinely reserved films/people remain outstanding.
