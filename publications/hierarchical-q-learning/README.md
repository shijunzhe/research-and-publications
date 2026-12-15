# Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle

## Overview

**Should a vehicle decide when to use its energy buffer separately from how much power to draw?**

Bin Xu, Quan Zhou, Junzhe Shi, Sixu Li

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2021.103925) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:WF5omc3nYNoC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf)

### Original Abstract

The [journal record](https://doi.org/10.1016/j.est.2021.103925) gives the original abstract. The [manuscript at the University of Birmingham](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf) includes the control diagrams and the capacity comparisons.

### Author Summary

A vehicle can use an ultracapacitor to handle short bursts of power. This study teaches a controller to decide when to use the device and how much power to assign it. After 1,200 simulated validation cycles, the battery lost 1.14% of its capacity under hierarchical control and 1.21% under a single-layer controller using the same hardware.

### Research Questions

Which state should activate the buffer? What power level should the controller select once it participates?

### Keywords

The controller learns when to use an ultracapacitor and how much power it should supply.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Reinforcement Learning and Sequential Decision Making](../../research/reinforcement-learning.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Hierarchical reinforcement learning](../by-method.md#hierarchical-reinforcement-learning) · [Q-learning](../by-method.md#q-learning) · [Supervisory control](../by-method.md#supervisory-control) |
| Research problems | Power allocation · Battery lifetime management |
| Applications | [Electric vehicles](../by-application.md#electric-vehicles) · [Energy management](../by-application.md#energy-management) · [Battery systems](../by-application.md#battery-systems) |
| Related terms | battery aging |

## Historical Context

### State of the Field

Earlier Q-learning work evaluated energy use and aging in vehicles with an ultracapacitor, a storage device suited to brief bursts of power. A controller still had to decide how to organize its actions.

### Prior Work

[Sutton and colleagues (1999)](https://doi.org/10.1016/s0004-3702(99)00052-1) described how a learning agent can choose an action that itself lasts several steps. [Xu and colleagues (2021)](https://doi.org/10.1016/j.energy.2021.120705) studied the division of power between a battery and an ultracapacitor. Hierarchical control introduces a separate choice about whether to engage the second storage device before choosing its power level.

### Research Gap

A single action description can spend effort distinguishing power levels even when the buffer should remain idle.

### What Was New at the Time

The architecture separates whether the storage device participates from how much it contributes.

## Scientific Contributions

![The controller decides whether to use the ultracapacitor and then selects its power level when it is active.](figures/decision.svg)

*The controller first decides whether to use the energy buffer and then chooses how much power it should supply or absorb.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Let an upper decision choose whether to engage the device. Use a lower decision to allocate power when the device participates.

### Methodology

The controller observes the power the vehicle needs and the charge available in the ultracapacitor, a device that can supply short bursts of power. Q-learning stores an estimate of the future reward of each action in each state. One table decides whether to engage the device. A second chooses its share of the power demand. The simulator returns the new state and the reward for updating those estimates.

### Key Findings

On the validation cycle, the hierarchical controller produced the lowest modeled capacity loss at both reported horizons. Both controllers used the same storage hardware. Their results isolate the effect of separating the decisions in this simulation.

Table 4 reports these simulations on the Worldwide Harmonized Light Vehicles Test Procedure, a standardized mix of driving conditions.

| Vehicle or control strategy | Estimated range (miles) | Capacity lost after 500 cycles | Capacity lost after 1,200 cycles |
| --- | --- | --- | --- |
| Battery alone | 216.53 | 0.61% | 1.32% |
| Single-layer Q-learning | 216.92 | 0.56% | 1.21% |
| Hierarchical Q-learning | 218.51 | 0.53% | 1.14% |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. Page numbers below refer to the [source file](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf) (Journal article with repository cover).

- [E1](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf#page=5) · File pages 5 to 6, Definition of the two decisions and Figure 5
- [E2](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf#page=12) · File page 12, Table 4 and Figure 17, with the measurement noise comparison in Table 5

## Understanding the Results

### Intuitive Explanation

A switch determines whether a pump runs. A second setting determines its flow. Adjusting the flow has little effect while the switch is off.

### Examples and Counterexamples

Figure 17 follows one urban drive across three aligned panels. The speed trace identifies acceleration and braking. The battery and ultracapacitor traces show when the device contributes and how much of the demand it takes. A zero contribution and a small positive contribution correspond to different decisions in the hierarchy.

### Assumptions

The controller needs measurable states and a reward that represents both energy use and degradation. The upper decision determines which cases the lower level sees.

### Limitations

Rare engagement can leave few relevant observations for learning power allocation.

### Common Misinterpretations

The tables store estimates of the reward each action will earn over time. The capacity loss comparison measures how the chosen actions affect the modeled battery over the driving cycles.

## Research Evolution

### Publication Timeline

- [2022-01-05](https://openalex.org/W4205554167) · OpenAlex gives this date for the journal record.
- [2022-02](https://doi.org/10.1016/j.est.2021.103925) · The paper appears in Journal of Energy Storage.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Tang and colleagues (2024)](https://doi.org/10.1186/s10033-024-01026-4) reviewed reinforcement learning for hybrid power systems. Separating the decision to engage a device from the choice of its power is one way to organize that control problem.

### Independent Validation

The authors compared battery capacity loss under different control rules. Tang and colleagues reviewed how controllers organize their decisions. Another team could test the benefit of separating the decision to use the ultracapacitor from the choice of power level by giving each controller the same storage devices and operating cycles, then measuring capacity loss.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4205554167)

## Relevance Today

### Enduring Contributions

A controller can learn a detailed action only in the states the upper decision allows it to visit.

### What Has Changed

A [review of reinforcement learning in hybrid power systems](https://doi.org/10.1186/s10033-024-01026-4) places the hierarchical approach among other ways of organizing control. An engineer can compare the information required by the engagement decision with the information needed to allocate power once the device is active.

### Practical Applications

A control engineer can inspect engagement errors separately from errors in the power level once the device is active.

### When to Use This Method

Choose hierarchical decisions when engagement is a meaningful choice and the active device has multiple useful power settings.

### When Not to Use This Method

If hardware always couples both sources and provides no engagement choice, compare direct power allocation methods.

## Broader Connections

### Connections to Other Fields

A computing service similarly chooses whether to start an extra worker and how much traffic to send it.

### Connections to My Other Research

The earlier vehicle paper compares a learned strategy with several baselines, including a vehicle without the buffer. The hierarchy asks a narrower question about the organization of decisions. Read the companion guide to [Energy consumption and battery aging minimization using a Q-learning strategy for a battery/ultracapacitor electric vehicle](../ultracapacitor-q-learning/README.md).

### Modern Interpretations

A decision log shows which power settings the controller could explore after each decision to activate the device.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Journal article with repository cover](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf)

### Original Motivation

A controller that learns from driving experience must choose both whether the energy buffer should be active and how much work it should do. When the buffer is idle, all of its possible power settings lead to the same immediate choice. The study gives the decision to engage it a separate place in the learning process.

### Lessons Learned

In [Table 4](https://pure-oai.bham.ac.uk/ws/files/163648518/1_s2.0_S2352152X21015899_main.pdf#page=12), the controllers share the same battery and ultracapacitor. I can then ask how often the battery supplies a burst of power when the controller makes a separate decision about engaging the ultracapacitor. The change in cumulative wear shows why that decision matters.

### What I Would Do Differently Today

I would record the decision to engage alongside the commanded power share. At the same demand and stored charge, I would compare when each controller brings the device into use and follow the battery current through the next braking event.

## Future Directions

### Unresolved Questions

Does separating engagement and power reduce the amount of experience needed to learn a useful policy?

### Testable Hypotheses

Compare hierarchical and single-table learning on identical hardware with the same interaction budget. A lower aging cost at matched energy use supports the prediction. Equal or greater cost would challenge it.

### Potential Research Opportunities

Future designs could allow the engagement rule to account for how uncertain the lower-level decision remains.

## Resources

### Code

The [controller description](https://doi.org/10.1016/j.est.2021.103925) separates the decision to engage the auxiliary device from the choice of how much power it supplies. The second decision depends on the first.

### Data

The study evaluates an electric vehicle with a battery and an ultracapacitor against two baseline methods using capacity loss as an outcome.

### Reproduction Instructions

Use Figure 5 to identify the actions available to each controller. Locate a single acceleration in Figure 17 and read both power traces over that interval. Use Table 4 for the separate validation cycle. Table 5 holds the hierarchy fixed and varies the noise in the speed measurement.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2021.103925) for separate engagement and power allocation decisions. To compare learning architectures, use the two equipped vehicles in Table 4 and specify the driving cycle and the number of repetitions.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2022hierarchicalqlearning`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy consumption and battery aging minimization using a Q-learning strategy for a battery/ultracapacitor electric vehicle](https://doi.org/10.1016/j.energy.2021.120705) (2021).
- [Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning](https://doi.org/10.1016/s0004-3702(99)00052-1) (1999).
- [Reinforcement Learning-Based Energy Management for Hybrid Power Systems: State-of-the-Art Survey, Review, and Perspectives](https://doi.org/10.1186/s10033-024-01026-4) (2024).

## Revision History

On December 15, 2026, the guide added a comparison at fixed hardware and two battery aging horizons. It also explains how to isolate the effect of separating the control decisions.

This guide was revised on December 14, 2026, using [University of Birmingham research record, journal abstract](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
