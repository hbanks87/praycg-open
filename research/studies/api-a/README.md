# API-A: fixed cardiac composite and independent outcomes

## Forecasting the next game

[API-A 0.4](../../publications/README.md#api-a) · The index improved on a simpler training-selected rival by 0.062%, far short of the 5% target. The interval ranged from −0.132% to +0.256% across 1,307 forecasts for 272 players. Discriminating activities and predicting performance are different tests.

## Earlier paper v0.3 | 15 December 2026

[API-A v0.3](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/API_A_Research_Paper_v0_3.pdf). The fixed cardiac score showed a repeatable pattern during development. General predictive advantage and an interpretation as autonomic availability remain unestablished.

The [original v0.3 release](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.3-20261215) includes the editable manuscript and PDF. The earlier evidence package below covers v0.2.

## Earlier research paper v0.2 — 11 December 2026

API-A combines baseline-referenced heart rate, RMSSD, SDNN and absolute heart-rate slope. The [theory page](../../theory/api-a/README.md) and [concept definition](../../concepts/autonomic-availability.md) specify the fixed score. Its proposed availability interpretation requires an independent demand or regulatory outcome and comparisons with simpler cardiac measures.

The paper retains inconclusive rating comparisons and the condition-dependent learned-model result. In the Auricle expansion, 18 participants were audited and 10 qualified for modeling. Held-out mean absolute error was 2.108 mmHg for fixed API-A versus 4.123 for the fixed HR + RMSSD comparator on the specified moving-reference pressure outcome. The gain was chiefly slope-related; all ten fitted signs opposed the proposed higher-availability/less-deviation direction. ECG review was AI-only, and respiration adjustment did not qualify.

[Release](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.2-20261211) · [Paper PDF](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.2-20261211/API_A_Research_Paper_v0_2.pdf) · [Publication package](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.2-20261211/API_A_v0_2_Publication_Package.zip) · [Checksums](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.2-20261211/SHA256SUMS.txt) · [Citation](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.2-20261211/CITATION.cff) · [Rights](https://github.com/hbanks87/praycg-open/releases/download/api-a-research-v0.2-20261211/RIGHTS_AND_ATTRIBUTION.txt)

The package contains the paper, editable source, dated evidence, source inventories and verification program. Run `python verify_publication.py` from its extracted directory to check shipped file/source-export identities. It does not replay every raw ECG analysis or validate the interpretation. Source recordings, large caches and the appropriate environment are separate prerequisites. Preserve dataset and upstream software notices alongside the original PRAYCG code's MIT license and the manuscript/original figures' CC BY 4.0 terms.

## Shared-reference sensitivity

A subsequent exploratory analysis kept the formula, ECG cleaning, predictor values and modeled participants unchanged while holding the pressure reference at repeat 2. The API-A mean-error advantage over HR + RMSSD fell from 48.9% on the original outcome to 1.1% on the shared-reference outcome. Predicting no change outperformed API-A on that outcome. API-A retained a modest RMSE advantage over HR + RMSSD, so the result is not a loss of improvement under every error measure.

The follow-up reuses the same ten people. Compare models within each outcome. The shared-reference comparison was developed after seeing the first result and is now included with v0.2. [Original v0.1 deposit](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.1-20261206)

## External measurement audit

The POPANE Study 1 feasibility audit retained 44 of 142 records as candidates for relative waveform analysis. None qualified for calibrated pressure inference. This audit did not score the cardiac composite or test prediction on a new dataset.

The next substantive test needs an independently defined challenge and outcome, appropriate baseline, measured respiration and reserved evaluation, without tuning the fixed formula to the result.

[Studies](../README.md) · [Reproducibility](../../reproducibility/README.md) · [Bibliography](../../bibliography/README.md)
