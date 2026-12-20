# Public Workbench 11.17.0 attribution

Banks, Hoyt (2026). *PRAYCG Workbench, Public edition*, Alpha 11.17.0. [Software release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.17.0), 20 December 2026. [Machine-readable citation](../../../CITATION.cff).

## What to cite for a study

Report the Workbench version, actual analysis workers and method settings, source dataset, acquisition software, device configuration and observed package versions. Keep the recording identifier and study selection in the local record. Credit original datasets, stimulus creators and the methods actually used. A planned or skipped module supplies no measurement.

| Operation | Attribution and scope |
| --- | --- |
| Study record | PRAYCG file comparison, receipt review and mapping of saved fields. Credit the original worker that calculated each estimate. |
| EMG Monitor and optical review | The [11.16.0 viewer credits](../alpha-11.16.0/README.md) continue to apply. This release adds simultaneous review of two distinct optical sources. Report the device clocks, recording software, XDF reader and clock corrections separately. |
| Gamma screen audit | PRAYCG’s [screening study](../../../research/studies/gamma-scalpel/README.md) motivates a diagnostic with a known added signal. The implementation in `app/control_center/scripts/praycg_protected_probe.py` compares retained windows on native 200 Hz data. Report the dose, channels, support and selection rule. This test does not establish neural origin or repeat the published dataset analyses. |
| Study and visit checks | PRAYCG review of investigator-supplied materials, response order, shared observations and comparison records. Cite the actual instrument, schedule, scoring definition and analysis version used. |

## Distribution and notices

The release retains the preceding third-party notices and attribution registry. The main 11.17.0 requirements file changes the version comment only from 11.16.0. An installed environment may still resolve different versions. Preserve `app/THIRD_PARTY_NOTICES`, embedded notices and applicable upstream licenses with redistributed components. Check the [master attribution record](../../../CITATIONS_AND_ATTRIBUTION.md), [project license](../../../LICENSE.md) and [stimulus catalog](../../../examples/stimulus-masters/README.md) for scope and separate terms. This comparison covers the packaged records and does not establish complete historical source provenance.

[Feature list](../../../workbench/docs/features.md) · [Build checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/BUILD_REPORT.md) · [Release history](../../release-history/README.md)
