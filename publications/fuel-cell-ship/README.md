# Multiple Time Scale Energy Management for a Fuel Cell Ship Propulsion System

## Overview

**How frequently should a ship revise its power schedule?**

Junzhe Shi, Shida Jiang, Ulf Jakob Flø Aarsnes, Dagfinn Nærheim, Scott Moura

Conference paper · 2024 European Control Conference (ECC) · 2024

[Publication record](https://doi.org/10.23919/ecc64448.2024.10591110) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:0EnyYjriUFMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [conference record](https://doi.org/10.23919/ecc64448.2024.10591110) provides the original abstract. The [Berkeley laboratory entry](https://ecal-ucb.github.io/ecal_website/papers/shi2024multiple.html) lists the authors and the page range in the proceedings.

### Author Summary

A ship’s battery can cover brief changes in demand while fuel cells supply steadier power. The study uses two months of container ship data to choose how often a controller should revise fuel cell commands. In the modeled test, increasing the interval from 10 to 100 seconds reduced computation time to one tenth at a 0.24% increase in total cost.

### Research Questions

How much solution quality is lost when decisions are spaced farther apart? Which choices need the fastest update?

### Keywords

The study compares how often to schedule fuel cell stacks and how the battery can cover changes in ship demand between decisions.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Mathematical Optimization and Scheduling](../../research/optimization.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Multi-time-scale scheduling](../by-method.md#multi-time-scale-scheduling) · [Power allocation](../by-method.md#power-allocation) |
| Research problems | Scheduling frequency · Fuel cell dispatch · Fuel and degradation costs |
| Applications | [Fuel cell systems](../by-application.md#fuel-cell-systems) · [Marine propulsion](../by-application.md#marine-propulsion) · [Energy management](../by-application.md#energy-management) |
| Related terms | fuel cells · power scheduling · multiple time scales |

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

![The schedule uses recorded ship demand to compare how often the controller needs to adjust fuel cell power while the battery covers faster changes.](figures/decision.svg)

*The battery covers short changes in ship demand between fuel cell decisions.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Choose the time scale of each decision with its effect on fuel and component wear in mind. Preserve the option to control individual stacks.

### Methodology

The controller plans the next hour from predicted ship demand and the battery and fuel cell states. It can turn each fuel cell stack on or off and choose its power. The battery fills the gap between demand and the scheduled fuel cell output at shorter intervals. Each time the stacks can change power, the controller updates the plan.

### Key Findings

With individual stack control, extending the fuel cell decision interval from 10 to 100 seconds raised modeled total cost by 0.24% and cut computation time to one tenth of its previous value. Figure 11 varies the interval within the same scheduling method.

Table III compares control systems over the hour of demand in Figure 8. The benchmark uses dynamic programming to select a common command for all stacks. The proposed optimizer schedules each stack separately. Its cost includes switching stacks on and off, and it saves the cost of keeping extra stacks at idle.

| Control system | Idling cost (US dollars) | Switching cost (US dollars) | Total cost (US dollars) | Computation time (seconds) |
| --- | --- | --- | --- | --- |
| Common command | 242.9 | 0 | 2,029.3 | 9,492.7 |
| Individual commands every 100 seconds | 0 | 112.9 | 1,771.1 | 69.7 |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the March 2024 conference manuscript. The links lead to the [publication record](https://doi.org/10.23919/ecc64448.2024.10591110).

- [E1](https://doi.org/10.23919/ecc64448.2024.10591110) · File pages 5 to 6, Figure 7 and the rolling schedule
- [E2](https://doi.org/10.23919/ecc64448.2024.10591110) · File page 7, Figures 9 to 11 and Table III

## Understanding the Results

### Intuitive Explanation

A captain can plan around a long steady passage while leaving a faster device to absorb brief variations in demand.

### Examples and Counterexamples

The low demand period in Figures 9 and 10 explains the change in idling cost. Figure 9 gives total fuel cell power over time. In Figure 10 each row represents a stack, the horizontal axis shows time in seconds and the color gives power in kilowatts. A dark blue row at zero power marks a stack that is off while other rows continue to supply power.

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

The ship measurements show when power demand changed and by how much. The authors’ scheduling model estimates cost and records computation time at each decision interval. A second team could compare scheduling methods on the same demand record and check how much each one costs to operate within the time available for a decision.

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

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.23919/ecc64448.2024.10591110)

### Original Motivation

Choosing when to run a fuel cell stack and choosing how much power the battery supplies serve different purposes. The study asks how frequently each decision needs updating when the operator pays for fuel and for wear on both the stacks and the battery.

### Lessons Learned

The [battery in the ship’s power system](https://doi.org/10.23919/ecc64448.2024.10591110) can absorb changes in demand between decisions about which fuel cell stacks to run. I would choose that interval by looking at the largest change the battery must cover before the next decision and the charge it has available at that moment.

### What I Would Do Differently Today

I would shorten the interval when the forecast places the battery near its current or charge limits and lengthen it during steady sailing. I would compare that policy with a fixed interval on the same voyages, including the cost of switching stacks.

## Future Directions

### Unresolved Questions

How much computation could a scheduler save by using longer intervals during steady sailing and shorter intervals near sharp changes in demand? How would this change affect fuel use and battery wear?

### Testable Hypotheses

Compare fixed and demand-dependent intervals on the same trace. The prediction is lower solve time at equal operating cost. A rise in cost or no time saving would challenge it.

### Potential Research Opportunities

A scheduler could select its next decision time from the battery’s remaining ability to absorb a demand change.

## Resources

### Code

The [proceedings paper](https://doi.org/10.23919/ecc64448.2024.10591110) describes the scheduling model. Its decision intervals define when the controller can revise the allocation between energy sources.

### Data

The demand analysis uses the Sealand Balboa record from March 11 to May 20, 2023. Figure 8 shows the hour of demand recorded on March 22 at one-second intervals for the controller comparison. The modeled power system combines ten fuel cell stacks rated at 2,000 kilowatts each with a battery that stores 2,500 kilowatt-hours.

### Reproduction Instructions

Use Figure 6 to see how averaging changes the measured demand profile. Match the test profile in Figure 8 to the interval of low demand in Figures 9 and 10. Read Table III for the controller comparison, then follow the two vertical scales of Figure 11 for cost and computation time as the interval changes.

## Citation

### When to Cite

Cite the [conference paper](https://doi.org/10.23919/ecc64448.2024.10591110) and Figure 11 for the effect of spacing out fuel cell decisions. Use Table III for the comparison that also changes the optimizer and the way stacks share power.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024fuelcellship`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition](https://doi.org/10.1016/j.energy.2021.122752) (2022).
- [A real-time energy management approach with fuel cell and battery competition-synergy control for the fuel cell vehicle](https://doi.org/10.1016/j.apenergy.2023.120667) (2023).
- [Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems](https://doi.org/10.1016/j.apenergy.2025.126257) (2025).

## Revision History

On December 15, 2026, the guide added the separate effects of dispatch timing and stack control on cost and computation. It also explains which quantities come from ship measurements and which come from the scheduling model.

This guide was revised on December 14, 2026, using [European Control Conference, 2024](https://doi.org/10.23919/ecc64448.2024.10591110). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
