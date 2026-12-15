# Nonlinear Fractional Dynamics Integrated Physics-Informed Neural Network Model for LiFePO4 Batteries in Electric Vehicles

## Overview

**What information about past current should a battery voltage model remember?**

Manashita Borah, Shida Jiang, Junzhe Shi, Scott Moura

Conference paper · 2024 American Control Conference (ACC) · 2024

[Publication record](https://doi.org/10.23919/acc60939.2024.10644590) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:MXK_kJrjxJIC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.23919/acc60939.2024.10644590) appears in *2024 American Control Conference (ACC)*. The linked abstract is the source for the reported comparison.

### Author Summary

A battery’s voltage depends on its recent current history as well as the load it carries now. The physical model tracks the effects of past current. A neural network learns to predict the part of the voltage response that the physical model leaves unexplained. In the reported tests on lithium iron phosphate cells, the combined model predicted voltage more accurately and required less computation than the models used for comparison.

### Research Questions

What part of the voltage response follows from diffusion? What can a network learn from the remaining discrepancy?

### Keywords

The neural network uses the internal states of a physical model to predict how battery voltage changes under load.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Machine Learning and Deep Learning](../../research/machine-learning.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Physics-informed neural networks](../by-method.md#physics-informed-neural-networks) · [Fractional-order modeling](../by-method.md#fractional-order-modeling) |
| Research problems | Terminal voltage prediction · Nonlinear system modeling |
| Applications | [Battery systems](../by-application.md#battery-systems) · [Electric vehicles](../by-application.md#electric-vehicles) |
| Related terms | fractional dynamics · battery modeling · physics-informed learning |

## Historical Context

### State of the Field

Lithium iron phosphate estimation already faced a weak connection between charge and voltage over much of the operating range. A forward model has to capture small variations in that voltage accurately.

### Prior Work

[Plett (2004)](https://doi.org/10.1016/j.jpowsour.2004.02.032) developed battery filtering methods that use a model to connect internal states with measurable voltage. [Hu and colleagues (2022)](https://doi.org/10.1016/j.energy.2022.123404) applied deep learning to charge estimation. The forward question runs in the opposite direction. Given a current history and a state, what voltage should the cell produce?

### Research Gap

A simple model can miss gradual effects of lithium diffusion. A network trained only on measured inputs has to infer those effects from data.

### What Was New at the Time

The model exposes physically meaningful internal states to a network learning the remaining voltage response.

## Scientific Contributions

![The physical model summarizes how past loads affect the battery. A learned model uses that history to predict terminal voltage.](figures/decision.svg)

*A model that keeps a record of past current can use that history to predict the voltage at the battery terminals.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Represent long memory through fractional dynamics, where past changes continue to influence the current response with weights that vary over time.

### Methodology

The physical model uses parameters that change with charge level. Its internal states guide a neural network that learns behavior omitted from the physical description. The combined output is terminal voltage.

### Key Findings

The conference paper reports better voltage prediction accuracy and lower computational cost than the comparison models in its experimental validation.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.23919/acc60939.2024.10644590) · Abstract, fractional dynamics and neural network
- [E2](https://doi.org/10.23919/acc60939.2024.10644590) · Abstract, experimental terminal voltage comparison

## Understanding the Results

### Intuitive Explanation

Two cells can draw the same current now after very different recent loads. Their internal concentration profiles can still differ.

### Examples and Counterexamples

Feed a current history into the model to obtain a predicted terminal voltage. Two histories ending at the same current can produce different voltages as the cell recovers from earlier loads.

### Assumptions

The physical parameters and learning examples must cover the charge levels and current histories of interest.

### Limitations

Errors in a physical state used as an input can carry into the learned correction.

### Common Misinterpretations

Accurate voltage prediction is a forward modeling result. Recovering charge from voltage also depends on whether different charge states produce distinguishable signals.

## Research Evolution

### Publication Timeline

- [2024-07-10](https://doi.org/10.23919/acc60939.2024.10644590) · The paper appears in 2024 American Control Conference (ACC).

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Yu and colleagues (2026)](https://doi.org/10.1016/j.rser.2026.117226) surveyed how physical knowledge can enter neural models of batteries. The forward voltage model illustrates the choice of which internal quantities to expose to the learned part of a predictor.

### Independent Validation

The authors compared the predicted terminal voltage with a measured voltage record. Another team could give each model the same load history and compare the voltage errors immediately after a change in current and later in the cycle. Measuring computation time on the same equipment would show the cost of tracking the earlier loads.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4402264153)

## Relevance Today

### Enduring Contributions

The input history determines which physical states a prediction needs to remember.

### What Has Changed

A [review of physics-informed neural networks](https://doi.org/10.1016/j.rser.2026.117226) connects physically constrained models with the estimation of battery states. A reader can trace which part of a voltage prediction comes from a physical relationship and which part the network learns from residuals.

### Practical Applications

A battery modeler can compare voltage residuals after load transitions and during gradual recovery to identify where memory helps.

### When to Use This Method

Use the hybrid model for dynamic loads when a simple model leaves a systematic error related to previous current.

### When Not to Use This Method

For an application that needs only a steady operating point, compare a simpler calibrated model before paying for a history-dependent prediction.

## Broader Connections

### Connections to Other Fields

Thermal systems also remember past inputs through diffusion. The relevant time scales depend on geometry and material properties.

### Connections to My Other Research

The online estimator uses measured behavior to recover charge. This model starts from the operating history and predicts the voltage an estimator would observe. Read the companion guide to [Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](../online-lfp-estimation/README.md).

### Modern Interpretations

The residual after a load transition can reveal missing physical memory even when average voltage error over a long trip is small.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Conference abstract, voltage prediction](https://doi.org/10.23919/acc60939.2024.10644590)

### Original Motivation

A lithium iron phosphate cell can show little change in voltage across a wide range of charge levels. The study asks how to preserve the effects of past loads in a model that can still predict the small voltage changes a vehicle measures during operation.

### Lessons Learned

I would examine the voltage just after a change in current to see how much of the load history the model retains. Two cells carrying the same current can be recovering from different earlier loads. The [combined model](https://doi.org/10.23919/acc60939.2024.10644590) gives a neural network the physical model’s description of those histories. This lets the network distinguish conditions that look alike in the latest reading.

### What I Would Do Differently Today

To see how long an earlier load affects voltage, I would compare load sequences that end at the same current and charge level. Following the measured and predicted voltages as they settle would show how long the earlier loads remain useful for prediction.

## Future Directions

### Unresolved Questions

Does supplying physical states improve prediction specifically after rapid load changes?

### Testable Hypotheses

Compare equal-sized networks with and without the physical state inputs on matched transitions. Lower voltage error after a step would support the prediction. Equal or higher error would challenge it.

### Potential Research Opportunities

A library of paired current histories could reveal which physical states transfer across temperatures and cells.

## Resources

### Code

The [conference record](https://doi.org/10.23919/acc60939.2024.10644590) describes the battery model and the voltage comparison. The implementation requires the state-dependent parameters and a history of the current applied to the cell.

### Data

The conference abstract describes experimental validation of terminal-voltage predictions against existing modeling approaches.

### Reproduction Instructions

Identify the state-dependent parameters and the physical states supplied to the network. Compare the voltage error and computation reported for the same experimental current history.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.23919/acc60939.2024.10644590) for state-dependent fractional battery dynamics in voltage prediction. The conference abstract reports terminal voltage prediction and computation cost for the experimental comparison. Charge inference would require a separate evaluation.

For quantitative comparisons, keep the measured voltage trace, error definition and computing environment together. The [conference abstract](https://doi.org/10.23919/acc60939.2024.10644590) supports the direction of the comparison.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `borah2024fractionalbatterymodel`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Deep learning enabled state-of-charge estimation of LiFePO4 batteries: A systematic validation on state-of-the-art charging protocols](https://doi.org/10.1016/j.energy.2022.123404) (2022).
- [Extended Kalman filtering for battery management systems of LiPB-based HEV battery packs: Part 3. State and parameter estimation](https://doi.org/10.1016/j.jpowsour.2004.02.032) (2004).
- [Physics-informed neural networks for battery modeling and state estimation: A methodological review](https://doi.org/10.1016/j.rser.2026.117226) (2026).
- [Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](https://doi.org/10.1016/j.ifacol.2023.12.012) (2023).

## Revision History

On December 15, 2026, the guide clarified how a separate test could measure voltage error after the load changes.

This guide was revised on December 14, 2026, using [2024 American Control Conference (ACC), 2024](https://doi.org/10.23919/acc60939.2024.10644590). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
