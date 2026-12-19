# Reproducibility and replication

## Research manuscripts • 19 December 2026

[LabRecorder timestamps v0.4](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4.pdf) · [Gamma Scalpel screening v2.0](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Screening_v2_0.pdf) · [Gamma Scalpel correction v0.2](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Correction_v0_2.pdf)

[LabRecorder reproduction ZIP](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4_Reproducibility.zip) · [Release and checks](https://github.com/hbanks87/praycg-open/releases/tag/labrecorder-timestamps-v0.4-20261219) · [Gamma Scalpel release and verification files](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-studies-20261219)

These are public research drafts. The December 19 revisions supersede the corresponding December 15 manuscripts. Earlier results reused in a revision count once.

For LabRecorder, extract the ZIP and follow README.md. The offline run uses the preserved samples and original submitted clocks. It regenerates both figures and the sensitivity analysis. The [test record](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/VERIFICATION.txt) lists the checks and scope. A separate live test uses the official Windows v1.19.0 application. The original historical executables are external dependencies for fresh acquisition.

The check scripts verify hashes, aggregate calculations and figure inputs. The LabRecorder work includes an independent decode of synthetic captures. The Gamma Scalpel work includes independent signal calculations on the phantom and checks of human selection and correction results. Neither archive includes participant recordings or constitutes independent laboratory replication.

## Previous manuscripts • 15 December 2026

[Six research manuscripts](https://github.com/hbanks87/praycg-open/releases/tag/praycg-six-studies-20261215) cover SMED, LabRecorder, burst timing, two Gamma Scalpel studies and MRED. These public drafts include failed tests and unresolved questions.

[Editable manuscripts, source tables and reproducibility checks](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/Six_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/SHA256SUMS.txt)

Run check.py and check_updates.py in an extracted copy. Read REPLICATION.md for the inputs needed by each additional analysis. Several checks begin at aggregate tables or study exports. Recreating figures is distinct from independently reconstructing the underlying recordings.

The two Gamma Scalpel papers supersede the combined v1.8 draft. Screening asks which windows survive selection. Correction asks which detections survive processing of a fixed selection. The correction experiments repeatedly use eight speech recordings. The burst study and SMED timing study also share motor imagery data. Reused observations count once.

## Earlier five manuscripts • 15 December 2026

[Editable papers, figure tables, code and checks](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Five_Studies_Companion_20261215.zip) · [SHA-256 checksums](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/SHA256SUMS.txt)

Extract the named companion and run `python -B check.py` with Python 3.11 or later. The checks cover reported aggregates and selected calculations. Original recordings are held by their custodians. The XDF example checks the encoding pattern. Independent timing evidence is needed for a historical diagnosis. The comparison of peak order with covariance includes full and matched windows.

[Gamma Scalpel methods v1.8](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Gamma_Scalpel_Methods_v1_8.pdf) · [MRED v0.4](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/MRED_Relationship_Recognition_v0_4.pdf) · [SMED timing v0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/SMED_Timing_v0_1.pdf) · [LabRecorder timestamps v0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/LabRecorder_Timestamps_v0_1.pdf) · [Burst morphology v0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Burst_Morphology_v0_3.pdf)

## Earlier checks from the Workbench 11.16.0 release

[Gamma Scalpel methods v1.7](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Gamma_Scalpel_Methods_v1_7.pdf), [CET-R v0.4](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/CETR_Research_Paper_v0_4.pdf), [MRED v0.3 · When the Wrong Connection Persists Within a Session](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/MRED_Relationship_Recognition_v0_3.pdf) and the optical timing, burst morphology and film EEG papers share the [aggregate tables and checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Research_Evidence_20261215.zip). Extract the ZIP and run python check_tables.py with Python 3.10 or later. It checks the included file digests, selected reported numbers, paired simulation outcomes and film contrasts. It does not refit models or reconstruct raw recordings. [API-A v0.3](https://github.com/hbanks87/praycg-open/releases/tag/api-a-research-v0.3-20261215) carries its own evidence limits.

## Earlier methods packages

| Deposit | Inputs and first command | What the public check establishes |
| --- | --- | --- |
| [Gamma Scalpel v1.6](../studies/gamma-scalpel/README.md) | Extract the publication ZIP. Run `python verify_publication.py`, then `python manuscript_source/derive.py` in a copy. | Checks the listed files and rebuilds Table 9 and Figure 9 data. The v1.5 release retains the earlier archives. |
| [CET-R v0.3](../studies/cetr/README.md) | Extract the publication ZIP. Run `python verify_publication.py`, then `python manuscript_source/derive.py` in a copy. | Checks the listed files and rebuilds Tables 2 and 3 using the degraded-speech exports. Source recordings and fitted arrays remain separate. |
| [API-A v0.2](../studies/api-a/README.md) | Extract the publication ZIP. Run `python verify_publication.py`, then `python manuscript_source/derive.py` in a copy. | Checks the listed files and reconstructs Table 4 from held-out predictions. The POPANE checks address measurement eligibility only. |

Use each release's `SHA256SUMS.txt` before extraction and retain the verifier's output, environment and any deviations. These deposits are evidence packages, not turnkey data installers or independent replications. Later study-page summaries do not expand an older package's contents.


This hub catalogs artifact-bearing synthetic reproduction kits, the NUPI reanalysis companion and human replication plans in PRAYCG's public research tree. Other analysis definitions are indexed under [measures](../measures/README.md) and [protocols](../protocols/README.md). A runnable script, an internal replay and an independent replication establish different things. This index does not rerun the analyses or change the status of their original evidence.

[Research entrance](../README.md) · [Studies](../studies/README.md) · [Opto-PING](../optoping/README.md) · [Opto-PING research](../../docs/README.md) · [Workbench development](../../workbench/development/README.md)

## November runnable examples

- [CET-R synthetic calibration](../studies/cetr/README.md) provides a public example with expected outputs and the boundary between software checks and historical recording results.
- [Context and Persistence](../protocols/context-and-persistence/README.md) includes a synthetic analysis example and the recipe for reconstructing the stimuli from locally supplied material.

## Choose the work to reproduce

| Material | Start and run | Check against | Recorded scope and status |
| --- | --- | --- | --- |
| Opto-PING Rung 0J: locked synthetic identifiability | [Package README](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/README.md), [locked protocol](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/locked_protocol/LOCKED_PROTOCOL.md), [requirements](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/requirements.txt) and [runner](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/scripts/run_osm_opto_ping_rung0j_preregistered_lockin_v0_1.py) | [Locked specification hash](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/locked_protocol/LOCKED_SPEC_SHA256.txt) and [saved pass summary](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/tables/rung0j_pass_summary.json) | `PASS_SYNTHETIC_LOCK_IN`: parameter recovery and held-out synthetic model comparison under the frozen design. |
| Opto-PING Rung 0K: external reproduction handoff for 0J | [Start here and run instructions](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/README_RUNG0K_EXTERNAL_REPRODUCIBILITY_HANDOFF.md), [Windows launcher](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/02_REPRODUCTION_SCRIPT/RUN_EXTERNAL_REPRODUCTION_WINDOWS.bat) and [Unix launcher](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/02_REPRODUCTION_SCRIPT/RUN_EXTERNAL_REPRODUCTION_UNIX.sh) | [Metric verifier](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/07_UTILITIES/verify_external_rung0j_results.py), [reference outputs](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/03_REFERENCE_OUTPUTS/) and [reporting checklist](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/05_EXTERNAL_REPORT_TEMPLATE/EXTERNAL_REPRODUCER_CHECKLIST.md) | `HANDOFF_READY + INTERNAL_CLEANROOM_PASS`. The [saved clean-room result](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/04_CLEANROOM_REPLAY_RESULTS/CLEANROOM_REPLAY_RESULT.md) explicitly says it is not an independent external reproduction. |
| Opto-PING Rung 0O: locked null-aware reproduction | [Package README](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/README_RUNG0O.md), [requirements](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/requirements_rung0o_v0_1.txt) and [runner](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/scripts/run_rung0o_locked_reproduction_v0_1.py) | [Locked specification](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_SPEC_RUNG0O_v0_1.json), [frozen thresholds](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_RUNG0N_K_THRESHOLDS.csv) and [saved pass summary](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/tables/rung0o_pass_summary.json) | `PASS_LOCKED_NULL_AWARE_REPRODUCTION`: fresh synthetic seeds with the 0N decision rule and thresholds retained. This is a synthetic sensitivity/specificity result. |
| NUPI Arrival / Contact / Field companion | [Framework package](../archive/collections/public-docs/Framework_NUPI_Update_v0_5/README_NUPI_Framework_Update_v0_5.md) and [preserved reproduction script](../archive/collections/public-docs/Framework_NUPI_Update_v0_5/scripts/run_nupi_arrival_contact_field_reproduction.py) | [Exploratory report and limitations](../studies/reports/NUPI_ACF/report/NUPI_Arrival_Contact_Field_Report_v1_0.md) and [saved tables](../studies/reports/NUPI_ACF/tables/) | Reanalysis of historical derived inputs. The script uses original `/mnt/data/` input/output paths and requires the matching source tables and JSON files; it is not a self-contained raw-recording reproduction kit. |

The [Opto-PING index](../optoping/README.md) covers the full preserved 0J–0O sequence, including the specificity failures and repairs between these entry points. Retain unfavorable and partial results when evaluating a later pass. None of these synthetic tests establishes OSM biology, a cellular mechanism or a human EEG mechanism.

## Run and verify the external handoff

Use the full preserved `Rung0K_ExternalReproducibilityHandoff` directory. Its [start guide](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/README_RUNG0K_EXTERNAL_REPRODUCIBILITY_HANDOFF.md) specifies Python 3.10 or later and the required dependencies. From `02_REPRODUCTION_SCRIPT`, run:

```text
python -m pip install -r requirements.txt
python run_osm_opto_ping_rung0j_preregistered_lockin_v0_1.py --out-dir reproduced_outputs
python ../07_UTILITIES/verify_external_rung0j_results.py reproduced_outputs
```

Keep the locked specification, seed policy, model alternatives and pass/fail criteria unchanged. The verifier checks the declared specification hash and summary criteria; it does not require byte-identical CSV formatting. The package also retains its [file inventory](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/FILE_INDEX.csv), [checksums](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/SHA256SUMS.txt) and [saved verification output](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/04_CLEANROOM_REPLAY_RESULTS/verification_output.json).

Preserve the new output directory, verification output, Python/package versions, operating system, command and deviation notes. Complete the [external reporting template](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/05_EXTERNAL_REPORT_TEMPLATE/REPORTING_TEMPLATE.md). The [handoff report](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/06_REPORT/OSM_OptoPING_Rung0K_ExternalReproducibilit__cb5cf14b.md) defines `EXTERNAL_PASS` and `EXTERNAL_FAIL` separately from the internal replay. An independent result needs its own identified record.

For 0O, follow its own [run instructions](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/README_RUNG0O.md) and inspect its generated decision table and pass summary against the frozen 0O specification. The 0J verifier is specific to 0J; its criteria do not grade 0O.

## Human replication and proposed programs

The [master theory and protocol v1.1](../theory/originals/docs/PRAYCG_Master_Theory_and_Protocol_PUBLIC_v1_1_v095.md#28-prospective-study-roadmap) proposes four stages: software/hardware reproducibility, individual replication, small-N feasibility and a prospective group study. Its [replication gate](../theory/originals/docs/PRAYCG_Master_Theory_and_Protocol_PUBLIC_v1_1_v095.md#277-replication-gate) calls for repetition across stimuli, sessions and participants without post-hoc tuning, ideally with external operators. These are study requirements and plans, not declarations that the stages are complete.

The preserved [prospective PRAYCG3/PRAYCG4 package v0.1 specification](../protocols/originals/docs/PRAYCG_v0_93_to_v0_95_Protocols_Theory_and_Analysis_Methods.md#6-prospective-praycg3praycg4-package-v01) documents six PRAYCG3 and four PRAYCG4 fixed order variants, independent validity outcomes and frozen input identities. Its [readiness boundary](../protocols/originals/docs/PRAYCG_v0_93_to_v0_95_Protocols_Theory_and_Analysis_Methods.md#66-current-readiness-boundary) explicitly requires further stimulus, anchor, ethics/consent, apparatus, feasibility and registration work before collection. A documented design is not a completed prospective study.

The same supplement documents [CAI/SID v0.2](../protocols/originals/docs/PRAYCG_v0_93_to_v0_95_Protocols_Theory_and_Analysis_Methods.md#4-caisid-v02--controlled-access-integration-index), including its [retrospective future-slow component](../protocols/originals/docs/PRAYCG_v0_93_to_v0_95_Protocols_Theory_and_Analysis_Methods.md#44-retrospective-future-slow-value). It is an exploratory method definition to preserve when reproducing a historical analysis; it is not a new independent replication record or a validated consciousness measure.

Use the [Opto-PING index](../optoping/README.md), [protocol index](../protocols/README.md) and [research roadmap](../roadmap.md) to identify the relevant design and claim boundary. The [Contact self-run](../studies/contact-pilot/README.md) and [versioned pilot reports](../studies/reports/README.md) retain exploratory evidence and their original limitations. Replaying their analysis does not create a new participant sample or a prospective replication.

The Workbench's [development guidance](../../workbench/development/README.md) describes software checks and release evidence. Package hashes, installation checks, synthetic regression and physical timing checks each retain their stated scope; none alone demonstrates a replicated scientific effect.

## Preserve source identity and report limitations

Record the exact source version, inputs, lock/specification hashes, environment, outputs and any deviations. Keep a reproduction of the frozen method separate from a modified analysis. Report missing inputs, changed dependencies and failed criteria explicitly. The preserved requirements files do not all pin exact package versions; retain the actual environment used.

Scientific originals keep their historical paths and bytes. Use the [research archive](../archive/README.md) to resolve an old path, particularly for NUPI's source layout. Read the [public data boundary](../ethics-and-claim-boundaries/originals/public_data_boundary.md) before sharing results. The source documents and artifact-specific terms govern reuse; this hub adds navigation rather than new validation.
