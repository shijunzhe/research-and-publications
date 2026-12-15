# Energy consumption and battery aging minimization using a Q-learning strategy for a battery/ultracapacitor electric vehicle

## Overview

**How much of a range or lifetime gain comes from the controller and how much from adding a power buffer?**

Bin Xu, Junzhe Shi, Sixu Li, Huayi Li, Zhe Wang

Journal article · Energy · 2021

[Publication record](https://doi.org/10.1016/j.energy.2021.120705) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:2osOgNQ5qMEC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2010.14115v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.energy.2021.120705) gives the formal citation.

### Author Summary

An ultracapacitor can handle brief demands for power that would otherwise fall on the battery. The controller learns how to share power by observing the effects of its choices on energy use and battery wear. The study compares that combination of hardware and software with a vehicle without an ultracapacitor. Across the learning and validation cycles, the equipped vehicle showed 13% to 20% slower battery degradation and 1.5% to 2% greater range.

### Research Questions

How do energy consumption and wear change together? Which comparisons keep the storage hardware fixed?

### Keywords

Search terms include ultracapacitors, electric vehicle range, Q-learning and battery degradation.

## Historical Context

### State of the Field

Optimal control had already been used to allocate power among several vehicle energy sources. Adding an ultracapacitor introduces another place to store and release energy.

### Prior Work

[Watkins and Dayan (1992)](https://doi.org/10.1007/bf00992698) described how an agent can learn the value of an action from observed rewards and subsequent states. [Moura and colleagues (2011)](https://doi.org/10.1109/tcst.2010.2043736) studied power sharing when future demand is uncertain. With a battery and a fast buffer, a controller can balance the immediate cost of moving energy against the longer-term cost of battery wear.

### Research Gap

A policy that reduces battery stress may spend extra energy moving power through another device. A useful comparison needs both outcomes.

### What Was New at the Time

The comparisons connect energy use and battery degradation to both the storage configuration and the learned policy.

## Scientific Contributions

![Driver demand and stored energy. Learn a battery and buffer power split. Evaluate range and degradation.](figures/decision.svg)

*The learned rule divides the driver’s power request between the battery and the buffer, affecting both range and battery wear.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Put the operating cost of energy and the cost of degradation into the decisions learned from a driving cycle.

### Methodology

Q-learning updates the expected long-term value of a power choice after observing its immediate consequence and the next storage state. The study compares the learned policy with two heuristic strategies and a vehicle without an ultracapacitor.

### Key Findings

Across the learning and validation cycles, the vehicle with the learned strategy showed 13% to 20% slower battery degradation and 1.5% to 2% greater range relative to the baseline vehicle without an ultracapacitor.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/abs/2010.14115v1) · Abstract, learned policy and comparison strategies
- [E2](https://arxiv.org/abs/2010.14115v1) · Abstract, comparison with the vehicle without an ultracapacitor

## Understanding the Results

### Intuitive Explanation

A buffer can supply a short burst during acceleration and absorb energy during braking. Moving power through that buffer also incurs losses.

### Examples and Counterexamples

During a burst of acceleration, a charged ultracapacitor can supply part of the requested power. With the ultracapacitor empty, the same request puts the load back on the battery.

### Assumptions

A policy comparison needs matched starting and ending energy, driving demand and an explicit model of degradation.

### Limitations

A different price on battery wear changes the trade between preserving capacity and spending less energy today.

### Common Misinterpretations

The headline comparison changes the hardware as well as the control strategy. Comparing the policies on the equipped vehicle addresses the controller’s contribution.

## Research Evolution

### Publication Timeline

- [2020-10-27](https://arxiv.org/abs/2010.14115v1) · The authors posted the first arXiv version.
- [2021-04-22](https://openalex.org/W3153223281) · OpenAlex gives this date for the journal record.
- [2021-08](https://doi.org/10.1016/j.energy.2021.120705) · The paper appears in Energy.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Li and colleagues (2024)](https://doi.org/10.1016/j.ijhydene.2023.05.311) considered durability when sharing demand in a fuel cell hybrid bus. This extends the question of component wear to a powertrain with different energy sources.

### Independent Validation

The original range and wear comparison uses a battery-only vehicle as its baseline. Li and colleagues study a fuel cell hybrid bus. On a vehicle equipped with an ultracapacitor, comparing controllers with the hardware held fixed would isolate the effect of the power allocation rule.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W3153223281)

## Relevance Today

### Enduring Contributions

Adding storage and improving its controller are separate investment decisions.

### What Has Changed

A [study of energy source durability in a fuel cell bus](https://doi.org/10.1016/j.ijhydene.2023.05.311) extends the component lifetime question to a different powertrain. For a fair control comparison, identify which hardware is installed on each vehicle and which policy operates it.

### Practical Applications

A vehicle designer can first compare the storage configurations and then compare alternative power policies within the chosen configuration.

### When to Use This Method

Use joint energy and aging objectives when the vehicle can shift power between devices and both outcomes are measured.

### When Not to Use This Method

For a battery-only vehicle, compare software choices on that vehicle’s existing hardware.

## Broader Connections

### Connections to Other Fields

Thermal storage also shifts peak demand at the expense of conversion losses. Its value depends on how costly the peaks are.

### Connections to My Other Research

The hierarchical study separates engagement from the amount of power delivered. It provides another way to organize the choices once the buffer is installed. Read the companion guide to [Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle](../hierarchical-q-learning/README.md).

### Modern Interpretations

The cost of a battery replacement can change the preferred policy even when the physical behavior of both devices stays the same.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Preprint abstract, reference vehicle](https://arxiv.org/abs/2010.14115v1)

### Original Motivation

The way a vehicle draws power affects both the distance it can travel today and how quickly its battery ages. The study asks how a controller can learn a power split that accounts for both consequences as demand and stored energy change.

### Lessons Learned

The right comparison depends on the purchase being considered. A manufacturer deciding whether to add an ultracapacitor needs the comparison with the battery-only vehicle. An engineer choosing software for a vehicle that already has the device needs the comparison between control strategies on the same hardware.

### What I Would Do Differently Today

For a vehicle that already has an ultracapacitor, it would be useful to compare strategies that leave the same energy in storage at the end of each trip. Varying the cost assigned to battery wear could then show when the choice of strategy changes for an owner who expects to keep the vehicle longer.

## Future Directions

### Unresolved Questions

Can a learned power split lower wear at the same energy use on identical hardware?

### Testable Hypotheses

Compare learned and heuristic strategies on the equipped vehicle with matched final storage states. A lower capacity loss at equal energy use supports the prediction. A tie or increase would reject it.

### Potential Research Opportunities

A design study could connect the size of the buffer to the driving cycles on which it earns back its cost.

## Resources

### Code

The [public manuscript](https://arxiv.org/abs/2010.14115v1) describes the learning procedure and the comparison vehicles. The storage configuration determines which power transfers the controller can request.

### Data

The paper identifies learning and validation cycles, two heuristic strategies and a baseline vehicle without an ultracapacitor.

### Reproduction Instructions

Start with the vehicle configurations. Identify the battery-only baseline and the equipped vehicles. Read range and degradation for the same cycle and retain the original comparison when quoting the reported ranges.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2021.120705) for range and aging outcomes for a vehicle equipped with an ultracapacitor. Use the preprint abstract for the range and degradation comparisons across driving cycles. Name the vehicle without an ultracapacitor as the baseline. The [version used in this guide](https://arxiv.org/abs/2010.14115v1) gives the relevant details.

For a comparison of policies on the same hardware, use the results for the heuristic controllers fitted to the same storage system.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2021ultracapacitorqlearning`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [A Stochastic Optimal Control Approach for Power Management in Plug-In Hybrid Electric Vehicles](https://doi.org/10.1109/tcst.2010.2043736) (2011).
- [Q-learning](https://doi.org/10.1007/bf00992698) (1992).
- [Energy sources durability energy management for fuel cell hybrid electric bus based on deep reinforcement learning considering future terrain information](https://doi.org/10.1016/j.ijhydene.2023.05.311) (2024).
- [Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle](https://doi.org/10.1016/j.est.2021.103925) (2022).

## Revision History

This guide was revised on December 14, 2026, using [arXiv 2010.14115v1](https://arxiv.org/abs/2010.14115v1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
