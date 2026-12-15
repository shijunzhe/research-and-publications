# Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration

## Overview

**Why can a filter get closer to the right answer yet become too confident?**

Shida Jiang, Junzhe Shi, Scott Moura

Journal article · Automatica · 2026

[Publication record](https://doi.org/10.1016/j.automatica.2026.113295) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:9ZlFYXVOiuMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2407.05717v13) introduces the covariance problem. The theorem and figure numbers below refer to the [thirteenth version](https://arxiv.org/html/2407.05717v13).

### Author Summary

A filter can use a new sensor reading to improve a prediction and still become too confident in the result. When the relationship between the quantity and a sensor reading is curved, the same measurement can carry different information before and after the correction. The paper shows how to update the uncertainty at the corrected estimate while keeping the original rule for applying the measurement.

The key theoretical result concerns covariance, which describes the size of estimation errors and how they vary together. Under the assumptions of [Theorem 1](https://arxiv.org/html/2407.05717v13#Thmthm1), the conventional estimate of uncertainty is no greater than the actual uncertainty on average in every direction. Under the separate assumptions of [Theorem 2](https://arxiv.org/html/2407.05717v13#Thmthm2), the recalibrated estimate is unbiased. The study also reports more accurate estimates of both the quantity and its uncertainty across four filter variants and five simulated applications.

### Research Questions

Under what assumptions is reported uncertainty too small? When does a second local approximation remove the bias?

### Keywords

Search terms include nonlinear Kalman filters, covariance estimation, measurement updates and uncertainty calibration.

## Historical Context

### State of the Field

The linear Kalman filter gave estimation problems a way to update a state and its uncertainty together. Nonlinear filters approximate the relation between states and measurements, which makes the location of that approximation important.

### Prior Work

[Kalman (1960)](https://doi.org/10.1115/1.3662552) derived a recursive estimator for linear systems. There, the effect of a measurement on uncertainty can be described by a linear map. [Anderson (2007)](https://doi.org/10.1111/j.1600-0870.2006.00216.x) developed adaptive covariance inflation for ensemble filters, which adjusts the spread of a collection of possible states. Recalibration takes a different route through the geometry of a nonlinear measurement. It evaluates measurement statistics again near the updated state while retaining the gain used for the estimate.

### Research Gap

A filter may evaluate the effect of a measurement near the predicted state and retain that description after the state has moved. Its reported spread can then be too small.

### What Was New at the Time

The analysis puts a mathematical condition on overconfidence and separates the covariance calculation from the state correction.

## Scientific Contributions

![Predicted state and reading. Revisit uncertainty after correction. Update the spread for the next reading.](figures/decision.svg)

*After a measurement moves the state estimate, the filter revisits its uncertainty before it processes the next reading.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

The method keeps the gain used to correct the state and evaluates the measurement statistics again around the corrected state. Covariance describes the spread of the errors and how different error components move together.

### Methodology

The filter predicts a state, compares an observation with its expected value and applies a correction weighted by the gain. It then updates the covariance using the new local measurement statistics and the original gain. The proposed safeguard can withdraw an update if the recalibrated uncertainty increases under the paper’s criterion.

A measurement innovation is the gap between the observation and its prediction. The gain translates that gap into a state correction. A positive definite innovation covariance assigns positive variance to every nonzero direction. Equation (16) requires that the expected estimated prior uncertainty be no larger than the actual prior uncertainty in every direction.

### Key Findings

Under the moment conditions in equation (15), a positive definite measurement innovation covariance and the prior bound in equation (16), Theorem 1 shows that the conventional estimate is at most the actual covariance on average in the positive semidefinite ordering. This means the discrepancy is nonnegative in every projected direction. Theorem 2 gives an unbiased recalibrated estimate under equations (15) and (24), independence of the two pairs of approximations and an unbiased prior covariance estimate. Across four filter variants and five simulated applications, the study reports improved accuracy of both the state and its covariance. Section 3.4 reports typical computation time increases of 10% to 90%.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/html/2407.05717v13) · Section 2.3 and Appendix B
- [E2](https://arxiv.org/html/2407.05717v13) · Theorems 1 and 2, equations (15) to (17) and (23) to (25), Sections 3.1 to 3.4
- [E3](https://arxiv.org/html/2407.05717v13) · Sections 3.1 to 3.4 and Figure 13

## Understanding the Results

### Intuitive Explanation

A distance sensor on a curved path can give a precise reading where distance changes quickly. After a large correction the path may turn almost sideways to the sensor. The same instrument then says less about progress along the path.

Imagine measuring the position of a swinging pendulum. The same change in angle can move the observed point by different distances at different angles. After the filter revises the angle, it can use the new position to assess how much uncertainty that measurement leaves.

### Examples and Counterexamples

For a pendulum, an angle estimate and an observed position enter the update. The output includes both the revised angle and its uncertainty. In a linear measurement model, the slope stays the same when the filter moves from the predicted state to the corrected state.

### Assumptions

The independence assumption in Theorem 2 concerns the approximations before and after correction. A specific implementation needs a reason to expect that relationship. The simulation comparison uses four filter variants and five systems.

### Limitations

The recalibration proof requires independence between the two pairs of approximations. Using the same state estimate for both can introduce dependence. The extra calculation also consumes time in a control loop.

### Common Misinterpretations

An expectation over measurement sequences can be unbiased even when the reported uncertainty in an individual step is too small. A state error measures distance from truth, while covariance describes a distribution of errors.

## Research Evolution

### Publication Timeline

The mathematical references below use arXiv version 13. The full history records each revision.

- [2024-07-08](https://arxiv.org/abs/2407.05717v1) · The first preprint appeared as “A New Framework for Nonlinear Kalman Filters”.
- [2026-09-22](https://openalex.org/W4400481092) · OpenAlex gives this date for the journal record.
- [2026-12](https://doi.org/10.1016/j.automatica.2026.113295) · The paper appears in Automatica.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Kuang and Lin (2026)](https://arxiv.org/abs/2601.22307) studied how the mean and spread of a Gaussian distribution change as it passes through a residual network. That work shares the problem of describing uncertainty after a nonlinear transformation.

### Independent Validation

The paper derives the covariance bound under assumptions about the averages and variability of the errors. Its simulations compare filters against known states. An independent comparison would use those same assumptions and check how closely each filter’s reported uncertainty tracks its actual errors.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4400481092)

## Relevance Today

### Enduring Contributions

The confidence attached to a state is itself an input to the next decision.

### What Has Changed

The [2026 work on Gaussian moments in residual networks](https://doi.org/10.48550/arxiv.2601.22307) asks how to carry uncertainty through a nonlinear transformation. The filtering problem adds an observation that changes the location at which the transformation is evaluated. This makes the distinction between moving the estimate and updating its uncertainty particularly useful.

### Practical Applications

A navigation engineer can inspect how the estimated spread changes after a large correction. Compare the conventional and modified versions of the same filter at the same measurement noise.

### When to Use This Method

Use recalibration when the local measurement relation changes appreciably across a correction and the computing budget allows another evaluation.

### When Not to Use This Method

For a linear observation with constant measurement statistics, start with the standard update. When a sensor has a systematic bias, model that bias before interpreting uncertainty.

## Broader Connections

### Connections to Other Fields

A nonlinear calibration curve in metrology raises a similar question about which slope converts a sensor error into uncertainty about the quantity of interest.

### Connections to My Other Research

The earlier battery study identified practical difficulties in a joint charge and health filter. Appendix C.5 puts a battery example beside tracking, terrain navigation, a generator and a pendulum, making the shared estimation question visible. Read the companion guide to [Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](../joint-battery-estimation/README.md).

### Modern Interpretations

An estimator that feeds another decision system communicates both a state and a degree of trust. The second output can alter later decisions even when the first changes little.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Theorems 1 and 2, uncertainty after correction](https://arxiv.org/html/2407.05717v13)

### Original Motivation

A filter uses the uncertainty left after one correction to decide how much to trust the next reading. In a nonlinear system, the measurement can move the estimate to a part of the curve where the uncertainty calculation should change. The paper asks when reusing the earlier calculation makes the filter overconfident.

### Lessons Learned

The accuracy of a correction and the accuracy of the confidence attached to it are separate questions. An estimate can move closer to the true value while the filter understates the error that remains. The next reading may then receive too little weight. The recalculation gives an unbiased result when the prior uncertainty estimate is unbiased, the two pairs of approximations are independent and the measurement statistics satisfy equations (15) and (24).

### What I Would Do Differently Today

For a system that must respond before the next sensor reading, the choice of filter should account for the time available for each update. A comparison at the same noise level could show the error in the estimate, how closely the reported uncertainty tracks the observed errors and the time each correction takes. An engineer could then choose a method that meets the deadline and gives later measurements appropriate weight.

## Future Directions

### Unresolved Questions

When do the two local approximations become too dependent for the unbiasedness result to predict actual behavior?

### Testable Hypotheses

Compare the conventional and recalibrated filters at fixed noise over increasingly curved measurement maps. The prediction is a smaller gap between empirical and reported error variance. A persistent equal or larger gap would challenge it.

### Potential Research Opportunities

A benchmark could separate uncertainty calibration from point accuracy and report both against the time available for a decision.

## Resources

### Code

The authors provide the filter implementations and supporting material. [Open the project.](https://github.com/Shida-Jiang/A-new-framework-for-nonlinear-Kalman-filters)

### Data

Appendix C specifies the five simulated systems and their noise assumptions. Figures 3 through 13 report accuracy, convergence and timing.

### Reproduction Instructions

Start with equations (15) to (17) and (23) to (25). Use Appendix B to match a filter implementation to its conventional counterpart. Select a single system from Appendix C and follow the noise level through Sections 3.1, 3.2 and 3.4. Figure 8 isolates the withdrawal step for the pendulum.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.automatica.2026.113295) for the conditional covariance results and their five simulation settings. Use Theorems 1 and 2 in version 13 for the matrix ordering in expectation and the conditions for unbiased recalibration. Sections 3.1 to 3.4 report the numerical comparisons. The [version used in this guide](https://arxiv.org/html/2407.05717v13) gives the relevant details.

The [first theorem](https://arxiv.org/html/2407.05717v13#Thmthm1) bounds the conventional estimate on average. The [second theorem](https://arxiv.org/html/2407.05717v13#Thmthm2) states the conditions for unbiased recalibration. Cite the numerical section separately for the cost of applying the method.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `jiang2026covariancerecalibration`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [A New Approach to Linear Filtering and Prediction Problems](https://doi.org/10.1115/1.3662552) (1960).
- [An adaptive covariance inflation error correction algorithm for ensemble filters](https://doi.org/10.1111/j.1600-0870.2006.00216.x) (2007).
- [Exact Gaussian Moment Matching for Residual Networks: a Second-Order Method](https://arxiv.org/abs/2601.22307) (2026).
- [Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](https://doi.org/10.23919/acc60939.2024.10644628) (2024).

## Revision History

This guide was revised on December 14, 2026, using [arXiv 2407.05717v13](https://arxiv.org/html/2407.05717v13). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
