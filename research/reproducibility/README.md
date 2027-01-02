# Reproducing a result

Choose a [paper and edition](../publications/README.md) first. A GitHub tag can contain many projects. The two automatic source archives represent the repository at that tag. To repeat a particular result, use the files named below.

## What you can run

- **Timestamp recovery.** [Supplement S1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/S1_Recovery_limits_ed1.pdf) extends the [v0.4 replay kit](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4_Reproducibility.zip). Run `python research/reproducibility/check_examples.py` with Python 3.11 for the integer counterexample, the 12-row ambiguity counts and three-chunk observation checks. The script also checks a worked SMED-style index example and the NUPI overlap arithmetic.
- **Timing and clocks.** The [timing guide](timing.md) separates the software writer, analysis smoothing, sample index and physical light sensor. The smoothing supplement proposes a new two-board experiment.
- **Screening and correction.** The [December 19 companion](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-studies-20261219) covers screening 2.0 and correction 0.2. For the new movement and two-clock results, follow the scope of the respective 2.1 and 0.3 papers.
- **Earlier studies.** The [December 15 collection](https://github.com/hbanks87/praycg-open/releases/tag/praycg-six-studies-20261215) covers its six named editions. Check the version before comparing to newer results. SMED and the burst study share motor imagery recordings. The correction comparisons reuse speech recordings.
- **Behavioral and physiology papers.** The December 24 deposits present aggregate results. For a fresh analysis, obtain the named sources from their providers and preserve participant and stimulus grouping. The [source bibliography](../bibliography/README.md) gives the earlier method references.

## Current materials by paper

The links open the [2 January reading edition](https://github.com/hbanks87/praycg-open/releases/tag/praycg-research-edition-v1.0.0-20270102). Study versions identify the underlying analysis. For the original wording and file hashes, see the original deposits listed in the [catalog](../publications/CATALOG.json).

| Draft | Public coverage |
| --- | --- |
| [LabRecorder timestamps 0.5](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_recovery_v0_5_ed1.pdf) | S1 and integer example. The v0.4 replay archive covers earlier work. |
| [Timestamp smoothing 0.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Timestamp_smoothing_v0_1_ed1.pdf) | Proposed bench protocol 1.0. Its new checks use simulations. |
| [SMED timing 0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/SMED_Timing_v0_3_ed1.pdf) | Event indexing guide and an illustrative example. Earlier tables belong to the December 15 companion. |
| [Dual optical timing 0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Dual_Optical_v0_3_ed1.pdf) | Relative timing table and separate marker-to-light protocol. |
| [Burst morphology 0.5](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Burst_Morphology_v0_5_ed1.pdf) | Counterexample in the paper. The December 15 companion covers an earlier edition. |
| [Gamma Scalpel screening 2.1](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Gamma_Scalpel_Screening_v2_1_ed1.pdf) | The December 19 companion covers v2.0. |
| [Gamma Scalpel correction 0.3](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/Gamma_Correction_v0_3_ed1.pdf) | The December 19 companion covers v0.2. |
| [MRED 0.6](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/MRED_v0_6_ed1.pdf) | Aggregate results and pilot design. Use the original data provider for reanalysis. |
| [NUPI 24 Dec 2026](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/NUPI_Window_Stability_20261224_ed1.pdf) | Four external datasets. Aggregate overlap example in the timing guide. |
| [CET-R 0.5](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/CET_R_v0_5_ed1.pdf) | Separate synthetic calibration example linked from the study guide. |
| [API-A 0.4](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/API_A_v0_4_ed1.pdf) | Aggregate estimates with matched comparators. |
| [Action or relationship 0.2](https://github.com/hbanks87/praycg-open/releases/download/praycg-research-edition-v1.0.0-20270102/04_Action_or_Relationship_v0_2_ed1.pdf) | Original paper and update pages in the 11.16.0 deposit. |

### Historical companions

The [four-study archive](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.15.0/Four_Studies_Public_Companion_20261212.zip) and [December 15 collection](https://github.com/hbanks87/praycg-open/releases/download/praycg-six-studies-20261215/Six_Studies_Companion_20261215.zip) document earlier analyses. The [Gamma Scalpel v1.6 supplement](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-methods-v1.6-20261211/Gamma_Scalpel_Supplementary_Information_v1_6.pdf) predates the separate screening and correction papers. Check the [changes to earlier supplements](../../PRIVACY.md) before using a saved download.

## November runnable examples

- [CET-R synthetic calibration](../studies/cetr/README.md) provides a public example with expected outputs and the boundary between software checks and historical recording results.
- [Context and Persistence](../protocols/context-and-persistence/README.md) includes a synthetic analysis example and the recipe for reconstructing the stimuli from locally supplied material.

## Choose the work to reproduce

| Material | Start and run | Check against | Recorded scope and status |
| --- | --- | --- | --- |
| Opto-PING Rung 0J: locked synthetic identifiability | [Package README](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/README.md), [locked protocol](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/locked_protocol/LOCKED_PROTOCOL.md), [requirements](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/requirements.txt) and [runner](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/scripts/run_osm_opto_ping_rung0j_preregistered_lockin_v0_1.py) | [Locked specification hash](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/locked_protocol/LOCKED_SPEC_SHA256.txt) and [saved pass summary](../studies/optoping-rung0/Rung0J_PreregisteredSyntheticLockIn/tables/rung0j_pass_summary.json) | `PASS_SYNTHETIC_LOCK_IN`: parameter recovery and held-out synthetic model comparison under the frozen design. |
| Opto-PING Rung 0K: external reproduction handoff for 0J | [Start here and run instructions](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/00_README_START_HERE/README_RUNG0K_EXTERNAL_REPRODUCIBILITY_HANDOFF.md), [Windows launcher](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/02_REPRODUCTION_SCRIPT/RUN_EXTERNAL_REPRODUCTION_WINDOWS.bat) and [Unix launcher](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/02_REPRODUCTION_SCRIPT/RUN_EXTERNAL_REPRODUCTION_UNIX.sh) | [Metric verifier](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/07_UTILITIES/verify_external_rung0j_results.py), [reference outputs](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/03_REFERENCE_OUTPUTS/) and [reporting checklist](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/05_EXTERNAL_REPORT_TEMPLATE/EXTERNAL_REPRODUCER_CHECKLIST.md) | `HANDOFF_READY + INTERNAL_CLEANROOM_PASS`. The [saved clean-room result](../studies/optoping-rung0/Rung0K_ExternalReproducibilityHandoff/04_CLEANROOM_REPLAY_RESULTS/CLEANROOM_REPLAY_RESULT.md) explicitly says it is not an independent external reproduction. |
| Opto-PING Rung 0O: locked null-aware reproduction | [Package README](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/README_RUNG0O.md), [requirements](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/requirements_rung0o_v0_1.txt) and [runner](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/scripts/run_rung0o_locked_reproduction_v0_1.py) | [Locked specification](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_SPEC_RUNG0O_v0_1.json), [frozen thresholds](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/locked_protocol/LOCKED_RUNG0N_K_THRESHOLDS.csv) and [saved pass summary](../studies/optoping-rung0/Rung0O_LockedNullAwareReproduction/tables/rung0o_pass_summary.json) | `PASS_LOCKED_NULL_AWARE_REPRODUCTION`: fresh synthetic seeds with the 0N decision rule and thresholds retained. This is a synthetic sensitivity/specificity result. |
| NUPI cross-film comparison | [Definitions and historical code](../archive/collections/public-docs/Framework_NUPI_Update_v0_5/README_NUPI_Framework_Update_v0_5.md) | [Interpretation limits](../studies/reports/README.md) | The historical script requires private inputs. Its counting units need harmonization before cross-film inference. |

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

Use the [Opto-PING index](../optoping/README.md), [protocol index](../protocols/README.md) and [research roadmap](../roadmap.md) to identify the design and claim boundary. The [Contact methods record](../studies/contact-pilot/README.md) and [film pilot index](../studies/reports/README.md) describe limitations. Reanalyzing one recording cannot create an independent replication.

The Workbench's [development guidance](../../workbench/development/README.md) describes software checks and release evidence. Package hashes, installation checks, synthetic regression and physical timing checks each retain their stated scope; none alone demonstrates a replicated scientific effect.

## Preserve source identity and report limitations

Record the exact source version, inputs, lock/specification hashes, environment, outputs and any deviations. Keep a reproduction of the frozen method separate from a modified analysis. Report missing inputs, changed dependencies and failed criteria explicitly. The preserved requirements files do not all pin exact package versions; retain the actual environment used.

Scientific originals keep their historical paths and bytes. Use the [research archive](../archive/README.md) to resolve an old path, particularly for NUPI's source layout. Read the [public data boundary](../ethics-and-claim-boundaries/originals/public_data_boundary.md) before sharing results. The source documents and artifact-specific terms govern reuse; this hub adds navigation rather than new validation.
