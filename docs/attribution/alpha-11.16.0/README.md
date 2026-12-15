# Public Workbench 11.16.0 · 15 December 2026

## EMG Monitor 0.1.0

Cite Hoyt Banks (2026), PRAYCG EMG Monitor 0.1.0 in Public Workbench 11.16.0. Report live or replay mode, source and channel identities, available clock checks, rates, units, passband and notch choices. The overview uses the recorded extrema within display bins. The separate viewer keeps first, minimum, maximum and last samples in each dense pixel. Its timing display cannot verify physical alignment.

The [EMG-GUI project by pareeknikhil](https://github.com/pareeknikhil/emg-gui) informed the choice of simultaneous raw and filtered views and spectrograms. This release integrates the separately written PRAYCG monitor. It includes no EMG-GUI distribution or ModernGL renderer.

- [Lab Streaming Layer](https://doi.org/10.1162/IMAG.a.136) and [pylsl](https://github.com/labstreaminglayer/pylsl) supply passive inlets and clock estimates. [pyxdf](https://github.com/xdf-modules/pyxdf) reads recordings with clock synchronization enabled and timestamp smoothing disabled.
- [NumPy](https://doi.org/10.1038/s41586-020-2649-2) and [SciPy](https://doi.org/10.1038/s41592-019-0686-2) supply array operations and filtering. The viewer uses a causal Butterworth bandpass, optional notch, 100 ms trailing RMS and 200 ms spectral windows. The [method notes](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/EMG_MONITOR.md) describe display settings and limitations.
- [Python Tkinter](https://docs.python.org/3/library/tkinter.html) and [Pillow](https://python-pillow.github.io/) supply the user interface and image rendering. These dependencies are obtained separately during installation. See [upstream notices](https://github.com/hbanks87/praycg-open/tree/main/THIRD_PARTY_NOTICES) and [project terms](https://github.com/hbanks87/praycg-open/blob/main/LICENSE.md).

## Source and method boundaries

The EMG-GUI design reference was reviewed at [commit 1883b79](https://github.com/pareeknikhil/emg-gui/tree/1883b793419815b4155f0c9374da414509131486). No endorsement is implied. The public ZIP retains the existing method registries and 234 notice files. Dependencies installed separately retain their upstream terms. This review covers the changes in this release. It cannot certify the origins of every historical line or the transitive dependencies of each local installation.

The synthetic example tests the display. The [build report](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.16.0/BUILD_REPORT.md) documents the separate loopback and replay checks. Raw data, real-world timing and artifact classification require their own checks. Use the [master attribution record](https://github.com/hbanks87/praycg-open/blob/main/CITATIONS_AND_ATTRIBUTION.md) and [research bibliography](https://github.com/hbanks87/praycg-open/blob/main/research/bibliography/README.md) to cite other operations.
