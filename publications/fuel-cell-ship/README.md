# Multiple Time Scale Energy Management for a Fuel Cell Ship Propulsion System

## Overview

**How frequently should a ship revise its power schedule?**

Junzhe Shi, Shida Jiang, Ulf Jakob Flø Aarsnes, Dagfinn Nærheim, Scott Moura

Conference paper · 2024 European Control Conference (ECC) · 2024

[Publication record](https://doi.org/10.23919/ecc64448.2024.10591110) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:0EnyYjriUFMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

Read the abstract on the [first page of the proceedings paper](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1). The [publisher record](https://doi.org/10.23919/ecc64448.2024.10591110) supplies the citation.

The [Berkeley laboratory record](https://ecal-ucb.github.io/ecal_website/papers/shi2024multiple.html) provides the conference citation and author order.

### Author Summary

A ship’s power demand changes faster than some of the decisions needed to meet it. Using two months of recorded demand from a container ship, the study compares how often a hybrid system should revise its fuel cell and battery schedule. The results let a planner weigh the time needed to compute a schedule against how close its operating cost comes to the optimum.

### Research Questions

How much solution quality is lost when decisions are spaced farther apart? Which choices need the fastest update?

### Keywords

Search terms include marine propulsion, fuel cells, power scheduling and multiple time scales.

## Historical Context

### State of the Field

Work on hybrid road vehicles already separated quick power demands from decisions about storage use. A vessel with several fuel cell stacks introduces long load histories and individual stack schedules.

### Prior Work

[Shi and colleagues (2022)](https://doi.org/10.1016/j.energy.2021.122752) used recurring driving patterns to select power-sharing rules on a bus. [Zou and colleagues (2023)](https://doi.org/10.1016/j.apenergy.2023.120667) studied the allocation between a fuel cell and battery. A ship can also encounter brief changes in demand superimposed on longer operating periods. The question is how often each decision needs to be revised.

### Research Gap

A fine time grid gives a planner more chances to respond while increasing the number of choices it must consider.

### What Was New at the Time

The schedule’s time resolution becomes a design choice that can be assessed against the same recorded demand.

## Scientific Contributions

![Recorded ship power demand. Choose decision intervals by task. Schedule stacks and battery power.](figures/decision.svg)

*A ship can plan when to run each fuel cell stack and choose its power level at different time intervals.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Choose the time scale of each decision with its effect on fuel and component wear in mind. Preserve the option to control individual stacks.

### Methodology

The authors examine two months of measured container ship demand and compare schedules at different time scales. The objective accounts for fuel use and degradation of the battery and fuel cells.

### Key Findings

The study reports a trade between the computation needed to produce a schedule and its closeness to the optimum. The measured record supplies the demand imposed on the modeled hybrid system.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1) · Abstract, ship demand and stack decisions
- [E2](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1) · Abstract, time scales and computation trade-off

## Understanding the Results

### Intuitive Explanation

A captain can plan around a long steady passage while leaving a faster device to absorb brief variations in demand.

### Examples and Counterexamples

A ship demand trace enters the scheduler and produces a schedule of stack and battery power. A long interval that suits steady sailing may smooth over a short peak near a port.

### Assumptions

A comparison needs the same demand trace, power limits and component cost assumptions across the candidate intervals.

### Limitations

Coarse decisions can obscure short variations that matter to battery power and wear.

### Common Misinterpretations

The two months describe the origin of the load data. The evaluation of the proposed hybrid controller uses that recorded demand.

## Research Evolution

### Publication Timeline

The proceedings title page gives the spelling Dagfinn Nærheim.

- [2024-06-25](https://doi.org/10.23919/ecc64448.2024.10591110) · The paper appears in 2024 European Control Conference (ECC).

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The 2025 paper [Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems](../multi-stack-control/README.md) addresses a related decision. Individual stack decisions bring idling and load-change losses into the same scheduling problem as battery wear.

### Independent Validation

Measurements from the ship establish when power demand changed and by how much. The scheduling model supplies the cost and computation time for each interval. A comparison of scheduling methods would use the same demand record for each method.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4400934939)

## Relevance Today

### Enduring Contributions

The time available to make a decision belongs in the comparison of decision quality.

### What Has Changed

The [multiple-stack study](https://doi.org/10.1016/j.apenergy.2025.126257) adds a choice of which stack supplies a load. This complements the ship study’s choice of when to update a schedule. Comparing the two approaches requires retaining the time resolution of the demand record.

### Practical Applications

A marine system designer can compare solution time with the interval available to act and inspect the corresponding fuel and aging costs.

### When to Use This Method

Use different time scales when the buffer can respond to variations faster than the fuel cell schedule needs to change.

### When Not to Use This Method

Where peaks demand more power than the buffer can supply, preserve the short demand intervals before choosing a coarser schedule.

## Broader Connections

### Connections to Other Fields

Grid operators similarly separate slower generator commitments from the faster balancing needed to meet demand.

### Connections to My Other Research

The multi-stack journal study focuses on independent control authority. The ship study highlights the additional choice of when to revise those commands. Read the companion guide to [Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems](../multi-stack-control/README.md).

### Modern Interpretations

A schedule that is almost optimal when calculated may have little value if the demand has changed by the time it is available.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Conference abstract, ship power demand](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1)

### Original Motivation

Choosing when to run a fuel cell stack and choosing how much power the battery supplies serve different purposes. The study asks how frequently each decision needs updating when the operator pays for fuel and for wear on both the stacks and the battery.

### Lessons Learned

A short peak in demand can require a new fuel cell command when the battery reaches its power limit. Averaging that peak into a longer interval can hide the need to change a stack command. The value of a shorter interval therefore depends on the power available to absorb changes between decisions.

### What I Would Do Differently Today

With a fixed amount of computing time, a planner could allocate shorter intervals to parts of the voyage where demand changes rapidly and longer intervals to steady cruising. Comparing that schedule with a fixed interval on the same recorded voyage would show where a more frequent decision changes fuel use or wear.

## Future Directions

### Unresolved Questions

How much computation could a scheduler save by using longer intervals during steady sailing and shorter intervals near sharp changes in demand? How would this change affect fuel use and battery wear?

### Testable Hypotheses

Compare fixed and demand-dependent intervals on the same trace. The prediction is lower solve time at equal operating cost. A rise in cost or no time saving would challenge it.

### Potential Research Opportunities

A scheduler could select its next decision time from the battery’s remaining ability to absorb a demand change.

## Resources

### Code

The [proceedings paper](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1) describes the scheduling model. Its decision intervals define when the controller can revise the allocation between energy sources.

### Data

The input is two months of container ship demand. The proceedings paper describes the fuel, degradation and scheduling models used with that record.

### Reproduction Instructions

Identify the recorded demand period, hold the stack configuration fixed and compare solution time with the stated objective for each time scale.

Use the measured demand as the input. Read the calculated schedule and its computation time as outputs of the scheduling model. The decision interval determines how often the allocation may change.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.23919/ecc64448.2024.10591110) for the timing of energy management decisions under recorded marine demand. The conference abstract describes the trade between solution time and schedule quality. The measured ship record supplies the load for a modeled power system. The [version used in this guide](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1) gives the relevant details.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024fuelcellship`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition](https://doi.org/10.1016/j.energy.2021.122752) (2022).
- [A real-time energy management approach with fuel cell and battery competition-synergy control for the fuel cell vehicle](https://doi.org/10.1016/j.apenergy.2023.120667) (2023).
- [Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems](https://doi.org/10.1016/j.apenergy.2025.126257) (2025).

## Revision History

This guide was revised on December 14, 2026, using [European Control Conference, 2024](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
