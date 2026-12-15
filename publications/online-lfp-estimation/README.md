# Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks

## Overview

**How can a charge estimator cope with a current sensor that is consistently wrong?**

Junzhe Shi, Dylan Kato, Shida Jiang, Chitra Dangwal, Scott Moura

Conference paper · IFAC-PapersOnLine · 2023

[Publication record](https://doi.org/10.1016/j.ifacol.2023.12.012) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:Se3iqnhoufwC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.ifacol.2023.12.012) appears in *IFAC-PapersOnLine*. The linked abstract is the source for the reported comparison.

The [conference proceedings](https://ifac-control.org/publications/what-is-ifac-papersonline/) identify the publication series. The [Berkeley laboratory entry](https://ecal-ucb.github.io/ecal_website/papers/shi2023robust.html) gives the author order and pages 127 to 132.

### Author Summary

A small, persistent error in a current sensor can grow into a large error in the charge remaining in a lithium iron phosphate cell. The method updates the cell model as measurements arrive. A neural network uses the updated information to estimate charge, and a filter combines estimates over time according to their uncertainty. This gives the estimator a way to follow changes in the cell even when the voltage varies little.

### Research Questions

How does a layered estimator behave with a steady current offset and random measurement noise present together?

### Keywords

Search terms include lithium iron phosphate, current sensor bias, online parameter estimation and neural networks.

## Historical Context

### State of the Field

Earlier work had explicitly treated current sensor bias as an estimation problem. Lithium iron phosphate cells add a long voltage plateau where a drifting current estimate is difficult to correct.

### Prior Work

[Charkhgard and Farrokhi (2010)](https://doi.org/10.1109/tie.2010.2043035) combined neural networks with a filter that corrects a state estimate using measured voltage. [He and colleagues (2019)](https://doi.org/10.1002/er.4557) studied how to correct bias in a current sensor. In a lithium iron phosphate cell, a flat voltage curve makes it especially difficult to correct accumulated drift.

### Research Gap

Random fluctuations may cancel over time. A persistent sensor offset accumulates with the same sign while voltage changes little.

### What Was New at the Time

The estimator combines adaptation, learning and filtering in a test that includes both steady bias and random noise.

## Scientific Contributions

![Biased current and noisy voltage. Adapt parameters and filter estimates. Track remaining charge.](figures/decision.svg)

*The estimator uses voltage readings to track the remaining charge when the current sensor has a persistent bias.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Separate the task of adapting model parameters from learning a relationship to charge and smoothing the resulting estimate.

### Methodology

An adaptive Kalman filter updates model parameters from measurements. A neural network uses the resulting information and a final Kalman filter combines estimates over time according to their uncertainty.

### Key Findings

The paper reports a root mean square charge error of 2.248% with a current bias of 0.2 amperes and random noise of 5 milliamperes and 5 millivolts. The error measure squares deviations before averaging, so larger deviations have greater influence.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.ifacol.2023.12.012) · Abstract, three estimation layers
- [E2](https://doi.org/10.1016/j.ifacol.2023.12.012) · Abstract, current bias and random noise case

## Understanding the Results

### Intuitive Explanation

A clock running a little fast gains time every day. Random variation around the correct speed behaves differently from a steady drift.

### Examples and Counterexamples

A current trace with a sustained offset and noisy voltage readings enter the estimator. The output is an updated charge estimate. A steady offset accumulates as the estimator adds up current over time. Random errors centered on zero can partly cancel.

### Assumptions

The online parameter update needs informative operating variation, and the learned mapping must cover the relevant cell behavior.

### Limitations

Little variation in current can leave parameters weakly determined, especially on the flat part of the voltage curve.

### Common Misinterpretations

The 0.2 ampere value describes the imposed current measurement bias. The percentage describes the resulting charge estimation error.

## Research Evolution

### Publication Timeline

- [2023](https://doi.org/10.1016/j.ifacol.2023.12.012) · The conference paper appears in IFAC-PapersOnLine, volume 56, issue 3, pages 127 to 132.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The 2026 paper [An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](../fisher-information-lfp/README.md) addresses a related decision. The relative weight of a reading varies with the local information in the measurement.

### Independent Validation

The original test fixes the current bias and the noise levels in both sensors. The later estimator changes the weight given to voltage. Applying both estimators to the same biased and noisy signals would isolate how that weighting affects charge error.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4390017971)

## Relevance Today

### Enduring Contributions

Random noise and a steady offset need distinct tests because their effects accumulate differently.

### What Has Changed

The [2026 study of Fisher information](https://doi.org/10.1016/j.egyai.2026.100693) makes the weight of each observation depend on how well it distinguishes nearby charge levels. This suggests examining the portion of a drive spent on the voltage plateau when interpreting the earlier results.

### Practical Applications

A battery engineer can distinguish a systematic current offset from random sensor variation when evaluating an estimator on a known trace.

### When to Use This Method

Use the layered design when the sensor history contains enough variation to update the model parameters.

### When Not to Use This Method

If the sensor offset is directly measurable during a known zero-current period, use that independent observation as a calibration reference.

## Broader Connections

### Connections to Other Fields

Navigation systems that integrate acceleration also accumulate bias. An independent position observation can help constrain the drift.

### Connections to My Other Research

The later Fisher information study asks how much weight a voltage reading deserves. The layered estimator focuses on the processing needed to turn measurements into a charge estimate. Read the companion guide to [An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](../fisher-information-lfp/README.md).

### Modern Interpretations

A useful sensor specification describes bias over time as well as short-term precision. The two influence charge tracking through different mechanisms.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Conference abstract, current bias and noise](https://doi.org/10.1016/j.ifacol.2023.12.012)

### Original Motivation

Current measurements tell us how much charge has entered or left a cell. A bias in the same direction at every reading accumulates throughout a trip. The study asks how to track charge when the voltage curve is too flat over much of the operating range to reveal that drift easily.

### Lessons Learned

A steady bias and a random fluctuation have different consequences for tracking. In the reported test, the current bias was 0.2 amperes. The random noise levels were 5 milliamperes in current and 5 millivolts in voltage. Under those conditions, the root mean square error in charge was 2.248%. This measure gives larger misses more weight by squaring the errors before averaging and taking the square root.

### What I Would Do Differently Today

To see when the estimator recovers from drift, the same trip could be divided into periods when voltage changes little with charge and periods when it changes sharply. The charge error at each transition would show how much drift accumulated and how quickly the next informative readings reduced it.

## Future Directions

### Unresolved Questions

When does online parameter adaptation add value beyond a fixed learned correction?

### Testable Hypotheses

Compare fixed and adaptive parameters on the same biased-current trace. The prediction is a smaller accumulated charge error after extended operation. Equal or greater drift would challenge it.

### Potential Research Opportunities

A diagnostic could distinguish poor excitation from an out-of-range sensor offset and indicate which measurement would help.

## Resources

### Code

The [conference paper](https://doi.org/10.1016/j.ifacol.2023.12.012) describes how online updates, a learned relationship and filtering work together. Trace which measured signals enter each stage before interpreting the filter output.

### Data

The primary comparison specifies a current bias as well as separate random perturbations in measured current and voltage.

### Reproduction Instructions

Find the case combining a 0.2 ampere bias with both random noise terms. Compare the layered and conventional estimators on that case using the same definition of root mean square error.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.1016/j.ifacol.2023.12.012) for layered charge estimation under a specified current sensor bias. The abstract gives the charge error for a current bias of 0.2 amperes with random noise of 5 milliamperes and 5 millivolts. Keep those settings together.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2023onlinelfpestimation`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Two-layer online state-of-charge estimation of lithium-ion battery with current sensor bias correction](https://doi.org/10.1002/er.4557) (2019).
- [State-of-Charge Estimation for Lithium-Ion Batteries Using Neural Networks and EKF](https://doi.org/10.1109/tie.2010.2043035) (2010).
- [An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](https://doi.org/10.1016/j.egyai.2026.100693) (2026).

## Revision History

This guide was revised on December 14, 2026, using [IFAC-PapersOnLine, 2023](https://doi.org/10.1016/j.ifacol.2023.12.012). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
