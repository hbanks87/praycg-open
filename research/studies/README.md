# Studies and reproducibility

## Research manuscripts • 19 December 2026

| Current draft | Finding and limit |
| --- | --- |
| [SMED timing v0.2](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/SMED_Timing_v0_2.pdf) | The public-file rerun reproduced seven tables. A publisher check flagged 4,395 of 4,400 task sample indices. Matching by onset time recovered every visual prediction on the fitted clock. |
| [LabRecorder timestamps v0.4](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4.pdf) | The strict timing rule recovered 940 of 1,173 errors. Two pairs with identical timestamp fields explain the 233 misses. No archive correction was justified. |
| [Burst morphology v0.4](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/Burst_Morphology_v0_4.pdf) | Opposite pulse skews can reverse the lag score at fixed peak times. Overlapping injections on measured EEG exposed additional timing errors. |
| [Gamma Scalpel screening v2.0](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Screening_v2_0.pdf) | The protected screen met both held-out criteria. Peak-to-peak screening had lower amplitude error and muscle leakage on a conductive phantom. |
| [Gamma Scalpel correction v0.2](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Correction_v0_2.pdf) | Shared timing helped under a common delay but failed to track the jaw with opposing offsets. No estimated correction met every sham criterion. |
| [MRED v0.5](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/MRED_Relationship_Recognition_v0_5.pdf) | A simple preference rule outperformed the larger model retrospectively. An external test predicted 19 of 26 eligible errors, but its held-out advantage over response habits remained uncertain. |

