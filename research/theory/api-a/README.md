# Autonomic availability and API-A

The forecast missed the planned 5% improvement. [API-A · 24 December study](../../publications/README.md#api-a)

API-A combines baseline-referenced heart rate, RMSSD, SDNN and the magnitude of heart-rate slope. Its proposed interpretation is regulated autonomic availability, tested against an independently specified demand or regulatory outcome.

The fixed score is −0.35 z(ΔHR) + 0.35 z(ΔRMSSD) + 0.15 z(ΔSDNN) − 0.15 z(Δ|HR slope|). The reference, window and cleaner belong to the definition.

In 14 personal sessions, the primary full-block score ranked Target above Control in 14/14 and above Override in 13/14. HR and HR+RMSSD matched those counts. API-A and HR+RMSSD each identified 26/42 logged conditions in the held-out-film comparison. These repeated within-person observations motivate testing the composite's added information against simpler cardiac measures.

The [v0.2 paper](../../studies/api-a/README.md) includes the shared-reference sensitivity and pressure-prediction results. The original Auricle advantage over HR + RMSSD was chiefly slope-related and had the opposite fitted direction to the proposed availability interpretation. Holding the pressure reference fixed reduced the mean-error advantage from 48.9% to 1.1%; predicting no change performed better on that secondary outcome. This limits the original result's scope without generally falsifying the construct.

The next challenge test needs an independent outcome, eligible physiological support, measured respiration and reserved evaluation. The fixed formula is unchanged. The POPANE Study 1 feasibility audit retained 44 of 142 records as candidates for relative waveform analysis. None qualified for calibrated pressure inference. This audit did not score the cardiac composite or test prediction on a new dataset.

## Review documents

These are the dated source reviews and specifications behind the account above. Report-local paths identify the original research workspace. Reproduction requires the named source data, code and environment described in each report. The public program and publication links below identify the available replay packages.

- [API_A_STATUS_20261114.txt](API_A_STATUS_20261114.txt)

## Definitions, research and reproduction

- [Cardiac and update concepts](../../concepts/autonomic-availability.md)
- [Formula report](../../archive/collections/public-docs/Formula_Module_Report_v1_0/PRAYCG_Formula_Module_Report_v1_0.md)
- [Versioned implementation inspection](../../algorithms/public-alpha-11-2-1.md)

Updated 11 December 2026. [Current paper and research package](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.2-20261211).

[All theory topics](../README.md) · [Algorithms](../../algorithms/README.md)
