# iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts

## Overview

**Can a short test at retirement tell us how a battery will age in its next job?**

Xinghao Huang, Shengyu Tao, Chen Liang, Yining Tang, Jiawei Chen, Junzhe Shi, Yuqi Li, Bizhong Xia, Guangmin Zhou, Xuan Zhang

Journal article · Nature Communications · 2026

[Publication record](https://doi.org/10.1038/s41467-026-69369-1) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:4DMP91E08xMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://www.nature.com/articles/s41467-026-69369-1#Abs1) introduces the forecasting task. The summary below explains the choice facing the next owner of a battery.

### Author Summary

A buyer deciding how to reuse a retired battery needs to know how much capacity it will retain in its next job. The model combines a short record of charging and the voltage after charging stops with the intended operating schedule. It predicts the capacity available after each future cycle, even when the battery’s earlier use is poorly documented.

The model learns several patterns of aging and adjusts the weight it gives each pattern for the cell under examination. The study covers 295 cells and 93 conditions of use. For forecasts over 50 cycles, the mean absolute percentage error was 0.95%. This measure averages the size of each prediction error relative to the measured capacity. A buyer can compare the resulting trajectory with the capacity a job requires.

### Research Questions

How much can a partial cycle reveal about later degradation? How does forecast error change with the number of cycles ahead?

### Keywords

Search terms include second-life batteries, degradation forecasting, mixture of experts, partial charging and capacity trajectories.

## Historical Context

### State of the Field

Battery screening had already made present capacity a practical target for machine learning. Repurposing introduces another source of variation because two apparently similar cells can be assigned to very different jobs.

### Prior Work

[Severson and colleagues (2019)](https://doi.org/10.1038/s41560-019-0356-8) used early discharge curves to predict how long a cell would last. [Ng and colleagues (2020)](https://doi.org/10.1038/s42256-020-0156-7) reviewed models that estimate charge and health. A second owner often receives a cell with a partial service history and can choose the duty cycle for its next job.

[Zhu and colleagues (2021)](https://doi.org/10.1016/j.xcrp.2021.100537) examined the options open to a retired battery. Choosing among those options calls for a capacity path under a proposed use. The capacity measured at intake gives the starting point of that path.

### Research Gap

A capacity measurement describes the cell today. A reuse decision also needs the path from that starting point under future operating conditions.

### What Was New at the Time

The predictor accepts a partial observation at intake and a description of future use, giving a trajectory for that pairing.

## Scientific Contributions

![Partial charge and rest voltage. Weight specialists and supply future use. Forecast capacity cycle by cycle.](figures/decision.svg)

*The model combines what it learns during charging and rest with the planned use of the battery to forecast its capacity over time.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

The interpretable mixture of experts model, called iMOE, learns several specialist representations of degradation. A weighting network adjusts how much each specialist contributes for the cell being examined.

### Methodology

The network reads a partial charging curve and a voltage relaxation curve recorded after the current stops. It combines specialist outputs into a representation of the cell. A recurrent network carries information from one future cycle to the next while incorporating the proposed operating conditions. The output is a sequence of expected capacities.

A learned expert is a part of the network trained to represent a pattern of degradation. Figure 4 shows how its weight changes across examples. The prediction also depends on the requested horizon. Figure 5d lets a reader vary that horizon while keeping the definition of the error fixed.

### Key Findings

The study covers 295 cells and 93 second-use operating conditions. The authors report a mean absolute percentage error of 0.95% for a 50-cycle forecast. With starting charge regions sampled at random and a 150-cycle horizon, the average reached 1.50% and the maximum reached 6.26%. This metric averages the size of each error relative to the measured value.

A buyer who needs a cell to remain above a capacity threshold for 150 cycles can use [Figure 5d](https://www.nature.com/articles/s41467-026-69369-1#Fig5) to locate the relevant forecast horizon. The average error describes performance across the evaluated cases. The maximum identifies how large the error became in the most difficult case.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://www.nature.com/articles/s41467-026-69369-1) · Methods, Model architecture and Future-operation recurrent neural network
- [E2](https://www.nature.com/articles/s41467-026-69369-1) · Discussion, 50-cycle result, and Figure 5d with the 150-cycle analysis
- [E3](https://www.nature.com/articles/s41467-026-69369-1) · Figure 4 and Methods

## Understanding the Results

### Intuitive Explanation

A single reading tells a buyer how much energy a battery can store now. A trajectory tells the buyer when it might become too small for a particular job.

### Examples and Counterexamples

Consider a partial charge followed by a 30-minute rest. Feeding the curves and a future duty schedule to the predictor produces a capacity path. Two cells with the same initial capacity can lose capacity at different rates under different loads.

### Assumptions

The measurement window must contain recognizable information about the cell, and the intended future use must be specified. The model learns from cells with measured capacity histories. For an incoming cell, it uses the intake measurements and the proposed operating schedule.

### Limitations

A new duty cycle can change the forecast. The longest horizon also exposes variation that a single average hides.

### Common Misinterpretations

The weights show how the network combines signals from its specialists. Direct measurements of changes inside a cell can help identify the physical cause of degradation.

## Research Evolution

### Publication Timeline

The journal byline includes Yining Tang in addition to the authors listed on the preprint. The citation follows the journal byline.

- [2025-06-21](https://arxiv.org/abs/2506.17755v1) · The arXiv title for v1 is “Physics-informed mixture of experts network for interpretable battery degradation trajectory computation amid second-life complexities”.
- [2026-02-09](https://doi.org/10.1038/s41467-026-69369-1) · The publisher released the article online.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Tao and colleagues (2026)](https://doi.org/10.1038/s44359-026-00167-0) reviewed the use of artificial intelligence in battery reuse, recycling and remanufacturing. Their review places the prediction of future capacity alongside decisions about where a retired cell should go.

### Independent Validation

The journal archive pairs each forecast horizon with the capacity measurements used to evaluate it. An independent test on another batch of retired cells would match the intake window, the forecast horizon and the job each cell performs in its second life.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W7128521373)

## Relevance Today

### Enduring Contributions

A forecast about a reused battery is conditional on the job it will do.

### What Has Changed

The [2026 review of battery reuse, recycling and remanufacturing](https://doi.org/10.1038/s44359-026-00167-0) places a capacity forecast inside a choice among destinations for a cell. For a storage operator, an informative comparison holds the intake test fixed and asks how the predicted service period changes with the proposed use.

### Practical Applications

A reuse operator can screen cells against the expected load of a storage installation. The cost includes acquiring the partial charge and relaxation signals before making an assignment.

### When to Use This Method

Choose a trajectory model when the decision depends on how long a cell will remain suitable for a specified job.

### When Not to Use This Method

If the only decision is whether a cell meets an intake capacity threshold, a present-capacity test addresses that question directly.

## Broader Connections

### Connections to Other Fields

Predictive maintenance for rotating equipment can also condition a forecast on future use. A separate model must establish which vibration measurements carry information about wear.

### Connections to My Other Research

The immediate-capacity paper estimates what remains at intake using limited field data. The trajectory paper asks what that capacity could become under a proposed use. The outputs support different stages of the same purchasing decision. Read the companion guide to [Immediate remaining capacity estimation of heterogeneous second-life lithium-ion batteries via deep generative transfer learning](../second-life-capacity/README.md).

### Modern Interpretations

A reuse contract can specify a workload and a required duration. The predicted capacity at the end of that contract may be more useful than a lifetime average.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Figure 5, forecast horizon](https://www.nature.com/articles/s41467-026-69369-1#Fig5)

### Original Motivation

Two cells with similar capacity at retirement can face very different demands in their next use. The study asks how much a short intake test can reveal about future capacity once the intended use is known. This gives a buyer a way to compare assignments before committing a cell to a particular job.

### Lessons Learned

The error that matters to a buyer depends on how long the cell must stay in service. In the [150-cycle comparison](https://www.nature.com/articles/s41467-026-69369-1#Fig5) with the starting charge region selected at random, the mean absolute percentage error was 1.50% and the maximum reached 6.26%. For a job with little spare capacity, the larger errors can change whether a cell appears suitable.

### What I Would Do Differently Today

For a buyer choosing between jobs, it would help to compare forecasts for the same cell under each proposed schedule. Each curve could show the first cycle at which capacity falls below the job’s minimum, or show that the cell stays above it throughout the forecast. This would let the buyer judge how much service each assignment could provide.

## Future Directions

### Unresolved Questions

How much of the forecast depends on correctly describing the next job?

### Testable Hypotheses

Hold the intake curves fixed and compare forecasts using the actual planned schedule and a generic schedule. The prediction is lower 150-cycle error with the actual schedule. Equal or larger error would challenge it.

### Potential Research Opportunities

A reuse study could evaluate the cost of placing a cell in the wrong application by tracking when it first falls short of the required capacity.

## Resources

### Code

The archived implementation accompanies the journal study. [Open the project.](https://doi.org/10.5281/zenodo.18061208) The article identifies the archived code by its permanent release identifier.

### Data

The article links its source data, underlying datasets and supplementary material. Figure 2 describes the measurement windows and operating groups. [Open the data availability statement.](https://www.nature.com/articles/s41467-026-69369-1#data-availability)

### Reproduction Instructions

Use Figure 2 to identify the charge and relaxation windows. Follow the corresponding operating group into Figure 3. In Figure 5d select the horizon before reading the percentage error, and use the accompanying source data to distinguish a group average from a maximum. The Methods section describes training, data preparation and evaluation. Use the version of the code cited in the article when tracing the preprocessing.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1038/s41467-026-69369-1) for capacity trajectories conditional on future use. The Discussion reports the 50-cycle forecast. [Figure 5d](https://www.nature.com/articles/s41467-026-69369-1#Fig5) and the accompanying text address the horizon and the random starting-charge setting. [Figure 4](https://www.nature.com/articles/s41467-026-69369-1#Fig4) explains how the network weights its specialists.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `huang2026imoe`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Predicting the state of charge and health of batteries using data-driven machine learning](https://doi.org/10.1038/s42256-020-0156-7) (2020).
- [Data-driven prediction of battery cycle life before capacity degradation](https://doi.org/10.1038/s41560-019-0356-8) (2019).
- [End-of-life or second-life options for retired electric vehicle batteries](https://doi.org/10.1016/j.xcrp.2021.100537) (2021).
- [Artificial intelligence for battery reuse, recycling and remanufacturing](https://doi.org/10.1038/s44359-026-00167-0) (2026).
- [Immediate remaining capacity estimation of heterogeneous second-life lithium-ion batteries via deep generative transfer learning](https://doi.org/10.1039/d5ee02217g) (2025).

## Revision History

This guide was revised on December 14, 2026, using [Nature Communications, 2026](https://www.nature.com/articles/s41467-026-69369-1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
