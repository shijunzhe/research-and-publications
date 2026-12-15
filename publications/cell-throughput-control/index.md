# Degradation-Model-Agnostic Energy Throughput Control for EV Range Preservation and Battery Lifetime Extension via Cell-Level Inverters

## Overview

**Why let neighboring battery cells reach different charge levels?**

Shida Jiang, Shengyu Tao, Vincent Molina, Junzhe Shi, Scott Moura

Journal article · IEEE Transactions on Transportation Electrification · 2026 · Early Access

[Publication record](https://doi.org/10.1109/tte.2026.3725087) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:QIV2ME_5wuYC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [journal record](https://doi.org/10.1109/tte.2026.3725087) and the [preprint abstract](https://arxiv.org/abs/2604.06681v1) use different titles. The reference case below follows the journal abstract. The preprint gives a range across parameter settings. The [indexed journal abstract](https://openalex.org/W7203675772) records the reference noise assumption.

### Author Summary

The first cell to reach its discharge limit can end a trip while other cells still hold energy. The controller lets healthier cells supply more of the load while keeping usable energy available for the trip. In the journal article’s reference simulations, battery life increased by 13.0% for lithium iron phosphate cells and 8.9% for lithium manganese oxide cells. These simulations used health estimates with random errors centered on zero and a standard deviation of two percentage points.

### Research Questions

Can a controller protect the weakest cell while preserving usable energy? Does the answer depend on a particular model of aging?

### Keywords

Search terms include cell-level inverters, battery lifetime, energy throughput and usable capacity.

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

![Cell health and charge. Route more work to healthier cells. Preserve usable discharge energy.](figures/decision.svg)

*Routing more work through healthier cells can help a pack deliver more energy before a cell reaches its limit.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Give healthier cells more work while charging and bring remaining usable capacity into balance while discharging. These targets address wear and available range on different time scales.

### Methodology

A cell-level inverter controls how individual cells contribute to pack output. The controller uses estimates of charge and health to route energy subject to cell limits. The authors evaluated the rule with two different mathematical descriptions of aging and a vehicle charge and discharge profile.

### Key Findings

In the reference simulations, health estimates had zero-mean noise with a standard deviation of two percentage points. The reported lifetime gains were 13.0% for lithium iron phosphate and 8.9% for lithium manganese oxide.

| Conditions and outcomes in the [journal reference simulations](https://doi.org/10.1109/tte.2026.3725087) | Reported value |
| --- | --- |
| Mean error in the health estimates | Zero |
| Standard deviation of that error | 2 percentage points |
| Battery life for lithium iron phosphate cells | 13.0% longer |
| Battery life for lithium manganese oxide cells | 8.9% longer |
| Usable energy | Maintained |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1109/tte.2026.3725087) · Abstract, charging and discharging rules
- [E2](https://doi.org/10.1109/tte.2026.3725087) · Abstract, reference case with health estimation noise
- [E3](https://arxiv.org/abs/2604.06681v1) · Abstract and the long-term aging comparison

## Understanding the Results

### Intuitive Explanation

Two tanks can both be half full while holding different amounts. A trip that ends as soon as either runs dry depends on how the remaining contents are drawn.

### Examples and Counterexamples

A cell-level inverter can assign more of the load to the healthier of two cells. In a fixed series connection, the same current flows through both cells.

### Assumptions

The hardware must allow cell-level control, and the controller needs estimates of individual cell health and charge.

### Limitations

A persistent error that reverses the estimated health ranking can direct extra work to the wrong cell.

### Common Misinterpretations

The controller shares the load using estimates of charge and health. The researchers use the aging models to estimate how those decisions affect battery life.

## Research Evolution

### Publication Timeline

The preprint reports a 7% to 38% lifetime improvement against charge-only balancing across fourteen settings. The journal abstract reports the chemistry-specific reference case. These summaries describe different comparisons.

- [2026-04-08](https://arxiv.org/abs/2604.06681v1) · The arXiv title for v1 is “Model-Agnostic Energy Throughput Control for Range and Lifetime Extension of Electric Vehicles via Cell-Level Inverters”.
- [2026](https://doi.org/10.1109/tte.2026.3725087) · IEEE lists the paper in Early Access.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Agilan and colleagues (2026)](https://doi.org/10.1016/j.nxener.2026.101072) reviewed battery management for electric vehicles. Individual cell control is one part of a larger system that also has to estimate the health of the cells.

### Independent Validation

The journal article reports lifetime gains for each chemistry in its reference simulations. Agilan and colleagues describe how battery management systems estimate cell health. A comparison across controllers needs the same distribution of errors in those estimates, since the errors can change which cells carry the load.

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

The earlier working paper documents the hardware question. The journal article supplies the controller description and chemistry-specific comparisons used here. Read the companion guide to [Advanced Control of H-Bridge-Based Cell-Level Inverters for Longer Range and Battery Life in Electric Vehicles](../inverter-working-paper/README.md).

### Modern Interpretations

A pack has a distribution of health states. Tracking which cell constrains the next trip can reveal opportunities hidden in a pack average.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, reference simulations](https://doi.org/10.1109/tte.2026.3725087)

### Original Motivation

Cells in the same battery pack age at different rates. The study asks how much energy each cell should supply when the vehicle can control the cells individually and the driver still needs the available range.

### Lessons Learned

The cell that limits today’s trip may differ from the cell that will wear out first. Remaining charge determines how much a cell can supply now. Its health helps determine how much of the repeated work it should carry. A controller can use both estimates to distribute the load across the pack.

### What I Would Do Differently Today

When the health estimates are uncertain, the most consequential error may be a reversal in which cell appears healthier. Comparing the load assigned before and after such a reversal would show when better estimates would actually change how the pack is used.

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

Read the journal abstract for the chemistry-specific reference case. In the preprint, locate the conventional charge-balancing baseline and the fourteen settings before quoting its range. Keep the two sets of estimates attached to their sources.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tte.2026.3725087) for the reference noise setting and the chemistry-specific gains. Use the [April preprint](https://arxiv.org/abs/2604.06681v1) for the range over the fourteen simulation settings.

For the earlier framing of the problem, the [working paper record](../inverter-working-paper/README.md#publication-timeline) preserves its separate title and author list.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `jiang2026cellthroughputcontrol`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Advanced Control of H-Bridge-Based Cell-Level Inverters for Longer Range and Battery Life in Electric Vehicles](https://doi.org/10.2139/ssrn.5348587) (2025).
- [Battery aging estimation algorithm with active balancing control in battery system](https://doi.org/10.1016/j.est.2024.115055) (2025).
- [Battery management systems for electric vehicle: Technologies, challenges, and future research directions](https://doi.org/10.1016/j.nxener.2026.101072) (2026).

## Revision History

This guide was revised on December 14, 2026, using [Journal abstract, IEEE Transactions on Transportation Electrification (2026)](https://doi.org/10.1109/tte.2026.3725087). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
