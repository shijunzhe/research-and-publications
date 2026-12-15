# Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition

## Overview

**How can a bus use a different power rule for stop-and-go traffic without solving a full trip plan on board?**

Junzhe Shi, Bin Xu, Yimin Shen, Jingbo Wu

Journal article · Energy · 2022

[Publication record](https://doi.org/10.1016/j.energy.2021.122752) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:YsMSGLbcyi4C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.energy.2021.122752) appears in *Energy*.

### Author Summary

An electric bus can prepare for a burst of acceleration by choosing how to draw power from its battery and supercapacitor. This study uses a traffic forecast to select a rule prepared for a similar driving pattern. On the simulated bus cycle, the combined cost of electricity and battery wear fell by 13.89% against a fixed rule and by 6.81% against a controller using recent driving history.

### Research Questions

Can recurring patterns of movement select useful power rules? What happens to energy and aging cost when those rules change?

### Keywords

The study compares power allocation based on a traffic forecast, recent driving history and a fixed rule on the same simulated bus cycle.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Machine Learning and Deep Learning](../../research/machine-learning.md) · [Mathematical Optimization and Scheduling](../../research/optimization.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Clustering](../by-method.md#clustering) · [Dynamic programming](../by-method.md#dynamic-programming) · [Rule extraction](../by-method.md#rule-extraction) |
| Research problems | Driving pattern recognition · Power allocation |
| Applications | [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) · [Electric vehicles](../by-application.md#electric-vehicles) · [Energy management](../by-application.md#energy-management) |
| Related terms | electric city buses · driving patterns · battery wear · supercapacitors |

## Historical Context

### State of the Field

Dynamic programming could already find efficient power allocations for a known trip. Real traffic changes, and solving the full sequence repeatedly demands computation.

### Prior Work

[Moura and colleagues (2011)](https://doi.org/10.1109/tcst.2010.2043736) treated future driving demand as uncertain when allocating power in a hybrid vehicle. [Song and colleagues (2015)](https://doi.org/10.1016/j.apenergy.2014.11.020) studied optimal use of hybrid storage. A bus on a repeated route offers another option. Recognizing the current pattern can select a prepared control rule while the vehicle is moving.

### Research Gap

A fixed rule is easy to run on the vehicle but responds in the same way to trips with very different patterns of stops and accelerations.

### What Was New at the Time

A recurring pattern selects a prepared decision rule, keeping the immediate calculation small.

## Scientific Contributions

![The controller matches the next 300 seconds of predicted traffic to a driving pattern and applies the corresponding power rule.](figures/decision.svg)

*The bus uses a traffic forecast to choose how the battery and supercapacitor will share power.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

The bus can use a small library of power rules during a trip because the expensive search for a good power split takes place in advance. The forecast identifies which rule to use next.

### Methodology

The authors group driving segments into sixteen patterns using ten features of vehicle motion. For each representative segment, the authors use dynamic programming to compare how each power choice affects the cost of the rest of the drive. Each pattern receives a rule the bus can apply during operation. The controller with cloud assistance selects a pattern using the forecast for the next 300 seconds. The controller using local history looks back 100 seconds.

### Key Findings

The controller with a traffic forecast reduced the combined cost of electricity and battery wear by 13.89% relative to a fixed rule and by 6.81% relative to recognition using past motion.

| Rule selection on the simulated bus cycle | Information available to the controller | Total electricity and wear cost (US dollars) |
| --- | --- | --- |
| Fixed rule | Same rule throughout the cycle | 2.6117 |
| Recognition using history | Previous 100 seconds | 2.4132 |
| Recognition using a forecast | Next 300 seconds from the cloud | 2.2489 |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the journal proof. The links lead to the [publication record](https://doi.org/10.1016/j.energy.2021.122752).

- [E1](https://doi.org/10.1016/j.energy.2021.122752) · File page 6, Pattern selection and the prediction window, with the comparison controllers on pages 7 and 8
- [E2](https://doi.org/10.1016/j.energy.2021.122752) · File page 8, Costs of the three strategies and Figure 12 on page 10

## Understanding the Results

### Intuitive Explanation

A bus approaching a series of stops may still be cruising at a steady speed. A forecast can select a rule for repeated changes in power demand while the recent speed history still describes steady travel.

### Examples and Counterexamples

Figure 12 traces cumulative cost through the drive. The green line uses the forecast, the blue line uses past motion and the red line follows the fixed rule. Figure 14 identifies the patterns selected by each recognizer. A change of pattern matters when it changes how much power the battery supplies on the next acceleration.

### Assumptions

The group centers must cover the operating patterns encountered on the route. The power rules also depend on the characteristics of the storage devices.

### Limitations

An outdated forecast can keep the bus on a rule for steady travel after traffic has changed. Figure 16 examines how delayed and interrupted updates affect cost.

### Common Misinterpretations

The 13.89% saving combines the cost of electricity and the value assigned to battery aging. The comparison uses the conventional rule as its baseline.

## Research Evolution

### Publication Timeline

- [2021-11-25](https://openalex.org/W3215576994) · OpenAlex gives this date for the journal record.
- [2022-03](https://doi.org/10.1016/j.energy.2021.122752) · The paper appears in Energy.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Lipu and colleagues (2024)](https://doi.org/10.3390/vehicles6010002) surveyed artificial intelligence methods for electric vehicle battery management. Pattern recognition is one way to make a learned decision available during a trip.

### Independent Validation

The authors’ simulation compared the combined cost of electricity and battery aging with the cost under a fixed rule. A separate evaluation could record each driving pattern, the power rule selected for it and the resulting commands. A change in the label matters to the cost when it changes how the bus draws power from storage.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W3215576994)

## Relevance Today

### Enduring Contributions

Two patterns are worth separating when they lead to different useful decisions.

### What Has Changed

The [survey of artificial intelligence in battery management](https://doi.org/10.3390/vehicles6010002) places learning in a wider set of battery tasks. In this bus example, the learned pattern determines which prepared rule runs, so the energy and wear costs still have to be read at the vehicle level.

### Practical Applications

A transit operator with repeated routes can compare an existing fixed rule with prepared pattern-specific rules on the same trips.

### When to Use This Method

Use a library of power rules when driving patterns recur and the bus receives a forecast early enough to prepare for a change in demand.

### When Not to Use This Method

For highly unusual routes, inspect the distance to known patterns before relying on a forced category assignment.

## Broader Connections

### Connections to Other Fields

Industrial machines also alternate between recurring duty patterns. A library of prepared settings can be useful when transitions are observable.

### Connections to My Other Research

The supervised study starts from labeled cycles. This bus study forms its groups from the measured features, which makes the meaning of each group part of interpretation. Read the companion guide to [A Study of Vehicle Driving Condition Recognition Using Supervised Learning Methods](../driving-conditions/README.md).

### Modern Interpretations

A learned category can be judged by how consistently it calls for a particular power split, even if its descriptive label seems imprecise.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1016/j.energy.2021.122752)

### Original Motivation

Detailed trip planning can use future demand to choose how to share power. A bus in service has to act with the information already available. The study asks how to turn the decisions from planned trips into rules that the bus can select as traffic changes.

### Lessons Learned

For a bus that already recognizes driving patterns from recent motion, I want to know how much a forecast adds. In the [simulation on page 8](https://doi.org/10.1016/j.energy.2021.122752), adding a forecast reduced the cost of electricity and battery wear by 6.81% relative to local recognition. The 13.89% reduction compares the forecast controller with a fixed rule. An operator can choose the comparison that matches the equipment on the bus.

### What I Would Do Differently Today

I would keep the available control rules fixed and vary how far ahead a forecast looks and how long ago it arrived. When the bus moves from steady travel to frequent stops, I would compare the costs of the rules selected with fresh and older forecasts.

## Future Directions

### Unresolved Questions

How much does selecting the wrong pattern cost when the underlying rules stay fixed?

### Testable Hypotheses

Compare recognized labels with a reference assignment while keeping the same rules. A larger cost gap during rapid transitions would support the prediction. An unchanged or smaller gap would challenge it.

### Potential Research Opportunities

A smaller library could combine patterns that repeatedly lead to the same power allocation.

## Resources

### Code

The [method description](https://doi.org/10.1016/j.energy.2021.122752) separates the preparation of the rules from the choice made on board. An implementation needs the driving features used to identify the pattern and the power rule associated with each pattern.

### Data

The evaluation combines driving segments, group assignments and a simulated battery and supercapacitor bus. The conventional rule supplies the comparison.

### Reproduction Instructions

Use Figure 8 to identify the representative power profiles and Table 2 to see how a rule is assigned. Compare the three strategies on the speed trace in Figure 11. Read cumulative costs at the end of Figure 12 and use Figure 14 to locate intervals where the recognizers assigned different patterns.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2021.122752) for the cost of matching a prepared power rule to traffic conditions. Use the fixed rule as the reference for 13.89% and the controller using recent history as the reference for 6.81%.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022busdrivingpatterns`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Optimization for a hybrid energy storage system in electric vehicles using dynamic programing approach](https://doi.org/10.1016/j.apenergy.2014.11.020) (2015).
- [A Stochastic Optimal Control Approach for Power Management in Plug-In Hybrid Electric Vehicles](https://doi.org/10.1109/tcst.2010.2043736) (2011).
- [Artificial Intelligence Approaches for Advanced Battery Management System in Electric Vehicle Applications: A Statistical Analysis towards Future Research Opportunities](https://doi.org/10.3390/vehicles6010002) (2024).
- [A Study of Vehicle Driving Condition Recognition Using Supervised Learning Methods](https://doi.org/10.1109/tte.2021.3127194) (2022).

## Revision History

On December 15, 2026, the guide added the two information windows and the cost of each control strategy. It also explains how an independent study could follow a driving label into a control decision.

This guide was revised on December 14, 2026, using [Energy, 2022](https://doi.org/10.1016/j.energy.2021.122752). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
