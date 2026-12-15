# Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition

## Overview

**How can a bus use a different power rule for stop-and-go traffic without solving a full trip plan on board?**

Junzhe Shi, Bin Xu, Yimin Shen, Jingbo Wu

Journal article · Energy · 2022

[Publication record](https://doi.org/10.1016/j.energy.2021.122752) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:YsMSGLbcyi4C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.energy.2021.122752) appears in *Energy*. The linked abstract is the source for the reported comparison.

### Author Summary

A bus can adapt to changing traffic without planning the entire trip on board. The method groups similar driving patterns in advance and prepares a rule for sharing power between a battery and a supercapacitor, which handles short bursts of power. The bus selects a rule from its recent speed and acceleration. In simulation, the combined cost of electricity and battery aging fell by 13.89% relative to the conventional rule used for comparison.

### Research Questions

Can recurring patterns of movement select useful power rules? What happens to energy and aging cost when those rules change?

### Keywords

Search terms include electric city buses, driving patterns, clustering, battery wear and supercapacitors.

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

![Recent speed and acceleration. Identify a familiar driving pattern. Select a power-sharing rule.](figures/decision.svg)

*A bus uses its recent speed and acceleration to recognize the driving pattern and choose how to share power.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Move the work of finding good decisions into preparation. At run time the vehicle can match recent motion to a known pattern and use the associated rule.

### Methodology

The study represents driving segments with ten features and groups them into sixteen patterns using a clustering method that assigns similar observations to a common center. Dynamic programming supplies power decisions from which the authors extract rules for the battery and supercapacitor.

### Key Findings

The simulation reports a 13.89% reduction in combined electricity and battery aging cost relative to the conventional rule-based method. The comparison includes both the recognition step and the rules used after recognition.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.energy.2021.122752) · Abstract and Figure 1, pattern recognition and rule extraction
- [E2](https://doi.org/10.1016/j.energy.2021.122752) · Highlights and abstract, conventional rule comparison

## Understanding the Results

### Intuitive Explanation

A delivery driver might plan differently for a sequence of short stops than for a long uninterrupted segment. Grouping recent motion gives the controller a way to make a similar distinction.

### Examples and Counterexamples

Recent vehicle movement enters the recognizer. Its output selects a power-sharing rule. If two patterns select the same power split, the bus draws the same power from each device at that instant.

### Assumptions

The group centers must cover the operating patterns encountered on the route. The power rules also depend on the characteristics of the storage devices.

### Limitations

An abrupt change in traffic may occur before a window of recent movement reflects it.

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

The simulation compares the combined cost of electricity and battery aging with the cost under a conventional rule. A second evaluation would need both the driving labels and the power rules they select. The power commands determine how much energy the bus uses and how hard it works the battery.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W3215576994)

## Relevance Today

### Enduring Contributions

Two patterns are worth separating when they lead to different useful decisions.

### What Has Changed

The [survey of artificial intelligence in battery management](https://doi.org/10.3390/vehicles6010002) places learning in a wider set of battery tasks. In this bus example, the learned pattern determines which prepared rule runs, so the energy and wear costs still have to be read at the vehicle level.

### Practical Applications

A transit operator with repeated routes can compare an existing fixed rule with prepared pattern-specific rules on the same trips.

### When to Use This Method

Use the pattern library when recent movement identifies the operating regime before a power decision is due.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, cost of power sharing](https://doi.org/10.1016/j.energy.2021.122752)

### Original Motivation

Detailed trip planning can use future demand to choose how to share power. A bus in service has to act with the information already available. The study asks how to turn the decisions from planned trips into rules that the bus can select as traffic changes.

### Lessons Learned

The value of recognizing a driving pattern lies in the power decision it changes. If two patterns call for the same split between the battery and the supercapacitor, confusing them may have little effect on cost. The comparison with a fixed rule captures what recognition and rule selection achieve together.

### What I Would Do Differently Today

To decide whether to improve the recognizer or the rules, a comparison could select from the same rules twice. One selection would use recent driving history and the other would use the pattern identified from the recorded trip. The cost difference would show how much is at stake in choosing the right rule on time.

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

Trace the movement features through grouping and rule extraction. Keep the same route, storage hardware and battery aging price when reading the comparison with the conventional rule.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2021.122752) for pattern-dependent power sharing in a simulated electric bus. Use the abstract and highlights for the combined electricity and aging cost of the full strategy against a conventional rule in simulation.

For recognition accuracy as a separate outcome, see the [driving condition study](../driving-conditions/README.md#key-findings). A cost comparison requires both a predicted label and the rule applied after that prediction.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022busdrivingpatterns`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Optimization for a hybrid energy storage system in electric vehicles using dynamic programing approach](https://doi.org/10.1016/j.apenergy.2014.11.020) (2015).
- [A Stochastic Optimal Control Approach for Power Management in Plug-In Hybrid Electric Vehicles](https://doi.org/10.1109/tcst.2010.2043736) (2011).
- [Artificial Intelligence Approaches for Advanced Battery Management System in Electric Vehicle Applications: A Statistical Analysis towards Future Research Opportunities](https://doi.org/10.3390/vehicles6010002) (2024).
- [A Study of Vehicle Driving Condition Recognition Using Supervised Learning Methods](https://doi.org/10.1109/tte.2021.3127194) (2022).

## Revision History

This guide was revised on December 14, 2026, using [Energy, 2022](https://doi.org/10.1016/j.energy.2021.122752). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
