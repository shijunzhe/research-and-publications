# Immediate remaining capacity estimation of heterogeneous second-life lithium-ion batteries via deep generative transfer learning

## Overview

**How can a buyer estimate a retired battery’s capacity from a short voltage response?**

Shengyu Tao, Ruohan Guo, Jaewoong Lee, Scott Moura, Lluc Canals Casals, Shida Jiang, Junzhe Shi, Stephen Harris, Tongda Zhang, Chi Yung Chung, Guangmin Zhou, Jinpeng Tian, Xuan Zhang

Journal article · Energy & Environmental Science · 2025

[Publication record](https://doi.org/10.1039/d5ee02217g) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:ULOm3_A8WrAC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

Read the [original abstract](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) in the authors’ own words. The summary below explains the decision addressed by the work.

### Author Summary

A short pulse of current can help a buyer estimate the capacity of a used battery even when its starting charge is unknown. The model learns from voltage responses in cylindrical cells. To adapt it to cells in flexible pouches, the researchers use examples with measured capacities. It estimates the initial charge before predicting how much capacity the cell retains.

With measured examples from 2% of each target group, the [mean absolute percentage error](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) was 7.2% for the group labeled Pouch52 and 3.6% for Pouch31. The measure averages the size of the prediction error relative to measured capacity. The difference gives buyers a reason to evaluate the model on the kind of cell they expect to receive.

### Research Questions

Can a pulse response support a capacity estimate across starting charge levels? How many examples from a different source are needed?

### Keywords

Search terms include second-life batteries, capacity screening, pulse response and generative transfer learning.

## Historical Context

### State of the Field

Deciding whether to reuse or recycle a cell already required information about its condition. Obtaining reliable labels for many batteries from a new source can require lengthy capacity tests.

### Prior Work

[Zhu and colleagues (2021)](https://doi.org/10.1016/j.xcrp.2021.100537) examined options for retired vehicle batteries. [Ma and colleagues (2024)](https://doi.org/10.1038/s41467-024-52030-0) compared reuse and recycling decisions on economic and environmental grounds. Both decisions depend on the condition of the incoming cells. The intake problem is how to measure that condition when a long operating history is unavailable.

### Research Gap

The same voltage feature can change with both aging and present charge. A small collection of measured examples may leave large regions of that combination uncovered.

### What Was New at the Time

The study uses synthetic voltage responses to extend the coverage of sparse intake measurements and adapts the estimator to another group.

## Scientific Contributions

![Pulse voltage at intake. Adapt a model to the incoming group. Estimate relative remaining capacity.](figures/decision.svg)

*A voltage trace from a short current pulse helps estimate how much capacity a used cell retains.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Learn how voltage responses vary with charge and health in a well-characterized group, then adapt that knowledge to a new group using a small measured sample.

### Methodology

A current pulse produces a short voltage trace. A generative network learns a compact description of those traces and creates additional voltage and health pairs across charge levels. Transfer learning adjusts the estimator to cells with different degradation behavior.

### Key Findings

With measured data from 2% of the target sample, the model achieved a mean absolute percentage error of 7.2% for Pouch52 and 3.6% for Pouch31. These are the two groups of pouch cells to which the model transferred what it learned from cylindrical cells. The model used its estimate of the starting charge to predict remaining capacity. The error measures the size of the prediction error relative to the measured capacity in each group.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) · Methods and Supplementary Figure S2
- [E2](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) · Table 2, forward transfer from Cylind21 to Pouch52 and Pouch31 using predicted charge, and Figure 6 on field data availability

## Understanding the Results

### Intuitive Explanation

A test taken at half charge and one taken near full charge can look different even for a cell whose health has barely changed.

### Examples and Counterexamples

A pulse trace from an incoming cell goes into the estimator and a relative remaining capacity comes out. A cell at low charge may still have high capacity after recharging.

### Assumptions

The pulse conditions and capacity definitions must match those used to characterize the training groups. Adaptation requires measured examples from the target group.

### Limitations

Generated pairs inherit the patterns learned from the source cells. A new degradation mechanism may produce unfamiliar voltage behavior.

### Common Misinterpretations

The 2% describes the share of cells in each target group with measured capacities available to adapt the model. The initial state of charge describes how full an individual cell was when the pulse began.

## Research Evolution

### Publication Timeline

The online date comes from the publisher’s article history.

- [2025-06-20](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) · The Royal Society of Chemistry first published the article online.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Shu and colleagues (2025)](https://doi.org/10.1016/j.etran.2025.100509) reviewed the move from battery measurements collected under controlled conditions to estimates made in the field. Incoming cells with limited records illustrate why that transfer matters.

### Independent Validation

Table 2 reports errors separately for Pouch52 and Pouch31. To compare the results with a new batch, match the share of cells with measured capacities in each group. Those measurements determine how much information the model has about the new cell type.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4411489042)

