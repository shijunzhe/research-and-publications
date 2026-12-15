# Energy consumption and battery aging minimization using a Q-learning strategy for a battery/ultracapacitor electric vehicle

## Overview

**How much of a range or lifetime gain comes from the controller and how much from adding a power buffer?**

Bin Xu, Junzhe Shi, Sixu Li, Huayi Li, Zhe Wang

Journal article · Energy · 2021

[Publication record](https://doi.org/10.1016/j.energy.2021.120705) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:2osOgNQ5qMEC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://arxiv.org/pdf/2010.14115v1)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2010.14115v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.energy.2021.120705) gives the formal citation.

### Author Summary

A vehicle can save battery wear by directing short power bursts to an ultracapacitor. The study learns separate rules for accelerating and braking. In the validation simulation, the learned controller and a prepared rule both produced a reported 0.54% battery capacity loss after 500 cycles. Their driving ranges differed, which matters when choosing a controller for a fixed route.

### Research Questions

How do energy consumption and wear change together? Which comparisons keep the storage hardware fixed?

### Keywords

The study learns separate power thresholds for charging and discharging an ultracapacitor and compares battery wear and range on the same vehicle.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Reinforcement Learning and Sequential Decision Making](../../research/reinforcement-learning.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Q-learning](../by-method.md#q-learning) · [Supervisory control](../by-method.md#supervisory-control) |
| Research problems | Power allocation · Battery lifetime management · Energy consumption reduction |
| Applications | [Electric vehicles](../by-application.md#electric-vehicles) · [Energy management](../by-application.md#energy-management) · [Battery systems](../by-application.md#battery-systems) |
| Related terms | ultracapacitors · electric vehicle range · battery degradation |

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

![The controller learns how to divide power between the battery and the ultracapacitor. The study compares the resulting driving range and battery wear.](figures/decision.svg)

*The learned rule divides the driver’s power request between the battery and the buffer, affecting both range and battery wear.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Put the operating cost of energy and the cost of degradation into the decisions learned from a driving cycle.

### Methodology

The learning algorithm reads vehicle power demand and the charge left in the ultracapacitor. It learns two thresholds, one for supplying power during acceleration and another for accepting power during braking. It updates the estimated value of these choices using the resulting energy use and battery wear. The study compares this policy with two prepared rules on the same hardware and with a battery-only vehicle.

### Key Findings

On the validation cycle, the learned policy and the first prepared rule both gave a modeled capacity loss of 0.54% after 500 cycles. The reported range was 216.8 miles for the learned policy and 206.8 miles for that rule.

Table 5 reports the following results on the Worldwide Harmonized Light Vehicles Test Procedure. Charge throughput measures the amount of charge that passes through the battery.

| Validation configuration | Range (miles) | Capacity lost after 500 cycles | Battery charge throughput (ampere-hours) |
| --- | --- | --- | --- |
| Battery alone | 213.5 | 0.61% | 168.9 |
| Ultracapacitor with rule 1 | 206.8 | 0.54% | 138.1 |
| Ultracapacitor with rule 2 | 209.8 | 0.58% | 156.2 |
| Ultracapacitor with Q-learning | 216.8 | 0.54% | 137.2 |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. Page numbers below refer to the [source file](https://arxiv.org/pdf/2010.14115v1) (arXiv manuscript v1).

- [E1](https://arxiv.org/pdf/2010.14115v1#page=10) · File page 10, Definition of the actions and Table 4 on page 13
- [E2](https://arxiv.org/pdf/2010.14115v1#page=19) · File page 19, Table 5 and the interpretation of Figure 7

## Understanding the Results

### Intuitive Explanation

A buffer can supply a short burst during acceleration and absorb energy during braking. Moving power through that buffer also incurs losses.

### Examples and Counterexamples

An operator choosing a strategy for an existing vehicle can start with the two rows that report 0.54% loss. Looking across to range changes the choice. A designer deciding whether to fit an ultracapacitor also needs the battery-only row, because fitting the device changes the storage system itself.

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

The authors used a vehicle powered by the battery alone as the reference for range and wear. Li and colleagues considered component durability in a fuel cell hybrid bus. A separate test of the learned power rule could keep the battery and ultracapacitor fixed and compare driving range and capacity loss under each rule.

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

[Reading notes, 15 December 2026](retrospective.md) · [arXiv manuscript v1](https://arxiv.org/pdf/2010.14115v1)

### Original Motivation

The way a vehicle draws power affects both the distance it can travel today and how quickly its battery ages. The study asks how a controller can learn a power split that accounts for both consequences as demand and stored energy change.

### Lessons Learned

The [range estimates in Table 5](https://arxiv.org/pdf/2010.14115v1#page=19) matter to a driver who also wants to slow battery wear. I would begin with the range the vehicle has to cover and then compare battery use among the strategies that can cover it.

### What I Would Do Differently Today

I would compare strategies on a route with a fixed distance between chargers. I would record how the thresholds change after a long descent, when the ultracapacitor may have little room left to accept energy.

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

Use the action definitions on page 10 and the threshold ranges in Table 4. In Figure 7, align power demand with the battery and ultracapacitor signals. In Table 5, read one driving cycle at a time, holding the device fixed when comparing controllers.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2021.120705) for learning separate charging and discharging thresholds. Use [Table 5](https://arxiv.org/pdf/2010.14115v1#page=19) to distinguish a controller comparison on the same vehicle from a comparison with the battery-only design.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2021ultracapacitorqlearning`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [A Stochastic Optimal Control Approach for Power Management in Plug-In Hybrid Electric Vehicles](https://doi.org/10.1109/tcst.2010.2043736) (2011).
- [Q-learning](https://doi.org/10.1007/bf00992698) (1992).
- [Energy sources durability energy management for fuel cell hybrid electric bus based on deep reinforcement learning considering future terrain information](https://doi.org/10.1016/j.ijhydene.2023.05.311) (2024).
- [Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle](https://doi.org/10.1016/j.est.2021.103925) (2022).

## Revision History

On December 15, 2026, the guide added the comparison between learned and prepared rules on the validation drive. It also explains how to compare power rules on the same hardware.

This guide was revised on December 14, 2026, using [arXiv 2010.14115v1](https://arxiv.org/abs/2010.14115v1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
