# CAI, SID and Micro Handoff

Changing the shape of a burst reversed the lag score while the peaks stayed fixed. [Burst shape · 24 December study](../../publications/README.md#burst-morphology)

CAI combines declared fast and delayed features under artifact and coverage rules. SID summarizes supported time density. Micro Handoff asks a more specific question about the relative timing of gamma and theta envelopes. These quantities require their own intervals, direction definitions and validation targets.

Historical Micro density favored Target over scrambled Control in five of six eligible recordings, predominantly from one person. In the separate 71-person, 4,457-case crossmodal comparison, its incremental predictive gain was −0.00155, with a 97.5% interval of −0.01351 to +0.00158. That interval excludes the study's +0.010 working benefit for this density feature beyond power and the specified controls.

The November 28 Micro timing test froze peak-to-peak delay as its target. The unchanged v0.3 score could call direction for coincident peaks and reverse a genuine 200 ms delay under opposed burst shapes. All 324 saved synthetic comparisons reproduced. This supports an envelope-asymmetry interpretation and leaves a direct peak-latency estimator as a separately testable proposal.

Delayed support describes when a feature is measured. It does not imply a low-frequency signal. Removing reused NAS inputs would change the method and requires an explicit new version.

## Review documents

These are the dated source reviews and specifications behind the account above. Report-local paths identify the original research workspace. Reproduction requires the named source data, code and environment described in each report. The public program and publication links below identify the available replay packages.

- [MICRO_TIMING_REVIEW_20261128.txt](MICRO_TIMING_REVIEW_20261128.txt)
- [MICRO_TIMING_FREEZE.txt](MICRO_TIMING_FREEZE.txt)
- [CAI, SID and Micro Handoff review, methods edition](CAI_SID_MICRO_THEORY_REVIEW_20261121.pdf)

## December measurement review

The completed 8 December diagnostics found that waveform shape can bias width estimates even with known peak/carrier information, while the adopted uncertainty calculation can be dominated by residual noise. A good curve fit therefore does not establish an accurate width or biological handoff time. No correction was adopted and biological handoff remains untested.

The historical score, candidate width estimator and proposed peak-delay target retain separate identities. This summary updates their interpretation without uploading development simulations or changing CAI/SID equations.

## Definitions, research and reproduction

- [CAI/SID definitions](../../concepts/cai-sid.md)
- [Original methods supplement](../../protocols/originals/docs/PRAYCG_v0_93_to_v0_95_Protocols_Theory_and_Analysis_Methods.md)
- [Endpoint and coverage map](../../algorithms/public-alpha-11-13.md)

Review date · 9 December 2026

[All theory topics](../README.md) · [Algorithms](../../algorithms/README.md)
