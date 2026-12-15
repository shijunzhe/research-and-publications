# An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries

## Overview

**When a battery voltage barely changes, how much should it influence the charge estimate?**

Junzhe Shi, Shida Jiang, Shengyu Tao, Jaewong Lee, Manashita Borah, Scott Moura

Journal article · Energy and AI · 2026

[Publication record](https://doi.org/10.1016/j.egyai.2026.100693) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:Wp0gIr-vW9MC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://arxiv.org/pdf/2507.01173v1)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2507.01173v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.egyai.2026.100693) gives the formal citation.

### Author Summary

A lithium iron phosphate (LFP) cell can lose substantial charge while its voltage barely changes. The state of charge (SOC) is the fraction of usable charge remaining. The method estimates it by tracking the current that flows into and out of the cell and by reading the voltage. It gives voltage more weight when a reading can distinguish nearby charge levels.

The researchers tested the method on a physical cell over four driving cycles. Charge estimation error fell by up to about 80% relative to the unscented Kalman filter, a standard method for combining predictions with sensor readings.

### Research Questions

When should the estimator rely on current? How can a voltage reading distinguish nearby charge levels after a change in load?

### Keywords

The estimator adjusts the weight of voltage measurements when large changes in charge produce little change in voltage.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [State Estimation and Uncertainty Quantification](../../research/estimation.md) |
| Methods | [Fisher information](../by-method.md#fisher-information) · [Adaptive sensor fusion](../by-method.md#adaptive-sensor-fusion) |
| Research problems | State of charge estimation · Flat voltage plateaus |
| Applications | [Battery systems](../by-application.md#battery-systems) |
| Related terms | lithium iron phosphate · voltage hysteresis |

## Historical Context

### State of the Field

By 2024, battery researchers had several ways to estimate the fraction of usable charge remaining. A persistent problem was that a small voltage error could imply a large charge error on a flat part of the voltage curve.

### Prior Work

[Charkhgard and Farrokhi (2010)](https://doi.org/10.1109/tie.2010.2043035) combined a learned battery relationship with an extended Kalman filter, which uses a local linear approximation to update a state estimate. [Demirci and colleagues (2024)](https://doi.org/10.1016/j.est.2024.111435) surveyed ways to estimate charge. On a flat voltage plateau, two charge levels can produce nearly identical voltages. That gives a reason to vary the weight of the voltage reading itself.

### Research Gap

Counting current drifts when the sensor has a steady bias. Voltage offers a correction only when different charge levels produce distinguishable readings.

### What Was New at the Time

The relative weight of a reading varies with the local information in the measurement.

## Scientific Contributions

![The estimator uses measured current to track charge and gives voltage more weight where a change in charge produces a clearer voltage change.](figures/decision.svg)

*The filter adjusts how much it learns from voltage according to how clearly that voltage distinguishes nearby charge levels.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Fisher information describes how strongly a measurement can distinguish nearby states given its noise. It provides a reason to change the weight on voltage as operating conditions change.

### Methodology

The method accumulates measured current and infers charge separately from voltage. A three-dimensional map relates open-circuit voltage, charge and hysteresis, the dependence of voltage on recent charging history. The estimator adjusts the fusion weights as the current varies and the voltage curve changes slope.

The estimator updates the cell parameters using 100 seconds of measurements sampled once per second. Averaging information across a window reduces sensitivity to noise. Making that window longer also delays the response to a change in the cell.

### Key Findings

In the journal article, the authors report results for a physical cell tested on four driving cycles. The largest reported reduction in charge estimation error was about 80% relative to the unscented Kalman filter, which propagates representative states through a nonlinear model.

Figure 11 of the arXiv manuscript follows a cell that starts at 20% charge while the estimator starts at 100%. At 25 degrees Celsius, the root mean square error over the test was 2.54% of full capacity for the adaptive method and 6.69% for the unscented Kalman filter.

The lower panel separates recovery from accuracy after recovery. Once the estimates converged, the largest absolute errors were 3.19% of capacity for the adaptive method and 5.95% for the comparison filter. The root mean square error above gives more weight to large deviations, including those during recovery.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.egyai.2026.100693) · Abstract, fusion of current and voltage
- [E2](https://doi.org/10.1016/j.egyai.2026.100693) · Abstract, single-cell driving cycles and unscented filter comparison

Page numbers below refer to the [source file](https://arxiv.org/pdf/2507.01173v1) (arXiv manuscript v1).

- [E3](https://arxiv.org/pdf/2507.01173v1#page=7) · File page 7, Parameter estimation window and voltage history
- [E4](https://arxiv.org/pdf/2507.01173v1#page=14) · File pages 14 to 15, Figures 10 and 11

## Understanding the Results

### Intuitive Explanation

On the flat part of a contour map, many positions have nearly the same elevation. A height reading becomes more useful when the path reaches a steep slope.

### Examples and Counterexamples

Figure 11 starts both estimators with a full battery reading. The cell cycles between 20% and 80% charge, where voltage provides little information about small changes in charge. The lower panel shows how quickly the initial error falls. Later peaks in the same panel show how far the estimate drifts as the cell changes between charging and discharging.

### Assumptions

The voltage map and the assumed measurement noise must describe the cell and temperature in use. A useful correction also needs sufficient variation in the observed signal.

### Limitations

A long plateau combined with a biased current sensor can leave both estimates weakly constrained.

### Common Misinterpretations

The largest relative reduction in charge estimation error across the four driving cycles was about 80%. The percentage uses the comparison filter’s error as its denominator.

## Research Evolution

### Publication Timeline

- [2025-07-01](https://arxiv.org/abs/2507.01173v1) · The arXiv title for v1 is “An Adaptive Estimation Approach based on Fisher Information to Overcome the Challenges of LFP Battery SOC Estimation”.
- [2026-02-11](https://openalex.org/W7128594514) · OpenAlex gives this date for the journal record.
- [2026-05](https://doi.org/10.1016/j.egyai.2026.100693) · The paper appears in Energy and AI.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Zhang and colleagues (2026)](https://doi.org/10.1016/j.apenergy.2026.128380) studied charge estimation in real-world battery packs. Cells in a pack can differ in their states even when an instrument reports a single pack voltage.

### Independent Validation

The authors compared filters on a cell over four driving cycles. Zhang and colleagues studied complete battery packs, where the measured voltage combines contributions from cells at different charge levels. An independent test on a pack could compare each filter’s estimate with a reference charge measured for that pack, including periods when the voltage changes very little.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W7128594514)

## Relevance Today

### Enduring Contributions

A sensor’s value for estimating charge depends on where the cell is operating on the voltage curve.

### What Has Changed

The [pack-level estimation study](https://doi.org/10.1016/j.apenergy.2026.128380) extends the practical question to cells that can occupy different parts of the voltage curve at the same time. A pack operator needs to identify which cells provide informative voltage readings.

### Practical Applications

A battery management engineer can examine the estimated weight on voltage alongside current bias and temperature when diagnosing drift.

### When to Use This Method

Use adaptive fusion when both current and voltage are available and the voltage sensitivity varies across the cycle.

### When Not to Use This Method

For an uncharacterized chemistry, establish the voltage relationship and sensor accuracy before reusing the fusion weights.

## Broader Connections

### Connections to Other Fields

Satellite navigation also combines a drifting estimate with intermittent measurements whose precision changes with geometry.

### Connections to My Other Research

The earlier layered estimator learned a correction from measured behavior. Here the question becomes when voltage itself gives enough information to justify a correction. Read the companion guide to [Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](../online-lfp-estimation/README.md).

### Modern Interpretations

A battery display could report the time since the last informative voltage observation, giving an operator context for a stable-looking charge number.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [arXiv manuscript v1](https://arxiv.org/pdf/2507.01173v1)

### Original Motivation

Tracking current works well while the sensor is accurate, but even a small persistent bias accumulates over time. Voltage offers another way to estimate charge. The difficulty is deciding when a voltage reading carries enough information to correct that drift.

### Lessons Learned

An incorrect starting value tests how quickly an estimator can learn from a voltage signal that barely changes. In [Figure 11](https://arxiv.org/pdf/2507.01173v1#page=15), I look at the first correction and at later peaks separately because a driver needs a credible initial range and a stable reading over the rest of the trip.

### What I Would Do Differently Today

I would report the time to reach a chosen error tolerance alongside the error over the next complete charge and discharge cycle. Repeating that comparison at different temperatures would show when the voltage reading becomes useful again.

## Future Directions

### Unresolved Questions

Can fusion weights warn an operator when the next voltage correction will be unreliable?

### Testable Hypotheses

Compare fixed and adaptive weights on identical plateau segments with the same current offset. The prediction is smaller charge error after long flat segments. Equal or larger error would refute it.

### Potential Research Opportunities

A diagnostic display could mark the last informative measurement and show how long the estimator has relied mainly on current.

## Resources

### Code

The [journal article](https://doi.org/10.1016/j.egyai.2026.100693) describes how the estimator weights voltage measurements. The [preprint](https://arxiv.org/abs/2507.01173v1) gives a public account of the estimation method. Match the filter and test conditions to the version being cited.

### Data

The reported tests use an actual lithium iron phosphate cell and four driving cycles, including cases with biased current and erroneous starting charge.

### Reproduction Instructions

Match the current profiles in [Figure 10](https://arxiv.org/pdf/2507.01173v1#page=14) to the charge trajectories in Figure 11. Read time in hours along the horizontal axis. Use the upper panel for remaining charge and the lower panel for absolute error. The caption identifies the maximum errors after convergence and the root mean square errors over the test.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.egyai.2026.100693) for information-based fusion on flat voltage plateaus. The abstract gives the largest relative reduction for a physical cell over the tested driving cycles. Name the unscented Kalman filter as the comparator when quoting that reduction.

For a specific test on the flat part of the voltage curve, cite [Figure 11 in the manuscript](https://arxiv.org/pdf/2507.01173v1#page=15) and give the starting error and temperature.

For the role of biased current readings, compare the earlier [conference paper](../online-lfp-estimation/README.md#key-findings), which specifies the injected bias and sensor noise.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2026fisherinformationlfp`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Review of battery state estimation methods for electric vehicles - Part I: SOC estimation](https://doi.org/10.1016/j.est.2024.111435) (2024).
- [State-of-Charge Estimation for Lithium-Ion Batteries Using Neural Networks and EKF](https://doi.org/10.1109/tie.2010.2043035) (2010).
- [State of charge estimation of real-world lithium iron phosphate battery packs combining model-based and data-driven approaches](https://doi.org/10.1016/j.apenergy.2026.128380) (2026).
- [Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](https://doi.org/10.1016/j.ifacol.2023.12.012) (2023).

## Revision History

On December 15, 2026, the guide added the initial charge mismatch and the distinction between recovery and subsequent accuracy. It also explains how to compare a cell test with a measurement for a complete pack.

This guide was revised on December 14, 2026, using [Journal abstract, Energy and AI (2026)](https://doi.org/10.1016/j.egyai.2026.100693). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
