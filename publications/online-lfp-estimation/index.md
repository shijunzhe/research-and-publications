# Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks

## Overview

**How can a charge estimator cope with a current sensor that is consistently wrong?**

Junzhe Shi, Dylan Kato, Shida Jiang, Chitra Dangwal, Scott Moura

Conference paper · IFAC-PapersOnLine · 2023

[Publication record](https://doi.org/10.1016/j.ifacol.2023.12.012) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:Se3iqnhoufwC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [conference abstract](https://doi.org/10.1016/j.ifacol.2023.12.012) appears in *IFAC-PapersOnLine*. The [Berkeley laboratory entry](https://ecal-ucb.github.io/ecal_website/papers/shi2023robust.html) identifies the meeting, the authors and pages 127 to 132.

### Author Summary

A small offset in a current sensor can make the estimated charge drift throughout a bus trip. This study uses the cell’s voltage response to correct errors that accumulate as a controller adds up current. On a simulated bus drive with a positive bias of 0.2 amperes, the combined estimator reduced the root mean square error in remaining charge from 10.535% for the neural network alone to 2.248% of capacity.

### Research Questions

How does a layered estimator behave with a steady current offset and random measurement noise present together?

### Keywords

The estimator combines an updated battery model with neural network predictions to track charge when the current sensor has a bias.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [State Estimation and Uncertainty Quantification](../../research/estimation.md) · [Machine Learning and Deep Learning](../../research/machine-learning.md) |
| Methods | [Online parameter estimation](../by-method.md#online-parameter-estimation) · [Adaptive Kalman filtering](../by-method.md#adaptive-kalman-filtering) · [Deep neural networks](../by-method.md#deep-neural-networks) |
| Research problems | State of charge estimation · Current sensor bias |
| Applications | [Battery systems](../by-application.md#battery-systems) |
| Related terms | lithium iron phosphate |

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

![The estimator updates the battery model from sensor records and corrects the charge estimate as a steady current bias accumulates.](figures/decision.svg)

*The estimator uses voltage readings to track the remaining charge when the current sensor has a persistent bias.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Separate the task of adapting model parameters from learning a relationship to charge and smoothing the resulting estimate.

### Methodology

An adaptive filter estimates how the cell responds to changing current. It sends the neural network an estimate of the voltage at rest and a factor describing how much of a temporary voltage change remains after a sampling interval. The second input helps distinguish charge levels where the resting voltage changes very little. A Kalman filter combines the network estimate with the charge obtained by accumulating current over time. It gives more weight to the estimate with lower uncertainty.

### Key Findings

On a simulated bus drive with a positive current bias of 0.2 amperes, the combined estimator had a root mean square state of charge error of 2.248%. Table 1 gives 10.535% for the network alone and 12.598% for the extended Kalman filter, which directly updates a nonlinear cell model from measurements.

Table 1 shows how the direction of a persistent sensor error changes the comparison. Each entry is the square root of the mean squared difference between estimated and reference charge, expressed as a percentage of full capacity. Random noise has a standard deviation of 5 milliamperes in current and 5 millivolts in voltage.

| Bias in measured current | Combined estimator | Network alone | Extended Kalman filter |
| --- | --- | --- | --- |
| 0.2 amperes too low | 3.826% | 7.177% | 19.381% |
| 0.2 amperes too high | 2.248% | 10.535% | 12.598% |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the conference manuscript. The links lead to the [publication record](https://doi.org/10.1016/j.ifacol.2023.12.012).

- [E1](https://doi.org/10.1016/j.ifacol.2023.12.012) · File pages 3 to 4, Figure 2, neural network inputs and test data
- [E2](https://doi.org/10.1016/j.ifacol.2023.12.012) · File pages 5 to 6, Figures 5 and 6 and Table 1

## Understanding the Results

### Intuitive Explanation

A clock running a little fast gains time every day. Random variation around the correct speed behaves differently from a steady drift.

### Examples and Counterexamples

Figure 5 illustrates the correction with a positive bias of 0.1 amperes. Time runs horizontally and remaining charge appears vertically. The dashed blue network output fluctuates around the yellow reference. The red combined estimate moves toward the reference from an initial guess of 50% charge and then follows a smoother path.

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

The authors tested their estimator with a specified current bias and fixed levels of sensor noise. The later estimator changes how much weight it gives to voltage. A separate comparison could apply both methods to the same sensor records and track charge error as the cell moves into and out of the flat region of its voltage curve.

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

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1016/j.ifacol.2023.12.012)

### Original Motivation

Adding up the current over time shows how much charge has entered or left a cell. A bias in the same direction at every reading accumulates throughout a trip. The study asks how to track charge when the voltage curve is too flat over much of the operating range to reveal that drift easily.

### Lessons Learned

The pattern of error over time tells me how to combine charge estimates. A persistent bias in the current reading accumulates each time the estimator adds up the flow of charge. A neural network whose charge estimates fluctuate around the true value can provide a reference for correcting that drift. The [charge estimates in Figures 5 and 6](https://doi.org/10.1016/j.ifacol.2023.12.012) help distinguish those patterns.

### What I Would Do Differently Today

I would compare long intervals of steady current with intervals that contain braking and acceleration. At the same sensor bias, I would measure how quickly each interval gives the estimator enough information to recover from an incorrect initial charge.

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

The authors generated charge and voltage records with a cell model. They divided the development data between training and validation and used a separate drive profile, the Orange County Transit Bus Cycle, for testing.

### Reproduction Instructions

Follow the estimated voltage and response factor through Figure 2. Use the positive 0.1 ampere case in Figure 5 to see the initial correction. Then follow each bias through the three panels in Figure 6 and compare methods within the matching column of Table 1.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.1016/j.ifacol.2023.12.012) for learning charge from estimated circuit parameters. Include the sign and size of the current bias with errors from Table 1 and identify the simulated test cycle.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2023onlinelfpestimation`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Two-layer online state-of-charge estimation of lithium-ion battery with current sensor bias correction](https://doi.org/10.1002/er.4557) (2019).
- [State-of-Charge Estimation for Lithium-Ion Batteries Using Neural Networks and EKF](https://doi.org/10.1109/tie.2010.2043035) (2010).
- [An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](https://doi.org/10.1016/j.egyai.2026.100693) (2026).

## Revision History

On December 15, 2026, the guide added the network inputs, the correction over time and a comparison of signed sensor errors. It also explains how to compare voltage weighting on the same sensor records.

This guide was revised on December 14, 2026, using [IFAC-PapersOnLine, 2023](https://doi.org/10.1016/j.ifacol.2023.12.012). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
