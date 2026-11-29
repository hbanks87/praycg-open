# Micro Handoff timing

Gamma/theta envelope overlap, asymmetry and peak-to-peak latency are distinct properties. The latest test fixes peak delay as the target and shows why the historical directional score can change with shape at fixed peak timing.
## Define the timing target

For peak latency, use `Δt = t_theta_peak − t_gamma_peak` within a predefined event and search interval. Under that convention, positive delay denotes gamma first. Simultaneous peaks remain simultaneous when burst tails change.

Overlap and directional envelope asymmetry depend on signal shape as well as timing. A delayed average measures a further property. An estimator therefore needs tests that vary burst width and tail shape at fixed true delay, with frozen filtering and source support.

## Density and prediction

Density summarizes supported joint activity over time. A phase difference in density does not establish the order of two peaks. Test its additional behavioral prediction against band power and the declared controls, preserving participant and material holdouts.


The [CAI, SID and Micro Handoff theory page](../theory/cai-sid-micro/README.md) gives the definitions, research findings, available PDFs and reproduction links.

[All concepts](README.md) · [Algorithm versions](../algorithms/README.md)
