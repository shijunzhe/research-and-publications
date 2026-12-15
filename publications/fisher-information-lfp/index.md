# An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries

## Overview

**When a battery voltage barely changes, how much should it influence the charge estimate?**

Junzhe Shi, Shida Jiang, Shengyu Tao, Jaewong Lee, Manashita Borah, Scott Moura

Journal article · Energy and AI · 2026

[Publication record](https://doi.org/10.1016/j.egyai.2026.100693) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:Wp0gIr-vW9MC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2507.01173v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.egyai.2026.100693) gives the formal citation.

### Author Summary

A lithium iron phosphate (LFP) cell can lose substantial charge while its voltage barely changes. The state of charge (SOC) is the fraction of usable charge remaining. The method estimates it by tracking the current that flows into and out of the cell and by reading the voltage. It gives voltage more weight when a reading can distinguish nearby charge levels.

The researchers tested the method on a physical cell over four driving cycles. Charge estimation error fell by up to about 80% relative to the unscented Kalman filter, a standard method for combining predictions with sensor readings.

### Research Questions

When should the estimator rely on current? How can a voltage reading distinguish nearby charge levels after a change in load?

### Keywords

Search terms include lithium iron phosphate, state of charge, Fisher information and voltage hysteresis.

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

![Current and terminal voltage. Estimate how informative voltage is. Adjust the charge estimate.](figures/decision.svg)

*The filter adjusts how much it learns from voltage according to how clearly that voltage distinguishes nearby charge levels.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Fisher information describes how strongly a measurement can distinguish nearby states given its noise. It provides a reason to change the weight on voltage as operating conditions change.

### Methodology

The method accumulates measured current and infers charge separately from voltage. A three-dimensional map relates open-circuit voltage, charge and hysteresis, the dependence of voltage on recent charging history. The estimator adjusts the fusion weights as the current varies and the voltage curve changes slope.

### Key Findings

In a physical cell tested on four realistic driving cycles, the authors report a reduction of up to about 80% in charge estimation error relative to the unscented Kalman filter, which propagates representative states through a nonlinear model.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.egyai.2026.100693) · Abstract, fusion of current and voltage
- [E2](https://doi.org/10.1016/j.egyai.2026.100693) · Abstract, single-cell driving cycles and unscented filter comparison

## Understanding the Results

### Intuitive Explanation

On the flat part of a contour map, many positions have nearly the same elevation. A height reading becomes more useful when the path reaches a steep slope.

### Examples and Counterexamples

A nearly constant voltage and a sustained discharge current favor counting the current. Near a steep voltage transition, a new reading can help correct accumulated drift. The same voltage after charging and after discharging can imply different charge levels.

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

The original experiment compares the filters on a single cell over four driving cycles. Zhang and colleagues study complete packs, where the measured voltage combines contributions from cells at different charge levels. A comparison at pack level needs a reference charge for the unit being estimated.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, voltage and current estimates](https://doi.org/10.1016/j.egyai.2026.100693)

### Original Motivation

Tracking current works well while the sensor is accurate, but even a small persistent bias accumulates over time. Voltage offers another way to estimate charge. The difficulty is deciding when a voltage reading carries enough information to correct that drift.

### Lessons Learned

A precise voltage reading can still tell us very little about charge. On the flat part of the voltage curve, a wide range of charge levels fits nearly the same reading. Where the curve becomes steep, even a small change in charge can be visible above the measurement noise. That change in sensitivity explains why the best weight for voltage varies during a trip.

### What I Would Do Differently Today

The transition out of the flat part of the voltage curve offers a way to test the timing of a correction. Comparing the weight given to voltage with the charge error before and after the transition would show when the estimator starts to recover from an accumulated current bias.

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

Use the journal abstract for the maximum relative error reduction. Identify the cell, cycle, starting charge error, temperature and current offset. Read the adaptive and unscented filter results under the same settings and distinguish a maximum reduction from a typical cycle.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.egyai.2026.100693) for information-based fusion on flat voltage plateaus. The abstract gives the largest relative reduction for a physical cell over the tested driving cycles. Name the unscented Kalman filter as the comparator when quoting that reduction.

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

This guide was revised on December 14, 2026, using [Journal abstract, Energy and AI (2026)](https://doi.org/10.1016/j.egyai.2026.100693). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