[LabRecorder reproduction ZIP](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4_Reproducibility.zip) · [Release and checks](https://github.com/hbanks87/praycg-open/releases/tag/labrecorder-timestamps-v0.4-20261219) · [Gamma Scalpel release and verification files](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-studies-20261219)

[December 15 archive, including the other three papers and historical versions](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/Six_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/SHA256SUMS.txt)

The two Gamma Scalpel papers supersede the combined v1.8 draft. Screening asks which windows survive selection. Correction asks which detections survive processing of a fixed selection. The correction experiments repeatedly use eight speech recordings. The burst study and SMED timing study also share motor imagery data. Reused observations count once.

## Earlier combined release • 15 December 2026

Two new timing studies and three revised methods papers. All five are research drafts awaiting independent review. The SMED sample-index discrepancy and LabRecorder issue 149 have different causes.

| Paper | What the evidence supports |
| --- | --- |
| [SMED timing v0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/SMED_Timing_v0_1.pdf) | The median last-trial discrepancy was 2.017 seconds on the fitted EEG clock. Matching the published onset times restored all visual class predictions. The imagery result did not reproduce. |
| [LabRecorder timestamps v0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/LabRecorder_Timestamps_v0_1.pdf) | The historical timestamp error reproduced. No candidate coincided with a tested trigger or light rise. Seventeen exploratory lookups moved one row before smoothing and none after. |
| [Burst morphology v0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Burst_Morphology_v0_3.pdf) | Changing burst shape reversed the ideal lag score at fixed peak times. Direct peak picking also failed on noisy, simultaneous peaks. |
| [Gamma Scalpel methods v1.8](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Gamma_Scalpel_Methods_v1_8.pdf) | At equal retained time, an in-band screen discarded some assigned bursts. Bounded waveform correction improved recovery in aligned simulations but failed the false-alarm criterion. |
| [MRED v0.4](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/MRED_Relationship_Recognition_v0_4.pdf) | Eight rival preferences accounted for 99.3% of the net prediction gain. The crossed uncertainty interval included zero. The observations were within one session. |

[Five research manuscripts](https://github.com/hbanks87/praycg-open/releases/tag/praycg-five-studies-20261215) · [Editable papers, figure tables, code and checks](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Five_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/SHA256SUMS.txt)

CET-R, API-A, dual optical timing and the action-versus-relationship study remain at the editions linked below. Use the table above for the revised Gamma Scalpel, MRED and burst morphology manuscripts.

## Earlier collection accompanying Public Workbench 11.16.0

Six revised papers open with a two-page update dated 15 December. Cite update pages separately from the earlier manuscript that follows. Its original page numbers, figures, negative tests and appendices are intact. API-A v0.3 is unchanged from its [own deposit](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.3-20261215). All seven are research drafts awaiting peer review.

| Paper and edition | What the update tests |
| --- | --- |
| [Gamma Scalpel methods v1.7](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Gamma_Scalpel_Methods_v1_7.pdf) | A detector can preserve a signal during screening and still miss it in the retained data. In speech EEG, weak simulated bursts were barely distinguishable from background even after pooling 16 repetitions. |
| [CET-R v0.4](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/CETR_Research_Paper_v0_4.pdf) | Viewers who correctly anticipated the original action more often remembered a changed ending one week later. Adding neural measurements produced small, uncertain gains across separate studies. |
| [MRED v0.3 · When the Wrong Connection Persists Within a Session](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/MRED_Relationship_Recognition_v0_3.pdf) | Misleading feedback shifted first choices on new pairs. The most informative test of a remembered relationship, where neither choice appeared in the misleading comparison, remained inconclusive. |
| [Low-Cost Optical Synchronization of Independent EEG and EMG Acquisition Systems v0.2](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/02_Dual_Optical_Timing_v0_2.pdf) | Turning the laptop screen from 20% to 80% raised the median white reading nearly sixfold. The contrast-to-noise ratio barely moved. The source of the variation remains unresolved. |
| [How Burst Morphology Can Reverse Apparent Gamma–Theta Temporal Order v0.2](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/03_Burst_Morphology_v0_2.pdf) | At 125 and 250 Hz the directional test passed 45 of 98 simulated conditions. Comparing the same conditions by name shows that only 44 passed at both rates. |
| [Does Neural Activity Follow an Action or Its Narrative Relationship? v0.2](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/04_Action_or_Relationship_v0_2.pdf) | Counting each viewer equally left the two films pointing in opposite directions. In the primary film, the original and reordered edits still disagreed about whether the second shot produced the larger response. |
| [API-A v0.3](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/API_A_Research_Paper_v0_3.pdf) | The fixed cardiac score showed a repeatable pattern during development. General predictive advantage and an interpretation as autonomic availability remain unestablished. |

Download the [aggregate tables and checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Research_Evidence_20261215.zip) and the [original Gamma Scalpel screening supplement v1.6](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Gamma_Scalpel_Supplementary_Information_v1_6.pdf). The supplement covers the earlier benchmark. The new companion checks selected aggregate results. It cannot reproduce the entire analysis from raw observations. See the [source studies and credits](https://github.com/hbanks87/praycg-open/blob/main/research/bibliography/README.md).

## Earlier deposits and supporting material

[Aggregate tables and numerical checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/Four_Studies_Public_Companion_20261212.zip) · [Gamma Scalpel supplement](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/Gamma_Scalpel_Supplementary_Information_v1_6.pdf) · [Original release checksums](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/SHA256SUMS.txt)

**MRED version history.** [Draft 0.2](https://github.com/hbanks87/praycg-open/releases/tag/mred-research-v0.2-20261212) retains both appendix tables and shows all eight predictions. The [earlier draft with appendix](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/01_MRED_Relationship_Recognition_v0_1_With_Appendix.pdf) remains available. The title of the original draft was *When the Wrong Connection Lasts*. Source data come from [Grob et al. (2023)](https://doi.org/10.25592/uhhfdm.12928) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The four-study companion starts with derived tables. It omits individual response files and raw recordings. See each paper for its sources and analysis limits.

## Earlier methods packages

[Gamma Scalpel methods v1.6](gamma-scalpel/README.md), [CET-R v0.3](cetr/README.md) and [API-A v0.2](api-a/README.md) provide their papers, evidence packages, citation records and reproduction limits. Dated follow-ups on the study pages are distinguished from the published editions.


Use this page to distinguish human pilot observations, synthetic tests and programs you can rerun. Each report keeps its own inputs, method version, results and limitations.

**Maintained evidence catalog — updated 9 December 2026.** Original reports retain their dates and versions. Read the [Contact anchor and scene-comparison correction](contact-pilot/PROVENANCE_CORRECTION_2026_12_06.md) alongside the unchanged pilot records.

## November research and pilot updates

- [CET-R methods and calibration](cetr/README.md) includes historical timing and EEG findings and a runnable synthetic example.
- [Decoder Gate v3](../protocols/decoder-gate-pilot/README.md) and [Context and Persistence](../protocols/context-and-persistence/README.md) describe study designs and software qualification.

## Human pilot reports and exploratory reanalysis

| Material | Read or inspect | What is available |
| --- | --- | --- |
| Contact public self-run | [Original package README](contact-pilot/README.md) · [pilot interpretation](../ethics-and-claim-boundaries/originals/contact_gold_plated_not_gold_record.md) | Derived outputs for inspecting tables, visualizations and methods. Raw XDF and the copyrighted stimulus video are excluded. |
| Arrival analysis | [Report v1.0](reports/Arrival_LatestMods/report/Arrival_Run1_LatestModules_Rerun_Report_v1_0.md) · [report v1.1 PDF](reports/Arrival_LatestMods/report/Arrival_Run1_LatestModules_Rerun_Report_v1_1.pdf) | Analyses of an existing recording; “LatestMods” is a historical folder label. |
| Contact method-specific reruns | [CET-R](reports/Contact_CETR_v1_0/report/Contact_Run1_QC18_CETR_FullRerun_Report_v1_0.md) · [MRED/ITP v1.1](reports/Contact_MRED_ITP/report/Contact_Run1_MRED_ITP_Report_v1_1.md) · [NIP/CET/EET](reports/Contact_NIP_CET_EET/report/Contact_Run1_NIP_CET_EET_Report_v1_0.md) | Separate derived analyses with their own method and input identities. |
| Field of Dreams full suite | [Report v1.1](reports/Field_FULL_v1_1/report/FieldOfDreams_Run1_FULL_MasterComp_Report_v1_1.md) | The retained full-suite report and supporting bundle. |
| Cross-run NUPI companion | [Report](reports/NUPI_ACF/report/NUPI_Arrival_Contact_Field_Report_v1_0.md) · [reproduction script](../archive/collections/public-docs/Framework_NUPI_Update_v0_5/scripts/run_nupi_arrival_contact_field_reproduction.py) | Reanalysis of historical derived inputs. Original input paths require the matching tables/JSON and explicit local setup; this is not a self-contained raw-recording kit. |

The [complete report catalog](reports/README.md) includes other versions, peak/resolution comparisons, tables, figures and packaged archives. Reanalyzing these exploratory records does not create a new participant sample or confirmatory replication.

## Opto-PING: model, rungs and runnable programs

Start with the [Opto-PING research account](../optoping/README.md) for the model and full preserved 0J–0O sequence. It retains the unsuccessful specificity results as well as the later repairs. The [Opto-PING account](../optoping/README.md) places that sequence beside earlier documented and prospective work.

| Purpose | Open the package | Check the result against |
| --- | --- | --- |
| Inspect the locked synthetic identifiability test, 0J | [README and run context](optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/README.md) · [runner](optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/scripts/run_osm_opto_ping_rung0j_preregistered_lockin_v0_1.py) | [Locked protocol](optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/locked_protocol/LOCKED_PROTOCOL.md) and [saved summary](optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/tables/rung0j_pass_summary.json). |
| Perform the external reproduction handoff, 0K | [Setup and run instructions](optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/README_RUNG0K_EXTERNAL_REPRODUCIBILITY_HANDOFF.md) | [Verifier](optoping-rung0/Rung0K_ExternalReproducibilityHandoff/07_UTILITIES/verify_external_rung0j_results.py) and [external reporting checklist](optoping-rung0/Rung0K_ExternalReproducibilityHandoff/05_EXTERNAL_REPORT_TEMPLATE/EXTERNAL_REPRODUCER_CHECKLIST.md). The retained clean-room pass is internal. |
| Reproduce the locked null-aware test, **0O** | [README and run instructions](optoping-rung0/Rung0O_LockedNullAwareReproduction/README_RUNG0O.md) · [requirements](optoping-rung0/Rung0O_LockedNullAwareReproduction/requirements_rung0o_v0_1.txt) · [runner](optoping-rung0/Rung0O_LockedNullAwareReproduction/scripts/run_rung0o_locked_reproduction_v0_1.py) | [Locked 0O specification](optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_SPEC_RUNG0O_v0_1.json), [frozen thresholds](optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_RUNG0N_K_THRESHOLDS.csv) and [saved summary](optoping-rung0/Rung0O_LockedNullAwareReproduction/tables/rung0o_pass_summary.json). |

The [reproduction guide](../reproducibility/README.md) explains environment records, verification and how to report deviations. Use each rung's own criteria: the 0J verifier does not grade 0O. Synthetic sensitivity and specificity apply to the declared generators and settings; they do not establish a human EEG or cellular mechanism. A supplied external handoff is not itself an independent replication report.

## Plans and source preservation

The [research roadmap](../roadmap.md) and [protocol specifications](../protocols/README.md) describe prospective human work. Keep those plans separate from completed reports.

All study packages, scripts and reference outputs remain at their existing paths. The [original Opto-PING collection README](optoping-rung0/README.md), [NUPI framework package](../archive/collections/public-docs/Framework_NUPI_Update_v0_5/README_NUPI_Framework_Update_v0_5.md) and [research archive](../archive/README.md) preserve the wider source trail. Review the [public data boundary](../ethics-and-claim-boundaries/originals/public_data_boundary.md) before sharing new outputs.

[Research home](../README.md) · [Methods catalog](../methods.md) · [Sources and history](../../docs/README.md)
