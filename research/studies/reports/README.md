# Film pilot methods and evidence limits

Earlier pilots informed the choice of quality checks, timing controls and comparison conditions. A reanalysis of one recording cannot supply another independent participant.

| Pilot work | What the original checks taught us |
| --- | --- |
| [Arrival](Arrival_LatestMods/README.md) | A favorable composite can coexist with failed event tests. The absent second baseline limits interpretation of recovery. |
| [Contact](../contact-pilot/README.md) | A rule requiring Target cannot establish a Target advantage. Later event selection is separate from the [original blinded anchors](../contact-pilot/PROVENANCE_CORRECTION_2026_12_06.md). |
| [Field of Dreams](Field_FULL_v1_1/README.md) | Event decisions depended on the time origin. The later unmatched scene comparison cannot establish or refute the proposed response. |
| Her | A selected local fluctuation did not establish a general condition advantage. |
| Cross-film comparisons | Scores share features and support. Baseline availability, task and timing differ between recordings. |

## Inspect the historical calculations

- [MRED and ITP](Contact_MRED_ITP/scripts/run_contact_mred_itp_analysis_v1_0.py)
- [NIP, CET and EET functions](Contact_NIP_CET_EET/scripts/praycg_nip_cet_eet_modules_v1_5_1.py) and [application](Contact_NIP_CET_EET/scripts/run_contact_specific_nip_cet_eet_analysis_v1_0.py)
- [Field analysis](Field_FULL_v1_1/scripts/run_field_full_suite_v1_1.py)
- [Historical NUPI calculation](NUPI_ACF/scripts/run_nupi_arrival_contact_field_reproduction.py)

These scripts are historical source for inspection. Some input names are placeholders. They require restricted inputs and use fixed paths. Some replace their output directories. Review them in isolation before adapting any code. The historical NUPI inputs also use different counting units, so cross-film comparisons need a common denominator.

This edition withholds the recording-specific packages, plots, per-window measurements, event and rating tables, source copies and analysis reports. The [reproduction guide](../../reproducibility/README.md) lists the separate synthetic tests.
