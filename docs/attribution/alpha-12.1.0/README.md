# Public Workbench 12.1.0 attribution

[Release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A12.1.0) · [Citation](../../../CITATION.cff) · [Earlier credits](../alpha-12.0.0/README.md)

The offline payload includes Windows Python and thirteen wheels. See the [component inventory](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/OFFLINE_COMPONENTS.json) for the embedded libraries and notices. Online installation adds packages from upstream. Record the versions installed on the study computer.

## Citing this edition

Banks, Hoyt. (2027). *PRAYCG Workbench - Public - Alpha 12.1.0* [Computer software]. Cite the release version and the SHA-256 of the distribution used for the study.

For a study, record the software release, instrument and method versions, actual input and usable support, and the references for each completed operation. Use the generated Methods and Credits with the report. The active registry (`app/config/attribution_registry_v1.json` in the application ZIP) documents method definitions. The preserved master credit record (`app/CITATIONS_AND_ATTRIBUTION.md` in the application ZIP) gives earlier source reviews.

- Gamma artifact review cites S. D. Muthukumaraswamy (2013), “High-frequency brain activity and muscle artifacts in MEG/EEG.” [Original review](https://doi.org/10.3389/fnhum.2013.00138)
- For an executed NeuroKit2 operation, cite Makowski and colleagues (2021) and the relevant processing method. [NeuroKit2 citation guidance](https://neuropsychology.github.io/NeuroKit/cite_us.html)
- Credit the actual importer or analysis implementation. For EEGLAB use, cite Delorme and Makeig (2004). For MNE reading an EEGLAB file, record MNE and the file format. Credit optional tools and models when used. [EEGLAB references](https://eeglab.org/others/EEGLAB_References.html)
- Decoder Gate v1 and v3 have distinct instrument identities. For literary pilot v3, retain Banks’s protocol and adaptation credit, the source authors, their editions and accompanying notices. [Sources and rights](https://github.com/hbanks87/praycg-open/blob/PRAYCG_Workbench_Public_A11.16.0/research/protocols/decoder-gate-pilot/SOURCES_AND_RIGHTS.md)

[Current bibliography](https://github.com/hbanks87/praycg-open/blob/PRAYCG_Workbench_Public_A11.16.0/research/bibliography/README.md) · [11.13.0 erratum](https://github.com/hbanks87/praycg-open/blob/PRAYCG_Workbench_Public_A11.16.0/docs/attribution/README.md#11130-erratum)

## EMG Monitor 0.1.0

Cite Hoyt Banks (2026), PRAYCG EMG Monitor 0.1.0 in Public Workbench 11.16.0. Report live or replay mode, source and channel identities, available clock checks, rates, units, passband and notch choices. The overview uses the recorded extrema within display bins. The separate viewer keeps first, minimum, maximum and last samples in each dense pixel. Its timing display cannot verify physical alignment.

The [EMG-GUI project by pareeknikhil](https://github.com/pareeknikhil/emg-gui) informed the choice of simultaneous raw and filtered views and spectrograms. This release integrates the separately written PRAYCG monitor. It includes no EMG-GUI distribution or ModernGL renderer.

- [Lab Streaming Layer](https://doi.org/10.1162/IMAG.a.136) and [pylsl](https://github.com/labstreaminglayer/pylsl) supply passive inlets and clock estimates. [pyxdf](https://github.com/xdf-modules/pyxdf) reads recordings with clock synchronization enabled and timestamp smoothing disabled.
- [NumPy](https://doi.org/10.1038/s41586-020-2649-2) and [SciPy](https://doi.org/10.1038/s41592-019-0686-2) supply array operations and filtering. The viewer uses a causal Butterworth bandpass, optional notch, 100 ms trailing RMS and 200 ms spectral windows. The method notes (`app/tools/EMG_Monitor_v0_1/README.md` in the application ZIP) describe display settings and limitations.
- [Python Tkinter](https://docs.python.org/3/library/tkinter.html) and [Pillow](https://python-pillow.github.io/) supply the user interface and image rendering. These dependencies are obtained separately during installation. See upstream notices (`app/THIRD_PARTY_NOTICES/README.md` in the application ZIP) and project terms (`LICENSE.md` in the application ZIP).

## Paired screen audit

Banks, H. (2026). Gamma Scalpel disagreement analysis, 20 December frozen research implementation. See praycg_protected_score.py and the pinned DUAL_FIT.json and FROZEN_RULE.json parameter records under app/control_center/scripts/screen_parameters. The Workbench applies the score to eligible 200 Hz recordings and uses its own paired retention and injection audit. NumPy supplies array operations, pandas supplies table operations and SciPy supplies filtering and numerical functions. The audit is an experimental sensitivity check. Cite the original data sources separately for any data you analyze.

## Study tools and method boundaries

- Banks, Hoyt. PRAYCG DATA 001 Contact 1.0.0, local publication candidate. For study-specific references use the citation and methods in the selected package. The built-in synthetic processing uses the PRAYCG Contact reproduction pipeline. Its code notice accompanies it under control_center/scripts/praycg_lab/contact_LICENSE-CODE.txt inside app.
- Banks, Hoyt. PRAYCG Gamma Scalpel standalone 2.5.0 and NUPI rest comparison, December 2026. Preserve the audit manifest, method versions, settings and the individual upstream method references for any run. The Workbench reads the standalone Gamma Scalpel results. NUPI includes the PRAYCG table readers. Neither provides independent validation.
- Banks, Hoyt. Identical Ending pilot and Correct and Competing Relationship Recognition 1.0. Cite the specific freeze, stimulus edition and study stage. Researcher materials are controlled separately.
- The preview uses pyxdf for XDF timing views, NumPy for array operations, a Hann-windowed spectrum and least-squares sinusoid removal, and optional OpenCV for local frames. These are display operations. Report exact versions actually used. See [pyxdf](https://github.com/xdf-modules/pyxdf), [NumPy](https://doi.org/10.1038/s41586-020-2649-2) and [OpenCV](https://opencv.org/). Use each dependency's own terms and retained notices.

## Recording software

For sessions made with the managed recorder, cite [LabRecorder 1.19.0, Lab Streaming Layer](https://github.com/labstreaminglayer/App-LabRecorder/releases/tag/v1.19.0), [source revision](https://github.com/labstreaminglayer/App-LabRecorder/tree/34f8ae643034ac276102b72857616d992ee5b5a4). Record the executable actually used and the native library identity. The original MIT license (`app/deployment/recorder_119/LICENSE` in the application ZIP) and the component and trial record (`app/deployment/recorder_119/praycg_labrecorder_119_receipt.json` in the application ZIP) accompany the setup configuration. The Windows 1.19.0 binaries come from the upstream release during setup or from that same archive supplied locally. Its SHA-256 is `1c5b74f34fdb97cb63a25295fc733b1a10914b76d8aa1d7d33ef351f07bb2648`. The Workbench supplies a local recording configuration and leaves upstream binaries unchanged. Earlier bundled tools retain their own notices and scope.

The API chooser includes [Astra 6.3](https://developers.openai.com/api/docs/models/gpt-6.3-astra). A menu entry cannot establish use of an AI service. Report the actual provider, model and role only for a study that used them.


## Gamma Scalpel comparison

Cite the Workbench edition, Gamma Scalpel method version, measurement definition, actual input data and the saved software records for the run. The source versions (`app/tools/Gamma_Scalpel_v2_0/source_versions.json` in the application ZIP) record the identities of the historical PRAYCG 1.0 calculation, original 2.0 screen and standalone Gamma Scalpel 3.1 numerical sources. The new adapter supplies a governed reading of the XDF, reference checks and input and output records. The 2.1 calculation retains its existing identity.

The regional score, reference screening, calibration-only adjustment and simulated preservation challenges are PRAYCG operational definitions. The artifact literature supplies background. It does not establish these measures as indicators of personal meaning. The implementation uses pyxdf for recording input, NumPy and SciPy for numerical work, pandas for tables, Matplotlib for plots and MNE in the optional benchmark path. Preserve the upstream credits and licenses already included in this edition.

## Gamma Scalpel 3.2.0

The same-position comparison, support accounting, local sensitivity analyses, counterfactual tests and decision prompts are PRAYCG research methods developed by Hoyt Banks with AI assistance. The retained 3.1 calibration is evaluated on new matched supports. The added tests use NumPy, SciPy periodograms and Spearman correlation. XDF timing inspection uses pyxdf. Existing screening software and notices retain their original attribution and terms. The study register contains prior work where supplied. This release adds no third-party dataset or new dependency. See GAMMA_SCALPEL_3_2.md for the precise definitions and validation limits.

## Compact acquisition

Cite the exact Workbench version, PRAYCG Cerelog V1 US2 protocol, recording configuration, LabRecorder and pyxdf versions, original board and modification details when applicable. The US2 reader in compact_backend/us2.py matches the standalone PRAYCG release. The original upstream hardware project is [Cerelog ESP-EEG](https://github.com/Cerelog-ESP-EEG/ESP-EEG). The installed Workbench does not include a board firmware installer. The release preserves existing upstream notices. See compact_backend/PORT_PROVENANCE.json for file identities.

## Experimental adaptations

Method sources, task scope and implementation differences are listed in [Benchmarks](../../../workbench/docs/benchmarks.md). No third-party stimulus sets are included.

## Protocol Atlas implementation and design context

The pilot definitions, scoring and interface in this update are PRAYCG implementations. The [EEG Studio research preview](https://github.com/nagornyydmytro/eeg-studio/tree/c31dc39ea660e9084b3ef68af9bba0349863b092) informed consideration of onboarding, control conditions, comparison of estimator choices and replay feedback. This update imports no source, stimuli or graphics from that project.

Stroop (1935), [Studies of interference in serial verbal reactions](https://doi.org/10.1037/h0054651). Kirchner (1958), [Age differences in short-term retention of rapidly changing information](https://doi.org/10.1037/h0043688). Sternberg (1966), [High-speed scanning in human memory](https://doi.org/10.1126/science.153.3736.652). The local EEG windows, prompts, thresholds and statistical summaries are pilot choices. The referenced studies do not validate these local adaptations.

## Offline distribution

The Python runtime is the unmodified Astral python-build-standalone Windows x64 CPython 3.11.18 distribution. The thirteen packaged wheels are upstream distributions. Their terms, notices and any separate terms on numerical libraries remain in force. The local installer verifies these offline payloads. The file app/deployment/offline/packages.json records source URLs, SHA-256 and notice locations. The [native library and notice inventory](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/OFFLINE_COMPONENTS.json) also covers the runtime and embedded ensurepip wheels. See python/LICENSE.txt after extraction. Setup may separately install third-party packages for the requested components. This inventory describes the offline payload. It does not certify licensing for every optional environment.
