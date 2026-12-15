# Degradation-Model-Agnostic Energy Throughput Control for EV Range Preservation and Battery Lifetime Extension via Cell-Level Inverters

## Overview

**Why let neighboring battery cells reach different charge levels?**

Shida Jiang, Shengyu Tao, Vincent Molina, Junzhe Shi, Scott Moura

Journal article · IEEE Transactions on Transportation Electrification · 2026 · Early Access

[Publication record](https://doi.org/10.1109/tte.2026.3725087) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:QIV2ME_5wuYC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf)

### Original Abstract

The [journal record](https://doi.org/10.1109/tte.2026.3725087) gives the formal citation. The [author manuscript](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=2) opens with the authors’ summary of the control rules and the reference simulation.

### Author Summary

The first cell to reach its discharge limit can end a trip while other cells still hold energy. The controller lets healthier cells supply more of the load while keeping usable energy available for the trip. In the journal article’s reference simulations, battery life increased by 13.0% for lithium iron phosphate cells and 8.9% for lithium manganese oxide cells. These simulations used health estimates with random errors centered on zero and a standard deviation of two percentage points.

### Research Questions

Can a controller protect the weakest cell while preserving usable energy? Does the answer depend on a particular model of aging?

### Keywords

The controller distributes energy use across cells according to their charge and health.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Cell-level control](../by-method.md#cell-level-control) · [Energy allocation](../by-method.md#energy-allocation) |
| Research problems | Battery lifetime management · Range preservation |
| Applications | [Battery systems](../by-application.md#battery-systems) · [Electric vehicles](../by-application.md#electric-vehicles) · [Energy management](../by-application.md#energy-management) |
| Related terms | cell-level inverters · energy throughput · usable capacity |

## Historical Context

### State of the Field

Cell-level power converters made it possible to choose how much each cell contributes. Earlier work on the same hardware framed the objective in terms of range and battery life.

### Prior Work

[Wang and colleagues (2025)](https://doi.org/10.1016/j.est.2024.115055) considered how to estimate aging while cells are actively balanced. [Jiang and colleagues (2025)](https://doi.org/10.2139/ssrn.5348587) linked control of cell-level inverters to range and battery life. Estimating differences between cells and deciding how to distribute the next unit of charge require different evidence.

### Research Gap

Equal percentages of charge can correspond to different amounts of usable energy when cells have aged at different rates.

### What Was New at the Time

The 2026 formulation separates how cells share wear during charging from how they release usable energy during discharge.

## Scientific Contributions

![The controller assigns more of the load to healthier cells so the pack can deliver more of its stored energy.](figures/decision.svg)

*The controller favors healthier cells during charging and balances their remaining usable charge during driving.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Give healthier cells more work while charging and bring remaining usable capacity into balance while discharging. These targets address wear and available range on different time scales.

### Methodology

Charging and driving call for different allocation rules. While charging, the controller directs more energy through healthier cells. During discharge, it favors the cells with more usable charge above their lower limit. This lets the pack use energy that would otherwise remain in some cells when a weaker cell reached its limit.

### Key Findings

Relative to balancing cells by charge alone, the controller extended simulated pack life by 13.0% for lithium iron phosphate cells and 8.9% for lithium manganese oxide cells. The reference simulation used health estimates with errors centered on zero and a standard deviation of two percentage points.

Table I shows how the assumed aging process affects the benefit of balancing cell health. When the model omits the acceleration of aging late in cell life, the simulated lifetime gains fall to 0.0% for lithium iron phosphate and 1.6% for lithium manganese oxide.

The same table shows what happens when the uncertainty in the health estimates changes. Uncertainty is the standard deviation of the error in health estimates. Lifetime gains use charge balancing as the reference.

| Uncertainty in estimated cell health | Lifetime gain for lithium iron phosphate | Lifetime gain for lithium manganese oxide |
| --- | --- | --- |
| Exact health information | 13.0% | 9.7% |
| 2 percentage points | 13.0% | 8.9% |
| 5 percentage points | 11.5% | 8.7% |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. Page numbers below refer to the [source file](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf) (IEEE author manuscript with repository cover).

- [E1](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=3) · File pages 3 to 6, Control objectives, cell limits and allocation of current
- [E2](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=12) · File pages 12 to 13, Figure 8 and Table I
- [E3](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=13) · File page 13, Table I, reference case and conclusion

## Understanding the Results

### Intuitive Explanation

Two tanks can both be half full while holding different amounts. A trip that ends as soon as either runs dry depends on how the remaining contents are drawn.

### Examples and Counterexamples

Cells with the same percentage charge can have different usable capacities. If a healthier cell can deliver more charge before reaching its limit, the inverter can draw more from it during the trip. Figure 8 follows how the cells age over many such trips. Table I then asks what happens if the rate of aging changes late in life.

### Assumptions

The hardware must allow cell-level control, and the controller needs estimates of individual cell health and charge.

### Limitations

A persistent error that reverses the estimated health ranking can direct extra work to the wrong cell.

### Common Misinterpretations

The controller shares the load using estimates of charge and health. The researchers use the aging models to estimate how those decisions affect battery life.

## Research Evolution

### Publication Timeline

The April 2026 preprint reports a 7% to 38% increase in battery life relative to balancing by charge alone across fourteen simulation settings. The journal article reports the gains for each battery chemistry under the reference conditions.

- [2025](https://doi.org/10.2139/ssrn.5348587) · Jiang and colleagues described how control of individual cells could extend driving range and battery life.
- [2026-04-08](https://arxiv.org/abs/2604.06681v1) · The arXiv title for v1 is “Model-Agnostic Energy Throughput Control for Range and Lifetime Extension of Electric Vehicles via Cell-Level Inverters”.
- [2026](https://doi.org/10.1109/tte.2026.3725087) · IEEE lists the paper in Early Access.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Agilan and colleagues (2026)](https://doi.org/10.1016/j.nxener.2026.101072) reviewed battery management for electric vehicles. Individual cell control is one part of a larger system that also has to estimate the health of the cells.

### Independent Validation

The original simulations estimate battery lifetime separately for each cell chemistry. The review by Agilan and colleagues describes how a battery management system estimates cell health. To test how much the control rule contributes to lifetime, another team could give each controller the same pattern of errors in the health estimates and compare which cells carry the load.

[Sources reviewed on 13 December 2026](evidence.yml) · [Available OpenAlex citation record](https://api.openalex.org/works?filter=cites:W7203675772)

## Relevance Today

### Enduring Contributions

An operating limit and a wear limit can be set by different cells.

### What Has Changed

The [review of battery management systems](https://doi.org/10.1016/j.nxener.2026.101072) places cell control within the wider vehicle system. A pack designer can now compare policies by asking which signals the controller needs at the cell level and which commands the hardware can actually deliver.

### Practical Applications

A pack designer can compare control policies on the same hardware using usable energy and time to the same end-of-life condition.

### When to Use This Method

Choose this strategy when a pack permits different cell commands and cell health varies enough to affect usable energy.

### When Not to Use This Method

For a conventional pack with fixed series connections, first identify the available balancing current and control authority.

## Broader Connections

### Connections to Other Fields

Workload allocation across aging servers faces a similar decision when the least reliable machine can interrupt an entire job.

### Connections to My Other Research

The battery controller and the [controller for multiple fuel cell stacks](../multi-stack-control/README.md#methodology) both distribute power demand among components that can operate independently. The battery controller assigns more work to healthier cells. The fuel cell controller chooses which stacks to run and how much power each supplies.

### Modern Interpretations

A pack has a distribution of health states. Tracking which cell constrains the next trip can reveal opportunities hidden in a pack average.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [IEEE author manuscript with repository cover](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf)

### Original Motivation

Cells in the same battery pack age at different rates. The study asks how much energy each cell should supply when the vehicle can control the cells individually and the driver still needs the available range.

### Lessons Learned

The benefit of moving work between cells depends on how quickly a worn cell ages near the end of its life. I use the comparison in [Table I](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=13) to see why. When the simulation omits the acceleration of aging late in life, balancing cell health adds less time to the life of the pack. Protecting a cell matters most when the next period of heavy use would move it into faster wear.

### What I Would Do Differently Today

I would measure how much usable energy remains in each cell at the end of a trip and follow the same cells into the period of faster aging. These records would connect a decision made during charging to both the next trip and the replacement date.

## Future Directions

### Unresolved Questions

How sensitive is throughput control to a sustained error in the ranking of cell health?

### Testable Hypotheses

Compare equal-charge control and health-aware control under the same biased estimates. The prediction is longer life at equal usable energy. Loss of either advantage would challenge the claim.

### Potential Research Opportunities

A controller could account explicitly for uncertainty when two cells have nearly indistinguishable health estimates.

## Resources

### Code

The authors link the controller implementation and supplementary material. [Open the project.](https://github.com/Shida-Jiang/Model-Agnostic-Control-for-EV-Range-and-Lifetime-Extension)

### Data

The comparison uses a Tesla Model 3 operating profile and aging models for two chemistries. The linked project includes supplementary material.

### Reproduction Instructions

Read the trajectories in Figure 8 and identify the pack and cell retirement rules. In Table I, compare the reference row with the row for exact health information and then the row with a standard deviation of five percentage points. For the effect of aging assumptions, return to the reference row and change the acceleration of aging.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tte.2026.3725087) for the charge and discharge rules. Use [Table I](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=13) for the gain relative to charge balancing and name the chemistry, health estimation error and aging assumption.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `jiang2026cellthroughputcontrol`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Advanced Control of H-Bridge-Based Cell-Level Inverters for Longer Range and Battery Life in Electric Vehicles](https://doi.org/10.2139/ssrn.5348587) (2025).
- [Battery aging estimation algorithm with active balancing control in battery system](https://doi.org/10.1016/j.est.2024.115055) (2025).
- [Battery management systems for electric vehicle: Technologies, challenges, and future research directions](https://doi.org/10.1016/j.nxener.2026.101072) (2026).

## Revision History

On December 15, 2026, the guide added the effect of health estimation errors and accelerated aging on the lifetime comparison. It also explains the role of health estimates in a comparison of cell controllers.

This guide was revised on December 15, 2026, using [Journal abstract, IEEE Transactions on Transportation Electrification (2026)](https://doi.org/10.1109/tte.2026.3725087). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
