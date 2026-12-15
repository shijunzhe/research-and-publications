# Relax, Estimate, and Track: a Simple Battery State-of-charge and State-of-health Estimation Method

## Overview

**What can a short pause during charging reveal about battery health?**

Shida Jiang, Junzhe Shi, Scott Moura

Preprint · arXiv · 2024

[Publication record](https://arxiv.org/abs/2408.01127) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:5nxA0vEk-isC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://arxiv.org/pdf/2408.01127v3)

### Original Abstract

The [original abstract](https://arxiv.org/abs/2408.01127v3) describes the measurement pause. The [full text](https://arxiv.org/html/2408.01127v3) gives the analysis and experimental comparison.

### Author Summary

A brief pause during charging can reveal both how much charge a battery holds now and how much it can hold when full. The method estimates charge and health from the way voltage settles after the current stops. When charging resumes, the estimate at the end of the pause gives the system a fresh starting point for tracking charge.

Across six batteries tested at different charging rates and temperatures, the [preprint](https://arxiv.org/html/2408.01127v3#S5) reports root mean square errors of about 1.5% for charge and 3% for health. This measure gives larger errors more weight by squaring the errors, averaging them and taking the square root.

### Research Questions

What can the relaxation curve reveal about health and charge? How can charge be tracked after the observation window ends?

### Keywords

The method uses the change in voltage during a charging pause to estimate both charge and health before tracking resumes.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [State Estimation and Uncertainty Quantification](../../research/estimation.md) |
| Methods | [Voltage relaxation analysis](../by-method.md#voltage-relaxation-analysis) · [Joint state estimation](../by-method.md#joint-state-estimation) · [Current integration](../by-method.md#current-integration) |
| Research problems | State of charge estimation · State of health estimation |
| Applications | [Battery systems](../by-application.md#battery-systems) |
| Related terms | battery tracking |

## Historical Context

### State of the Field

Continuous joint estimators combined current and voltage to update charge and capacity. The quality of those updates depends on the information supplied by normal operation.

### Prior Work

[Plett (2004)](https://doi.org/10.1016/j.jpowsour.2004.02.032) described how a filter updates battery estimates as measurements arrive. [Jiang and colleagues (2024)](https://doi.org/10.23919/acc60939.2024.10644628) studied joint charge and health estimation when the measurement relationship changes. A pause in charging offers a different source of information. The way voltage settles carries evidence that can initialize subsequent tracking.

### Research Gap

Voltage under load includes effects of current and internal dynamics. A short controlled pause changes what can be learned from the reading.

### What Was New at the Time

The pause creates an observation window that can anchor both charge and health before ordinary tracking resumes.

## Scientific Contributions

![The estimator uses a pause in charging to estimate charge and health, then tracks charge as current resumes.](figures/decision.svg)

*A pause in current gives the estimator a reference for tracking charge when current starts flowing again.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Use a deliberately informative observation window to anchor the estimates. Between those windows, track the rapidly changing charge while treating health as slowly varying.

### Methodology

The method uses voltage relaxation during a few minutes at zero current to estimate open-circuit voltage and its rate of change. Two relationships constrain charge and health. An iterative solution supplies an anchor for subsequent charge tracking.

The experimental comparison uses a reference curve relating resting voltage to charge. For each test cell, the default curve comes from the other cells. A separate row in Table 1 shows what changes when that curve comes from the test cell itself.

### Key Findings

Across six batteries tested at different charging rates and temperatures, the preprint reports root mean square errors of about 3% for health and 1.5% for charge. The metric gives larger deviations more weight by squaring them before averaging.

At 25 degrees Celsius the default estimate of battery health had its smallest error at the slowest of the reported rates. Charge error peaked at the middle rate. A charger designer can read the two results separately when choosing a rate.

Table 1 gives root mean square errors for the default experimental setting. The charge estimate describes the fraction of usable charge remaining. The health estimate describes the capacity the cell retains relative to its original capacity. A rate of 1C means a current that would transfer the nominal capacity in an hour.

| Charging rate at 25 degrees Celsius | Charge error | Health error |
| --- | --- | --- |
| 0.2C | 1.24% | 1.83% |
| 0.5C | 1.65% | 2.50% |
| 1C | 1.46% | 4.24% |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/html/2408.01127v3) · Sections 2 to 4 and Appendix A
- [E2](https://arxiv.org/html/2408.01127v3) · Section 5 and abstract, experimental results

Page numbers below refer to the [source file](https://arxiv.org/pdf/2408.01127v3) (arXiv preprint v3).

- [E3](https://arxiv.org/pdf/2408.01127v3#page=26) · File pages 26 to 27, Experimental inputs for the error analysis
- [E4](https://arxiv.org/pdf/2408.01127v3#page=27) · File page 27, Table 1, experimental data, default row

## Understanding the Results

### Intuitive Explanation

A resting measurement is like checking a scale after the load has stopped moving. The way the reading settles also carries information.

### Examples and Counterexamples

At a charging rate of 1C, the voltage during a pause helps estimate both the fraction of charge remaining and the capacity that fraction represents. The default experimental row gives a 1.46% charge error alongside a 4.24% health error. A range display and a decision to replace a cell place different demands on those estimates.

### Assumptions

The derivation treats health as constant over a cycle and uses a constant-temperature relationship. The charging process must allow a controlled pause.

### Limitations

A short rest leaves residual relaxation. Estimating the resting voltage from that transient introduces uncertainty.

### Common Misinterpretations

The pause supplies a new estimate of charge. The current measurements after the pause determine how that estimate changes over time.

## Research Evolution

### Publication Timeline

- [2024-08-02](https://arxiv.org/abs/2408.01127v1) · The authors posted the first arXiv version.
- [2024-09-29](https://arxiv.org/abs/2408.01127v2) · The authors posted arXiv v2.
- [2025-06-06](https://arxiv.org/abs/2408.01127v3) · The authors posted arXiv v3.

The [2025 listing on the Social Science Research Network (SSRN)](https://doi.org/10.2139/ssrn.5295539) has the same title and authors. This guide follows the third arXiv version and counts the work once.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The third preprint version dates to June 2025. The [subsequent information-based estimator](../fisher-information-lfp/README.md) studies a different way to weigh voltage evidence.

### Independent Validation

The authors followed charge estimates for six batteries at different charging rates and temperatures. Another laboratory could match the temperature, charging rate and length of the pause, then compare errors at the same times after current resumes. This would distinguish the quality of the initial estimate from the accuracy of subsequent tracking.

[Sources reviewed on 13 December 2026](evidence.yml)

## Relevance Today

### Enduring Contributions

The measurement schedule is part of the estimator design.

### What Has Changed

The [2026 information-based estimator](https://doi.org/10.1016/j.egyai.2026.100693) asks how heavily to weight a voltage measurement during operation. The relaxation method highlights a complementary design choice. The charging schedule can create a period in which the voltage is especially useful.

### Practical Applications

A charging operator can consider the method when a brief pause is compatible with the service schedule and a fresh capacity estimate is valuable.

### When to Use This Method

Use a scheduled pause when a few minutes of interrupted charging have an acceptable service cost.

### When Not to Use This Method

For a system under continuous load, consider a joint estimator that operates throughout discharge. Check whether the available measurements let it distinguish changes in charge from changes in capacity.

## Broader Connections

### Connections to Other Fields

A sensor that periodically returns to a known reference position can similarly refresh a drifting estimate between observations.

### Connections to My Other Research

The joint filter paper works with continuous updates and an age-dependent voltage relation. This paper changes the measurement schedule to obtain a different source of information. Read the companion guide to [Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](../joint-battery-estimation/README.md).

### Modern Interpretations

A vehicle and a charger could coordinate a measurement pause with an existing break in service, changing the practical cost of collecting evidence.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [arXiv preprint v3](https://arxiv.org/pdf/2408.01127v3)

### Original Motivation

Tracking current over time requires a starting estimate of charge. A charger that can interrupt the current for a few minutes has another source of information. The study asks whether the voltage during that pause can supply a starting estimate that also accounts for the cell’s health.

### Lessons Learned

The value of a charging pause depends on what happens after current resumes. The [voltage measured during a pause](https://arxiv.org/html/2408.01127v3) supplies a new estimate. Subsequent current measurements let the charger track how much charge the cell has gained since that estimate. I would use the time it takes the tracking error to reach a chosen tolerance to decide when another pause is worth the interruption.

### What I Would Do Differently Today

For a charger with a fixed allowance for interruptions, I would compare schedules that divide the same total rest time into pauses of different lengths. Measuring charge error just after each pause and just before the next would show how the benefit of a more precise starting value compares with the benefit of refreshing it more often.

## Future Directions

### Unresolved Questions

How much of the initial gain persists between pauses?

### Testable Hypotheses

Compare equal total rest time split across different schedules on the same duty cycle. Lower peak charge error with more frequent anchors supports the prediction. A tie or increase would challenge it.

### Potential Research Opportunities

A charging scheduler could place pauses where the expected information is greatest and the service cost is lowest.

## Resources

### Code

The authors share [code and battery data through Berkeley Box](https://berkeley.box.com/s/jz1w6po2iqzzfy7irxd9ok47ku3tr86j). Start with the readme in the shared folder and the [third preprint version](https://arxiv.org/html/2408.01127v3) to match the estimation and tracking stages.

### Data

The [shared folder](https://berkeley.box.com/s/jz1w6po2iqzzfy7irxd9ok47ku3tr86j) contains the data and a readme. In [Section 5](https://arxiv.org/html/2408.01127v3#S5), the authors report results on six batteries charged at different rates and temperatures. Match those conditions to the record of the charging pause before comparing errors.

### Reproduction Instructions

Read Sections 3.1 and 3.2 for the voltage estimates and Section 4 for sensitivity and convergence. Match the charging rate and temperature in Section 5 to the reported errors. Appendix A gives an example of subsequent tracking.

In [Table 1](https://arxiv.org/pdf/2408.01127v3#page=27), start in the experimental block and read across the default row. Each rate has a charge column and a health column. The following rows change the information supplied to the estimator.

## Citation

### When to Cite

Cite the [preprint](https://arxiv.org/abs/2408.01127) for relaxation-based estimation and subsequent charge tracking. Sections 3 to 5 of version 3 connect the relaxation window to the estimates and the test conditions. State the charging rate and temperature when using a particular result. The [version used in this guide](https://arxiv.org/html/2408.01127v3) gives the relevant details.

Use the [experimental block of Table 1](https://arxiv.org/pdf/2408.01127v3#page=27) for results by charging rate at 25 degrees Celsius.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `jiang2024relaxestimatetrack`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](https://doi.org/10.23919/acc60939.2024.10644628) (2024).
- [Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 3. State and parameter estimation](https://doi.org/10.1016/j.jpowsour.2004.02.032) (2004).
- [An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](https://doi.org/10.1016/j.egyai.2026.100693) (2026).

## Revision History

On December 15, 2026, the guide added the rate-specific experimental errors for charge and health. It also explains how to compare tracking errors after charging resumes.

This guide was revised on December 14, 2026, using [arXiv 2408.01127v3](https://arxiv.org/html/2408.01127v3). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
