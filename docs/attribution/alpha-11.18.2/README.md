# Public Workbench 11.18.2 attribution

Banks, Hoyt (2026). *PRAYCG Workbench, Public edition*, Alpha 11.18.2. [Release](https://github.com/hbanks87/praycg-open/releases/tag/PRAYCG_Workbench_Public_A11.18.2) · [Software citation](../../../CITATION.cff) · [Shipped credits](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/CITATIONS.md)

## Acquisition

Lab Streaming Layer’s [LabRecorder 1.19.0](https://github.com/labstreaminglayer/App-LabRecorder/releases/tag/v1.19.0) supplies the Windows program and command-line recorder used here. See the [upstream revision](https://github.com/labstreaminglayer/App-LabRecorder/tree/34f8ae643034ac276102b72857616d992ee5b5a4), [timestamp issue](https://github.com/labstreaminglayer/App-LabRecorder/issues/149) and [upstream correction](https://github.com/labstreaminglayer/App-LabRecorder/pull/162). The Workbench setup verifies the upstream archive, supplies a local configuration and records the component fingerprints. The distribution includes the upstream license in `app/deployment/recorder_119/LICENSE`. The upstream 1.19.0 binaries are obtained separately at installation. The functional pilot retains its earlier pinned recorder. Cite the executable actually used.

The [joint bench](../../../workbench/docs/cerelog-bench.md) checks expected streams and channel values. The [software rehearsal](../../../workbench/docs/validation.md) measured the behavior of a real recorder using synthetic publishers and artificial light edges. It cannot establish physical synchronization, timing of a participant session or sensor performance.

## Study analysis and AI

Credit the source dataset, measurement definition, analysis software and human review used in the study. The Workbench can open saved Gamma Scalpel and NUPI comparisons. Reading a report does not rerun the originating method. The [11.17.0 review methods](../alpha-11.17.0/README.md) and [earlier acquisition and display credits](../alpha-11.16.0/README.md) preserve their own scope.

The OpenAI API chooser includes `gpt-6.3-astra`. Document the provider, model, inputs and scope of any assistance actually used. These release tests used simulated API responses. Upstream software, third-party materials and datasets retain their own terms.
