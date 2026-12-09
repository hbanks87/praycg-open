# API-A: fixed cardiac composite and independent outcomes

## Research paper v0.1 — 6 December 2026

API-A combines baseline-referenced heart rate, RMSSD, SDNN and absolute heart-rate slope. The [theory page](../../theory/api-a/README.md) and [concept definition](../../concepts/autonomic-availability.md) specify the fixed score. Its proposed availability interpretation requires an independent demand or regulatory outcome and comparisons with simpler cardiac measures.

The paper retains inconclusive rating comparisons and the condition-dependent learned-model result. In the Auricle expansion, 18 participants were audited and 10 qualified for modeling. Held-out mean absolute error was 2.108 mmHg for fixed API-A versus 4.123 for the fixed HR + RMSSD comparator on the specified moving-reference pressure outcome. The gain was chiefly slope-related; all ten fitted signs opposed the proposed higher-availability/less-deviation direction. ECG review was AI-only, and respiration adjustment did not qualify.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.1-20261206) · [Paper PDF](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.1-20261206/API_A_Research_Paper_v0_1.pdf) · [Publication package](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.1-20261206/API_A_v0_1_Publication_Package.zip) · [Checksums](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.1-20261206/SHA256SUMS.txt) · [Citation](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.1-20261206/CITATION.cff) · [Rights](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.1-20261206/RIGHTS_AND_ATTRIBUTION.txt)

The package contains the paper, editable source, dated evidence, source inventories and verification program. Run `python verify_publication.py` from its extracted directory to check shipped file/source-export identities. It does not replay every raw ECG analysis or validate the interpretation. Source recordings, large caches and the appropriate environment are separate prerequisites. Preserve dataset and upstream software notices alongside the original PRAYCG code's MIT license and the manuscript/original figures' CC BY 4.0 terms.

## Later shared-reference sensitivity — 6 December 2026

A subsequent exploratory analysis kept the formula, ECG cleaning, predictor values and modeled participants unchanged while holding the pressure reference at repeat 2. The API-A mean-error advantage over HR + RMSSD fell from 48.9% on the original outcome to 1.1% on the shared-reference outcome. Predicting no change outperformed API-A on that outcome. API-A retained a modest RMSE advantage over HR + RMSSD, so the result is not a loss of improvement under every error measure.

This sensitivity limits the scope of the original prediction result; it is not a general falsification of API-A. The outcomes answer different questions and their raw errors should be compared within each outcome. This was post-result development, not an outcome-blind replication. The dated summary is additional to the v0.1 paper; its separate working files are not included in that deposit or uploaded here.

The next substantive test needs an independently defined challenge and outcome, appropriate baseline, measured respiration and reserved evaluation, without tuning the fixed formula to the result.

[Studies](../README.md) · [Reproducibility](../../reproducibility/README.md) · [Bibliography](../../bibliography/README.md)
