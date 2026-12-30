# PRAYCG

PRAYCG has two parts. The **[Workbench](workbench/README.md)** is a local Windows application for designing studies, checking signals, recording sessions and analyzing what was captured. The **[neuroscience research program](research/README.md)** asks how context, personal significance and competing tasks change the experience of a story and what lasts after it ends.

## Public Workbench 12.0.0

**[Download the Windows application and source ZIP](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.0.0/PRAYCG_Workbench_Public_Alpha_12_0_0.zip)** · [Release and checksums](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A12.0.0) · [Install or update](workbench/docs/installation.md)

[Feature list](workbench/docs/features.md) · [Study workflow](workbench/docs/workflow.md) · [Hardware support](workbench/docs/hardware-support.md) · [Optional films](examples/stimulus-masters/README.md) · [Changelog](workbench/CHANGELOG.md)

**First time here?** Extract the Windows ZIP to a new folder. With Python 3.11 and Tcl/Tk installed, open **INSTALL**, leave **Workbench** checked and choose **Install selected**. Open **START_PRAYCG** to launch it. To try the analysis without equipment, reopen **INSTALL** and choose **Create synthetic example**.

**Already have a recording?** In **Analysis Forge → [Study record](workbench/docs/study-record.md)**, select the XDF and inspect its streams, timing and saved results. To inspect a study package, open **Research Exchange → Browse PRAYCG DATA**. The catalog distinguishes synthetic examples, aggregate results and report packages.

**Try a benchmark.** Open **Choose Protocol → Neuroscience benchmarks**, select Visual P3b and click **Demo**. The [47-study library](workbench/docs/benchmarks.md) covers event-related EEG, behavioral tasks, offline decoders and posterior alpha. It runs separately from Protocol Atlas sessions.

**Review a gamma result.** Use **Analysis Forge → Analyze → Gamma Scalpel** to compare historical scoring, artifact screening and [3.2 regional assessment](workbench/docs/gamma-scalpel.md). Inspect which positions and measurements support a contrast.

**Recording with two boards?** The [off-body guide](workbench/docs/cerelog-bench.md) covers LabRecorder 1.19.0, [compact Cerelog US2 firmware](hardware/cerelog-emg-als/compact-us2/README.md) and Cyton+Daisy. Review a fresh hardware profile. [Software checks](workbench/docs/validation.md) distinguish clock agreement from recording integrity.

## Research papers and reproducibility

[LabRecorder timestamps v0.4](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4.pdf) · [Gamma Scalpel screening v2.0](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Screening_v2_0.pdf) · [Gamma Scalpel correction v0.2](https://github.com/hbanks87/praycg-open/releases/download/gamma-scalpel-studies-20261219/Gamma_Scalpel_Correction_v0_2.pdf)

[LabRecorder reproduction ZIP](https://github.com/hbanks87/praycg-open/releases/download/labrecorder-timestamps-v0.4-20261219/LabRecorder_Timestamps_v0_4_Reproducibility.zip) · [Release and checks](https://github.com/hbanks87/praycg-open/releases/tag/labrecorder-timestamps-v0.4-20261219) · [Gamma Scalpel release and verification files](https://github.com/hbanks87/praycg-open/releases/tag/gamma-scalpel-studies-20261219)

These are public research drafts. The December 19 revisions supersede the corresponding December 15 manuscripts. Earlier results reused in a revision count once.

The [December 15 manuscripts](https://github.com/hbanks87/praycg-open/releases/tag/praycg-six-studies-20261215) cover SMED, LabRecorder, burst timing, two Gamma Scalpel studies and MRED. These public drafts include failed tests and unresolved questions. The [study index](research/studies/README.md) also links CET-R, API-A, dual optical timing and action versus relationship.

| Find | Open |
| --- | --- |
| A theory, its development and current evidence | [Theory](research/theory/README.md) |
| Definitions and equations | [Concepts](research/concepts/README.md) · [Measures](research/measures/README.md) |
| Calculations, software versions and measurement limits | [Algorithms](research/algorithms/README.md) |
| Papers, results and runnable research | [Studies](research/studies/README.md) · [Reproducibility](research/reproducibility/README.md) |
| Synthetic reciprocal-loop work and human translation | [Opto-PING](research/optoping/README.md) |
| Recording, hardware and study materials | [Workbench guide](workbench/README.md) · [Hardware](hardware/README.md) · [Stimuli](examples/stimulus-masters/README.md) |
| Original document collections | [Research archive](research/archive/README.md) |
| References, licenses and project history | [Documentation](docs/README.md) · [Attribution](docs/attribution/README.md) |

Read the guides for [Gamma Scalpel screening v2.0 and correction v0.2](research/studies/gamma-scalpel/README.md), [CET-R v0.4](research/studies/cetr/README.md) and [API-A v0.3](research/studies/api-a/README.md). [December 15 papers, figure tables, code and checks](https://github.com/hbanks87/praycg-open/releases/download/praycg-five-studies-20261215/Five_Studies_Companion_20261215.zip). [Earlier aggregate tables and checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/Research_Evidence_20261215.zip) accompany the follow-up analyses.

[Film pilot summaries](research/studies/reports/README.md) explain the exploratory results, failed checks and limits of the three film comparisons. Read the [Contact anchor provenance correction](research/studies/contact-pilot/PROVENANCE_CORRECTION_2026_12_06.md) when interpreting the historical work. See [research data and privacy](PRIVACY.md) for the scope of the public material.

Hoyt Banks develops PRAYCG. Method, software and material credits are recorded in the [bibliography](research/bibliography/README.md), [master attribution](CITATIONS_AND_ATTRIBUTION.md) and [software citation](CITATION.cff).

[Research boundaries](research/ethics-and-claim-boundaries/README.md) · [License](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES/README.md) · [Contributing](CONTRIBUTING.md)
