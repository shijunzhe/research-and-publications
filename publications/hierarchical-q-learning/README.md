# Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle

## Overview

**Should a vehicle decide when to use its energy buffer separately from how much power to draw?**

Bin Xu, Quan Zhou, Junzhe Shi, Sixu Li

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2021.103925) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:WF5omc3nYNoC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/) is available through the [University of Birmingham research record, journal abstract](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/). The summary below focuses on the design decision.

### Author Summary

A vehicle controller can learn when to use an ultracapacitor separately from how much power to assign it. An ultracapacitor stores and releases energy in short bursts. The controller keeps separate estimates of the value of activating the device and the value of each power setting while it is active. In the modeled driving cycles, the authors report 8% less battery capacity loss than with the comparison methods.

### Research Questions

Which state should activate the buffer? What power level should the controller select once it participates?

### Keywords

Search terms include hierarchical reinforcement learning, Q-learning, battery aging and power allocation.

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

![Demand and storage state. Decide whether to engage the buffer. Choose its power when active.](figures/decision.svg)

*The controller first decides whether to use the energy buffer and then chooses how much power it should supply or absorb.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Let an upper decision choose whether to engage the device. Use a lower decision to allocate power when the device participates.

### Methodology

Q-learning assigns a value to an action in a given state and updates it using the observed reward and subsequent state. The hierarchical controller keeps separate tables for the engagement and power decisions.

### Key Findings

Across the simulated operating cycles, the authors report 8% less battery capacity loss with the hierarchical controller than with the comparison methods.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/) · Abstract, two levels of action selection
- [E2](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/) · Abstract, comparison with the two baseline methods

## Understanding the Results

### Intuitive Explanation

A switch determines whether a pump runs. A second setting determines its flow. Adjusting the flow has little effect while the switch is off.

### Examples and Counterexamples

Consider a short peak in demand when the ultracapacitor holds charge. The upper decision can engage the device. The lower decision then assigns its share of the requested power. An empty ultracapacitor leaves the battery to meet the request up to its power limit.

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

The original study compares battery capacity loss against two control methods. Tang and colleagues describe how other controllers organize their decisions. To compare the effect of that design choice, use the same storage devices, operating cycles and measure of capacity loss.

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

[Reading notes, 14 December 2026](retrospective.md) · [Institutional abstract, battery capacity loss](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/)

### Original Motivation

A controller that learns from driving experience must choose both whether the energy buffer should be active and how much work it should do. When the buffer is idle, all of its possible power settings lead to the same immediate choice. The study gives the decision to engage it a separate place in the learning process.

### Lessons Learned

The first decision shapes what the controller can learn about the second. If the controller rarely activates the buffer during a power peak, it gets few opportunities to learn which setting would help in that situation. Counting the power settings tried during those peaks gives a direct measure of the experience available to the second decision.

### What I Would Do Differently Today

For a fixed amount of driving, a useful comparison would record how often the controller encountered a peak, how often it engaged the buffer and which settings it tried. That record would help distinguish limited experience with a decision from a poor choice among settings the controller already knows.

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

Identify the engagement state, active power choices and reward for each table. In the reported comparison, preserve the cycle, hardware and capacity-loss definition before comparing controllers.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2021.103925) for the separation of engagement and power decisions in Q-learning. The abstract compares modeled capacity loss with the baseline strategies. Specify that the upper level selects engagement and the lower level selects power when the buffer is active. The [version used in this guide](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/) gives the relevant details.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2022hierarchicalqlearning`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy consumption and battery aging minimization using a Q-learning strategy for a battery/ultracapacitor electric vehicle](https://doi.org/10.1016/j.energy.2021.120705) (2021).
- [Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning](https://doi.org/10.1016/s0004-3702(99)00052-1) (1999).
- [Reinforcement Learning-Based Energy Management for Hybrid Power Systems: State-of-the-Art Survey, Review, and Perspectives](https://doi.org/10.1186/s10033-024-01026-4) (2024).

## Revision History

This guide was revised on December 14, 2026, using [University of Birmingham research record, journal abstract](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
