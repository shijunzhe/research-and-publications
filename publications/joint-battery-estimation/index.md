# Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation

## Overview

**When an older cell gives an unexpected voltage, should a filter revise charge or health?**

Shida Jiang, Junzhe Shi, Manashita Borah, Scott Moura

Conference paper · 2024 American Control Conference (ACC) · 2024

[Publication record](https://doi.org/10.23919/acc60939.2024.10644628) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:8k81kl-MbHgC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.23919/acc60939.2024.10644628) appears in *2024 American Control Conference (ACC)*. The linked abstract is the source for the reported comparison.

### Author Summary

A battery loses charge during a trip and loses the capacity to hold charge as it ages. The same voltage reading can therefore mean different things at different stages of its life. The study adjusts the relationship between voltage and charge as the battery ages and updates how much confidence the estimator places in each estimate. In simulations, the method improved joint estimates of charge and health compared with two conventional filters.

### Research Questions

How should a joint filter account for aging of the voltage curve? How should it represent uncertainty in the model and measurements?

### Keywords

The study examines how aging and uncertainty in sensor measurements affect joint estimates of battery charge and health.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [State Estimation and Uncertainty Quantification](../../research/estimation.md) |
| Methods | [Extended Kalman filtering](../by-method.md#extended-kalman-filtering) · [Joint state estimation](../by-method.md#joint-state-estimation) |
| Research problems | State of charge estimation · State of health estimation · Covariance estimation |
| Applications | [Battery systems](../by-application.md#battery-systems) |
| Related terms | battery health · open-circuit voltage |

## Historical Context

### State of the Field

The extended Kalman filter already offered a way to combine model predictions and noisy readings by approximating a nonlinear relation near the current estimate.

### Prior Work

[Plett (2004)](https://doi.org/10.1016/j.jpowsour.2004.02.032) described how battery state and parameter estimates can be updated from observations. [Shi and colleagues (2023)](https://doi.org/10.1016/j.ifacol.2023.12.012) studied charge estimation with a biased current sensor. Aging introduces another possible explanation for a voltage residual because the relationship between voltage and charge can itself change.

### Research Gap

An aging cell can move away from a voltage curve calibrated when it was new. A filter that is too confident in its prior estimate may struggle to interpret the difference.

### What Was New at the Time

The study addresses both the aging of the measurement relationship and the filter’s estimate of uncertainty.

## Scientific Contributions

![The filter compares measured and predicted voltage to update its estimates of charge, available capacity and their uncertainty.](figures/decision.svg)

*A filter that accounts for aging and uncertainty can track both the charge left now and the capacity of a full charge.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Update the voltage relationship as the cell ages and treat uncertainty in the model and sensors as part of the estimation problem.

### Methodology

The improved filter adjusts how covariance, the spread and co-movement of estimation errors, is handled. It also chooses settings for process and measurement noise and incorporates age-related shifts in open-circuit voltage, the voltage measured without current flow.

### Key Findings

The authors report improved joint estimation in simulations against conventional extended and unscented Kalman filters. The latter uses representative points to propagate uncertainty through the model.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.23919/acc60939.2024.10644628) · Abstract, aging and covariance modifications
- [E2](https://doi.org/10.23919/acc60939.2024.10644628) · Abstract, simulated filter comparisons

## Understanding the Results

### Intuitive Explanation

A drifting scale can make a constant weight appear to change. Here both the quantity being measured and the relation used to measure it can move.

### Examples and Counterexamples

Given current and voltage history, the filter updates estimates of remaining charge and available capacity. A persistent voltage discrepancy can otherwise be assigned to charge even when the calibration curve has shifted.

### Assumptions

The filter needs a usable description of how open-circuit voltage changes with aging, together with noise assumptions for the measurement process.

### Limitations

When charge and age produce very similar changes in voltage, their effects can be difficult to separate over a short observation window.

### Common Misinterpretations

A small reported covariance expresses the filter’s confidence. Verifying that confidence requires reference errors.

## Research Evolution

### Publication Timeline

- [2024-07-10](https://doi.org/10.23919/acc60939.2024.10644628) · The paper appears in 2024 American Control Conference (ACC).

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Deng and colleagues (2025)](https://doi.org/10.3390/batteries11020049) studied battery health with a model informed by physical relationships. That work offers a comparison for the health component of a joint estimator.

### Independent Validation

The authors compared estimates of charge and health in simulation. The accompanying implementation documents how each filter updates its estimates. An independent study could give the filters the same measurement sequence and compare each estimate with separate reference measurements of stored charge and total capacity.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4402264918)

## Relevance Today

### Enduring Contributions

State estimation also depends on the calibration of the map from the state to the observation.

### What Has Changed

A [2025 study of battery health](https://doi.org/10.3390/batteries11020049) uses physical information to estimate health. In joint estimation that relationship also affects the voltage available to correct the charge estimate, so the two errors need to be read together.

### Practical Applications

An engineer can inspect charge and health estimates side by side when a voltage fit deteriorates as cells age.

### When to Use This Method

Choose joint estimation when charge and health both matter and the trace contains evidence that separates them.

### When Not to Use This Method

With a recent independent capacity measurement, use that information to constrain health before estimating charge from a short trace.

## Broader Connections

### Connections to Other Fields

Calibration of aging sensors raises the same question of whether a change came from the device or from the quantity being measured.

### Connections to My Other Research

The later covariance study separates a general uncertainty problem from the cell-specific shift in voltage. Its battery example appears in Appendix C.5. Read the companion guide to [Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](../covariance-recalibration/README.md).

### Modern Interpretations

A battery diagnostic can preserve the voltage residual alongside both estimates to show when an age correction is doing most of the work.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Conference abstract, joint estimation](https://doi.org/10.23919/acc60939.2024.10644628)

### Original Motivation

A voltage reading that differs from a prediction can reflect an error in the estimate of remaining charge or a change in the cell’s capacity. The [study of joint estimation](https://doi.org/10.23919/acc60939.2024.10644628) asks how a filter can use that reading to update both estimates as the cell ages.

### Lessons Learned

When the measured voltage differs from the prediction, I would look at how much confidence the filter places in its charge and capacity estimates. A filter that treats its capacity estimate as highly reliable can assign most of the correction to charge. The uncertainty attached to each quantity helps explain why two filters can react differently to the same reading.

### What I Would Do Differently Today

I would plot the measured and predicted voltages alongside the corrections to charge and capacity. Each time the gap between the voltages widens, the plot would show which estimate the filter changes most. An independent capacity measurement would help assess that choice.

## Future Directions

### Unresolved Questions

Which modification accounts for most of the improvement as a cell ages?

### Testable Hypotheses

Compare a fixed and an age-adjusted curve under identical covariance settings. The prediction is lower health error in older cells with the adjusted curve. Equal or greater error would challenge it.

### Potential Research Opportunities

A reference dataset could pair periodic capacity measurements with voltage curves at several aging stages.

## Resources

### Code

The authors provide implementations for the battery filter comparison. [Open the project.](https://github.com/Shida-Jiang/EKF_UKF_SOCSOH_estimation)

### Data

The paper compares simulated filters. The project linked below provides the associated implementation.

### Reproduction Instructions

Use the linked implementation to identify the voltage relationship and noise settings. In the published comparisons, keep the simulated cell and starting errors fixed while reading charge and health separately.

Keep the simulated cell and its aging relationship fixed when reading the two filter comparisons. The extended filter uses a local linear approximation. The unscented filter passes representative points through the nonlinear model. Their outputs include both charge and available capacity.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.23919/acc60939.2024.10644628) for age-aware joint charge and health estimation. Use the conference abstract for simulated joint estimation against the conventional filters. For the later conditional result about uncertainty, follow the [recalibration study](../covariance-recalibration/README.md#assumptions).

### BibTeX

The [BibTeX entry](cite.bib) uses the key `jiang2024jointbatteryestimation`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](https://doi.org/10.1016/j.ifacol.2023.12.012) (2023).
- [Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 3. State and parameter estimation](https://doi.org/10.1016/j.jpowsour.2004.02.032) (2004).
- [A Novel Method for Estimating the State of Health of Lithium-Ion Batteries Based on Physics-Informed Neural Network](https://doi.org/10.3390/batteries11020049) (2025).
- [Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](https://doi.org/10.1016/j.automatica.2026.113295) (2026).

## Revision History

On December 15, 2026, the guide clarified how to compare estimates against separate charge and capacity measurements.

This guide was revised on December 14, 2026, using [2024 American Control Conference (ACC), 2024](https://doi.org/10.23919/acc60939.2024.10644628). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
