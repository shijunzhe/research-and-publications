# Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems

## Overview

**What does a hybrid system gain by controlling each fuel cell stack separately?**

Junzhe Shi, Ulf Jakob Flø Aarsnes, Shengyu Tao, Ruiting Wang, Dagfinn Nærheim, Scott Moura

Journal article · Applied Energy · 2025

[Publication record](https://doi.org/10.1016/j.apenergy.2025.126257) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:Zph67rFs4hoC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Article PDF](../../fulltext/multi-stack-control/article.pdf) · [Page text](../../fulltext/multi-stack-control/article.jsonl)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2310.13208v2) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.apenergy.2025.126257) gives the formal citation.

### Author Summary

A hybrid power system can meet the same demand with different combinations of fuel cell stacks and battery power. Each stack contains fuel cells that generate electricity from hydrogen. The controller chooses which stacks run and how much power each supplies. In the [reported comparison](https://arxiv.org/pdf/2310.13208v2#page=12), controlling the stacks separately reduced total cost by 64.68% and hydrogen use by 22% relative to controlling them together. The cost calculation includes battery aging and the effects of idling and changing stack loads.

### Research Questions

How much does separate control change cost? Can the decisions be obtained quickly enough to use during operation?

### Keywords

The study compares individual and collective control of fuel cell stacks, including the costs of hydrogen and idling. Dynamic programming provides a separate benchmark.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Mathematical Optimization and Scheduling](../../research/optimization.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Mixed-integer quadratic programming](../by-method.md#mixed-integer-quadratic-programming) · [Dynamic programming](../by-method.md#dynamic-programming) |
| Research problems | Fuel cell dispatch · Power allocation · Degradation-aware scheduling |
| Applications | [Fuel cell systems](../by-application.md#fuel-cell-systems) · [Battery systems](../by-application.md#battery-systems) · [Energy management](../by-application.md#energy-management) |
| Related terms | fuel cell stacks · battery degradation · hydrogen consumption · energy scheduling |

## Historical Context

### State of the Field

Fuel cell and battery systems already had ways to divide power between sources. Multiple stacks add a choice inside the fuel cell system itself.

### Prior Work

[Kandidayeni and colleagues (2022)](https://doi.org/10.1016/j.ijhydene.2022.01.064) reviewed how component health enters energy management. [Zou and colleagues (2023)](https://doi.org/10.1016/j.apenergy.2023.120667) considered how a fuel cell and a battery share demand. Multiple stacks create a second allocation decision within the fuel cell system. A controller can leave one stack idle while another supplies power.

### Research Gap

A single command to all stacks prevents the controller from resting some stacks while using others at a more favorable load.

### What Was New at the Time

Individual stack decisions bring idling and load-change losses into the same scheduling problem as battery wear.

## Scientific Contributions

![The controller chooses which fuel cell stacks to run and how much power the battery supplies, accounting for fuel use and component wear.](figures/decision.svg)

*Meeting a power request requires choosing which fuel cell stacks to run and how much power to draw from the battery.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Price the decisions that change wear as well as those that consume hydrogen. Independent stack commands give the optimizer more ways to meet a common load.

### Methodology

The scheduler uses discrete choices for stack operation and continuous choices for power. A mixed-integer quadratic program combines these with a curved cost function. Dynamic programming, which explores sequences of decisions over time, supplies a separate comparison for solution quality and speed.

The two scheduling rules give the optimizer different choices at low demand. With a shared command, all stacks have to run at the same power. With individual commands, the optimizer can concentrate the load on a subset of stacks and leave the others off.

### Key Findings

For the same demand in the reported case, controlling each stack separately reduced total cost by 64.68% and hydrogen use by 22% relative to controlling the stacks together. Total cost includes hydrogen, battery aging and losses associated with idling and changes in stack load.

With individual commands, stacks 1, 2 and 3 supplied the fuel cell power and the other five stayed off. The largest change in Table 6 was the modeled cost of idling, which fell from 5.3798 to 0.0048 US dollars.

The two columns below use the same optimizer. Table 6 reports all costs in US dollars over the test profile. The total includes battery aging, fuel, idling, high loads, changes in load and switching.

| Cost over the test profile (US dollars) | Shared command | Individual commands |
| --- | --- | --- |
| Hydrogen | 1.9014 | 1.4829 |
| Fuel cell idling | 5.3798 | 0.0048 |
| Changes in stack load | 1.6626 | 0.9768 |
| Total including all components | 10.08 | 3.56 |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/abs/2310.13208v2) · Abstract, independent stack decisions
- [E2](https://arxiv.org/pdf/2310.13208v2#page=12) · Abstract for both reductions and page 12, Table 6 and accompanying text for the independent and collective control costs

Page numbers below refer to the [source file](https://arxiv.org/pdf/2310.13208v2) (Journal article on arXiv v2).

- [E3](https://arxiv.org/pdf/2310.13208v2#page=11) · File page 11, Figures 17 and 18 and the active stacks
- [E4](https://arxiv.org/pdf/2310.13208v2#page=12) · File page 12, Figures 19 to 21 and Table 6

## Understanding the Results

### Intuitive Explanation

A kitchen can keep every burner barely lit or use a smaller number at a useful setting. The cost of changing settings also matters.

### Examples and Counterexamples

Figure 20 shows how an operating decision accumulates a cost. At low demand, several lightly loaded stacks can spend time idling. The lower panel tracks the cumulative cost in dollars over time in seconds. The blue curve for collective control climbs while the orange curve for individual control stays close to zero.

### Assumptions

Separate control requires individual commands and credible fuel and degradation cost models. The comparison must preserve the same load and battery constraints.

### Limitations

Different prices for wear and fuel can change which schedule minimizes total cost.

### Common Misinterpretations

The 64.68% comparison concerns control authority. The comparison with dynamic programming concerns computation, a different decision for the system designer.

## Research Evolution

### Publication Timeline

- [2023-10-20](https://arxiv.org/abs/2310.13208v1) · The authors posted the first arXiv version.
- [2025-06-18](https://openalex.org/W4411460558) · OpenAlex gives this date for the journal record.
- [2025-06-23](https://arxiv.org/abs/2310.13208v2) · The arXiv title for v2 is “Online energy management system for a fuel cell/battery hybrid system with multiple fuel cell stacks”.
- [2025-11](https://doi.org/10.1016/j.apenergy.2025.126257) · The paper appears in Applied Energy.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Mei and colleagues (2026)](https://doi.org/10.1109/tte.2026.3710578) considered how to distribute demand when fuel cell stacks differ in health. This gives the controller a reason to distinguish stacks even when they have similar power ratings.

### Independent Validation

The authors compared operating cost and hydrogen consumption for the same power demand. Mei and colleagues studied how differences in stack health affect power allocation. A comparison across health conditions could hold the demand record and the costs of idling and changing load fixed, then measure how much power each stack supplies.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4411460558)

## Relevance Today

### Enduring Contributions

The value of an extra control choice depends on the costs that choice can avoid.

### What Has Changed

The [2026 study of differences in stack health](https://doi.org/10.1109/tte.2026.3710578) explicitly considers unequal aging. The relevant comparison for an operator now includes which stack carries the next load change and how much useful life that stack has left.

### Practical Applications

A power-system engineer can compare collective and individual schedules on an identical load history before adding independent control hardware.

### When to Use This Method

Use the formulation for a hybrid plant with independent stack commands and a planning interval long enough to solve the schedule.

### When Not to Use This Method

Where the hardware accepts only a common command, optimize the aggregate fuel cell and battery split within that restriction.

## Broader Connections

### Connections to Other Fields

A computing cluster faces a similar choice between idling many machines and changing the workload on a smaller active group.

### Connections to My Other Research

The ship study varies how often decisions are made. This paper varies which stacks can receive distinct commands. Those design choices can be considered separately. Read the companion guide to [Multiple Time Scale Energy Management for a Fuel Cell Ship Propulsion System](../fuel-cell-ship/README.md).

### Modern Interpretations

A large saving from independent commands points to the economic value of control authority. That value can be compared with the cost of enabling it.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Journal article on arXiv v2](https://arxiv.org/pdf/2310.13208v2)

### Original Motivation

Meeting a power request can be cheap in hydrogen and expensive in equipment wear. The study asks how the freedom to operate each stack separately affects that trade when a battery can also supply or absorb power.

### Lessons Learned

At low power demand, the first decision is how many fuel cell stacks to run. Even an idling stack contributes to wear. [Figures 17 and 18](https://arxiv.org/pdf/2310.13208v2#page=11) show which stacks carried the load, and [Table 6](https://arxiv.org/pdf/2310.13208v2#page=12) shows that the largest cost reduction came from cutting idling. I would choose the active stacks before dividing the requested power among them.

### What I Would Do Differently Today

I would follow the same stacks over repeated duty cycles. Tracking cumulative operating hours and wear for each unit would show when rotating the active stacks justifies the extra switching cost.

## Future Directions

### Unresolved Questions

Does independent control retain its advantage when the cost assigned to idling falls?

### Testable Hypotheses

Compare the same load with collective and independent commands at each idling price. The prediction is lower total cost under independent control. A tie would remove the economic benefit at that price.

### Potential Research Opportunities

A controller designer could identify the smallest group of independently switchable stacks that retains most of the benefit.

## Resources

### Code

The [public manuscript](https://arxiv.org/abs/2310.13208v2) describes the independent stack commands and the collective baseline. The power balance and cost terms specify what a dispatch implementation has to track.

### Data

The case study uses a power demand profile, limits on battery and stack operation, and costs for hydrogen, battery aging, idling and changes in load.

### Reproduction Instructions

Use Figure 18 to identify the active stacks. Read Figures 19 and 20 for hydrogen and idling over the same seconds. In [Table 6](https://arxiv.org/pdf/2310.13208v2#page=12) compare the middle and right columns for the effect of independent commands. The left and middle columns keep the shared command and change the optimization method.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.apenergy.2025.126257) for independent stack control. The abstract reports the change in hydrogen use. [Table 6](https://arxiv.org/pdf/2310.13208v2#page=12) gives the modeled costs and Figure 20 shows how idling contributes to the total.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2025multistackcontrol`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Towards health-aware energy management strategies in fuel cell hybrid electric vehicles: A review](https://doi.org/10.1016/j.ijhydene.2022.01.064) (2022).
- [A real-time energy management approach with fuel cell and battery competition-synergy control for the fuel cell vehicle](https://doi.org/10.1016/j.apenergy.2023.120667) (2023).
- [SOH-Disparity-Aware Energy Management for Multistack Fuel Cells Using Enhanced Soft Actor-Critic Reinforcement Learning](https://doi.org/10.1109/tte.2026.3710578) (2026).
- [Multiple Time Scale Energy Management for a Fuel Cell Ship Propulsion System](https://doi.org/10.23919/ecc64448.2024.10591110) (2024).

## Revision History

On December 15, 2026, the guide added the active stack schedule and the cost of idling with the optimization method held fixed. It also explains how to test the effect of differences in stack health.

This guide was revised on December 14, 2026, using [arXiv 2310.13208v2](https://arxiv.org/abs/2310.13208v2). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