## Relevance Today

### Enduring Contributions

The most useful label may be the one that resolves an uncertain purchasing decision.

### What Has Changed

A [review of field applications](https://doi.org/10.1016/j.etran.2025.100509) makes the transfer question concrete. A prediction developed on one cell type has to remain useful when a new shipment brings a different type and only a few labeled examples.

### Practical Applications

An intake team can prioritize cells for longer capacity tests when many units arrive together and the available testing channels are scarce.

### When to Use This Method

Use transfer when a source group has reliable labels and a smaller representative target sample is available.

### When Not to Use This Method

For a decision close to a contractual threshold, use a reference capacity measurement to resolve borderline cases.

## Broader Connections

### Connections to Other Fields

Industrial quality inspection can also transfer a model between suppliers. A small measured sample from each supplier helps establish whether the signals mean the same thing.

### Connections to My Other Research

The trajectory study adds the future operating schedule. This paper supplies an estimate of the starting condition from a short intake measurement. Read the companion guide to [iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](../imoe/README.md).

### Modern Interpretations

A new supplier can be treated as a separate intake group. The question is how much measured evidence is needed before accepting its estimates.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Table 2, transfer between cell types](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g)

### Original Motivation

A used cell may deliver little energy because it arrived nearly empty or because it has lost capacity with age. Distinguishing those explanations usually requires a reference measurement. The study asks how much can be learned from a short voltage response when few such measurements are available for an incoming group.

### Lessons Learned

The same share of measured examples led to different errors in the two pouch groups. For a purchase decision, the location of an error matters too. A modest error near the minimum acceptable capacity can change which cells a buyer accepts, while a larger error far above the cutoff may leave the decision unchanged.

### What I Would Do Differently Today

If the buyer could measure a limited number of cells in full, a useful comparison would reserve some measurements for cells near the acceptance cutoff. Recording which purchase decisions changed after the full test would show what the extra measurements contributed.

## Future Directions

### Unresolved Questions

Which target cells benefit most from an additional measured capacity label?

### Testable Hypotheses

Compare random sampling with sampling near the acceptance threshold at a fixed label budget. The prediction is fewer incorrect intake decisions near the boundary. A tie or increase would refute it.

### Potential Research Opportunities

An intake station could allocate long reference tests to cells whose estimated capacity and uncertainty make the decision most sensitive.

## Resources

### Code

The [methods and supplementary material](https://doi.org/10.1039/d5ee02217g) describe how to transfer a predictor from cylindrical cells to pouch cells. Supplementary Figure S2 follows the voltage trace through the two estimates.

### Data

The article describes pulse measurements, the source and target groups and the fraction of field data supplied for adaptation. Its supplement details the workflow. [Read the methods and supplementary links.](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g)

### Reproduction Instructions

Use Supplementary Figure S2 to follow the pulse signal through feature extraction, generation and transfer. Locate the 2% field-data setting and read each degradation group against its own reference labels.

## Citation

### When to Cite

Cite [Table 2 in the journal article](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g) for immediate capacity estimates with predicted starting charge. Keep Pouch52 with 7.2% and Pouch31 with 3.6%. Use Figure 6 for the effect of field data availability. For a forecast of capacity over the next service period, use the [trajectory study](../imoe/README.md#when-to-cite).

### BibTeX

The [BibTeX entry](cite.bib) uses the key `tao2025secondlifecapacity`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Pathway decisions for reuse and recycling of retired lithium-ion batteries considering economic and environmental functions](https://doi.org/10.1038/s41467-024-52030-0) (2024).
- [End-of-life or second-life options for retired electric vehicle batteries](https://doi.org/10.1016/j.xcrp.2021.100537) (2021).
- [Towards real-world battery health intelligence: A review of machine learning advances and challenges in SOH estimation](https://doi.org/10.1016/j.etran.2025.100509) (2025).
- [iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](https://doi.org/10.1038/s41467-026-69369-1) (2026).

## Revision History

This guide was revised on December 14, 2026, using [Energy & Environmental Science, 2025](https://pubs.rsc.org/en/content/articlehtml/2025/ee/d5ee02217g). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
