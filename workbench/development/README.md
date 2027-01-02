# Workbench development

> This page records an earlier Workbench edition. [Current software and guides](https://github.com/hbanks87/signalbarn) · [Upgrade instructions](https://github.com/hbanks87/signalbarn/blob/v13.0.0/docs/UPGRADE.md)

Download the application ZIP and its checksum from the [archived public Workbench release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A12.1.0). Verify the archive, then make a separate development copy. The release's build report identifies its tested scope.

Extract the complete package into a new local development folder. Its `app/` directory contains the Control Center, tools, configuration, documentation and deployment resources. Keep the public launchers beside that directory, and follow the [installation guide](../docs/installation.md). Use `INSTALL.bat` for setup and `START_PRAYCG.bat` for launch. Core, Live Monitor and Hardware Connectors use separate release-local environments; optional Zuna is installed separately.

## Publish stimulus companions

Attach the seven-film and original Lantern ZIPs with their two manifests and two checksums to every public Workbench release. Verify all six asset names, byte counts and SHA-256 values against the 11.2.2 source release. [Public stimulus release procedure](../../docs/release-history/stimulus-companions.md)

## Preserve the starting point

Record the ZIP's filename and SHA-256 before development. Keep the original archive unchanged, and give modified builds their own identities. Keep releases in separate folders and study recordings in separate data locations.

## Current development and documentation checks

Use the 12.1.0 release's source and build report for the current GUI implementation. Its numerical workers and attribution records retain their named versions; the research manuscript version is not an application version. The guidance below is explicitly historical.

From a repository checkout, run `python tools/check_docs.py` before publishing documentation changes. It checks maintained Markdown/HTML relative links and heading targets, current release references and known excluded paths. It separately reports historical-document references; it does not rewrite archived originals. Run the same check before merging documentation changes. HTTP availability and release-asset digests require the separate live publication check.

For new research deposits, retain the paper version, input/source identities, requirements, entry command, expected output, verification scope and applicable notices. Saved-table verification, raw-data replay, hardware tests and scientific validation remain distinct.

The public application source is still supplied inside its release ZIP. A maintained extracted source tree and reproducible build pipeline remain a separately scoped roadmap task. Never copy a whole development workspace into the public repository.

## Historical 10.5.4 implementation guidance

This section records the contracts and evidence inspected in 10.5.4.

The [Alpha 10.5.4 build validation](../docs/releases/alpha-10.5.4/BUILD_VALIDATION_v1_0_0_alpha_10_5_4.json) records current regression, native visual integration, packaged admission, runtime dependency closure and distribution checks. The [implementation and evidence guide](../docs/releases/alpha-10.5.4/UPDATE_TRACEABILITY_ALPHA_10_5_4.md) identifies the source bindings and boundaries. The [all-protocol certification](../docs/releases/alpha-10.5.4/PROTOCOL_CERTIFICATION_v1_0_0_alpha_10_5_4.md) has a software-only scope; it does not establish human-session, physical-device, display/audio timing or scientific validity. Package evidence applies to its identified source and environment; a modified build needs its own evidence.

Earlier acquisition, SDK, model and build receipts remain historical even when retained in the application tree. A fresh full installation, optional Zuna installation/inference, physical hardware acceptance and cross-device timing were not reexecuted as part of the Alpha 10.5.4 release gate. Fresh-extraction smoke testing is a separate software check, not an installation test. The [retained Alpha 10.5.2 implementation guide](../docs/releases/alpha-10.5.2/UPDATE_TRACEABILITY_ALPHA_10_5_2.md) documents the unchanged Gamma Scalpel and optical implementations.

The repository's [attribution evidence](../../docs/attribution/) describes a separate source-update review, including its own [validation scope](../../docs/attribution/VALIDATION.json). Preserve the distinct identity and scope of each receipt.

## Make changes reviewable

1. Describe the behavior being changed and the exact starting release.
2. Preserve protocol, hardware, run, recording and analysis identities wherever the change affects existing evidence. Keep original XDF measurements available beside derived results.
3. Use relevant package checks and a minimal synthetic reproduction for the affected behavior. Record what ran, its environment and its results.
4. Identify anything left untested. Keep software tests, existing-recording checks, physical-device tests, timing measurements and scientific validation distinct.
5. Update documentation, citations and notices when behavior or incorporated material changes. Keep public launchers, manifests and release documentation consistent with the resulting version.

Estimator changes need a clear numerical definition and meaningful negative controls. Gamma reference screening requires explicit source, participant, units, quality and timing support; quiet references cannot establish neural origin. Optical conversion requires verified instrument facts and a recording-specific binding/baseline. The bundled Athena raw profile does not establish hemoglobin mapping.

Visual Analysis changes need explicit source/clock mapping, fixed calibration and scales, and distinct represented time, window support and availability. Keep recorded-prefix results independent of future samples, reset state on seeks/source changes, and preserve missing-data and pending-response behavior. Completed CAI, historical NIP and experimental Autonomic state retain separate meanings; raw EEG/RR cannot supply missing CAI, NIP or CAI-SID components. The [Visual Analysis guide](../docs/releases/alpha-10.5.4/VISUAL_ANALYSIS_ALPHA_10_5_4.md) documents those contracts.

The v1.1 experimental streaming visual-state and API-A methods use an explicit `config.calibration_start_seconds` offset from the unchanged shared recording origin, default 0. Preserve fixed-interval calibration, minimum valid support, gap checks and prefix independence when changing baseline selection. Moving the requested baseline does not move the recording clock or qualify unsupported metrics.

Acquisition changes need an explicit stream/transport contract and device-appropriate evidence. Alpha 10.5.4 retains the unchanged Athena route's scoped transport/recording admission with its original evidence. Software checks and offline recordings do not qualify a changed physical route or Cerelog–Athena timing. The bundled timing-patched LabRecorder likewise retains its separately declared synthetic qualification.

Alpha 10.5.4 restores the exact retained Athena receipt as an allowlisted runtime dependency. Preserve its original identity and SHA-256, recursive hardware/analysis hash closure and missing/altered-evidence rejection. Check local runtime configuration paths in source, staged layout and extracted delivery; omitting required evidence is a packaging failure, not grounds to weaken admission checks.

For contributions, begin with [CONTRIBUTING](../../CONTRIBUTING.md), [citation and attribution guidance](../../CITATIONS_AND_ATTRIBUTION.md), and the applicable [third-party notices](../../THIRD_PARTY_NOTICES/). Preserve upstream credits and file-specific terms.

## Future source layout

Publishing a maintained extracted source tree would require a documented relationship to the release archive, reproducible packaging, retained notices and clear release ownership. That work is a [roadmap item](../roadmap.md).

For historical comparisons, the [Alpha 10.2.1 package](../releases/alpha-10.2.1/PRAYCG_ControlCenter_v1_0_0_alpha_10_2_1.zip) and its [installation guide](../docs/releases/alpha-10.2.1/INSTALLATION_ALPHA_10_2_1.md) remain available with their original release identities.

[Workbench](../README.md) · [Visual Analysis guide](../docs/releases/alpha-10.5.4/VISUAL_ANALYSIS_ALPHA_10_5_4.md) · [Retained Gamma and optical guide](../docs/releases/alpha-10.5.2/ANALYSIS_FORGE_ALPHA_10_5_2.md) · [Research program](../../research/README.md) · [Hardware projects](../../hardware/README.md)
