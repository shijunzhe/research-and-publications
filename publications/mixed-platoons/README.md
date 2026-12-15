# Analyzing the impact of mixed vehicle platoon formations on vehicle energy and traffic efficiencies

## Overview

**Where should an automated vehicle sit in a line of human drivers?**

Haoxuan Dong, Junzhe Shi, Weichao Zhuang, Zhaojian Li, Ziyou Song

Journal article · Applied Energy · 2025

[Publication record](https://doi.org/10.1016/j.apenergy.2024.124448) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:3fE2CSJIrl8C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.apenergy.2024.124448) appears in *Applied Energy*.

### Author Summary

Two lines of vehicles can contain the same share of automation and consume different amounts of energy. The study varies the order of human-driven and automated vehicles and measures both energy use and travel time. The largest differences in the author draft occur when the vehicle at the front can also change how the entire line accelerates.

### Research Questions

Which order best serves the whole group? Do energy use and traffic flow favor the same positions?

### Keywords

The study compares vehicle orders with the same mix of drivers and distinguishes a change in leader speed from a change in the order of followers.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Car-following models](../by-method.md#car-following-models) · [Dynamic system modeling](../by-method.md#dynamic-system-modeling) · [Formation analysis](../by-method.md#formation-analysis) |
| Research problems | Vehicle platoon formation · Traffic efficiency · Energy efficiency |
| Applications | [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) · [Vehicle dynamics](../by-application.md#vehicle-dynamics) |
| Related terms | mixed traffic · vehicle platoons |

## Historical Context

### State of the Field

Research on connected and automated vehicles had already examined potential energy savings. During a transition to automation, a vehicle must also respond to neighbors with different following behavior.

### Prior Work

[Michaelian and Browand (2001)](https://doi.org/10.4271/2001-01-1268) reported how position and spacing affected fuel use in a field experiment with a line of vehicles. [Vahidi and Sciarretta (2018)](https://doi.org/10.1016/j.trc.2018.09.001) surveyed the energy potential of connectivity and automation. A group that mixes human and automated drivers adds a decision about who follows whom, even when the number of vehicles stays fixed.

### Research Gap

The fraction of automated vehicles leaves their positions unspecified. Those positions determine who reacts to a speed change first.

### What Was New at the Time

The study gives vehicle order a distinct role alongside group size and automation share.

## Scientific Contributions

![The comparison changes the order of the same vehicles and follows each speed change through the group to measure travel and energy use.](figures/decision.svg)

*Changing the order of the same vehicles can change how a speed disturbance travels through the line.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Treat order as a decision variable while holding the composition of the group fixed.

### Methodology

The study represents human and connected automated followers with different models. It compares arrangements under three driving modes using five representative vehicles and examines how the preferred formation changes with group size and the share of automation.

The simulation keeps the group size and automated vehicle count fixed while changing the order. Each follower responds to the vehicle immediately ahead. In Case A either type of leader accelerates freely. In Case B an automated leader follows a planned speed curve while a human leader drives freely. In Case C both types of leader follow the same recorded trajectory.

### Key Findings

The journal article reports that the effect of formation on energy efficiency ranged from 1.24% to 26.27% and the effect on traffic efficiency from 0.49% to 29.47% across the cases. The preferred ordering varied with the scenario.

In the July 2023 draft, changing the order had the largest effect on travel time in Case B, where changing the leader could also change the speed profile.

Figures 23 to 25 in that draft give the following ranges across group sizes and automation shares. Each percentage measures the gap between the best and worst orders relative to the energy or travel time of the worst order.

| Leader rule in the July 2023 simulations | Energy use gap between orders | Travel time gap between orders |
| --- | --- | --- |
| A, free acceleration | 1.22% to 7.47% | 0.61% to 3.63% |
| B, leader type sets speed rule | 17.71% to 22.33% | 18.52% to 28.37% |
| C, recorded trajectory | 1.14% to 7.64% | 0.49% to 1.94% |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.apenergy.2024.124448) · Abstract, formation model and driving modes
- [E2](https://doi.org/10.1016/j.apenergy.2024.124448) · Abstract and Highlights, efficiency ranges

The page numbers refer to the July 2023 author draft. The links lead to the [publication record](https://doi.org/10.1016/j.apenergy.2024.124448).

- [E3](https://doi.org/10.1016/j.apenergy.2024.124448) · File page 9, Section 5, leader behavior in Cases A, B and C
- [E4](https://doi.org/10.1016/j.apenergy.2024.124448) · File pages 15 to 16, Equations 15 and 16 and Figures 23 to 25

## Understanding the Results

### Intuitive Explanation

A speed change travels through the line one following response at a time. Moving a vehicle capable of smoothing that change also moves the point where smoothing begins.

### Examples and Counterexamples

In Figure 24, choose a group size on the horizontal axis and an automated vehicle count on the vertical axis. The green panel shows the gap in energy consumption and the blue panel shows the gap in travel time. Moving to the same position in Figure 25 fixes the leader’s trajectory and exposes the contribution of the following order.

### Assumptions

A comparison requires the same group size, vehicle mix and driving mode. The following laws determine how disturbances travel.

### Limitations

A formation chosen for a stable line can lose its meaning when vehicles enter or leave the group frequently.

### Common Misinterpretations

The reported ranges describe how much the ordering of vehicles affects energy efficiency and traffic flow across scenarios. Within each comparison, the group size, mix of vehicles and driving mode stay fixed.

## Research Evolution

### Publication Timeline

- [2024-09-17](https://openalex.org/W4402567898) · OpenAlex gives this date for the journal record.
- [2025-01](https://doi.org/10.1016/j.apenergy.2024.124448) · The paper appears in Applied Energy.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Li and colleagues (2025)](https://doi.org/10.1016/j.apenergy.2025.126213) examined how power and temperature can be managed together in connected vehicles. This adds a component-level perspective to the energy demands of driving in formation.

### Independent Validation

Michaelian and Browand measured how position and spacing affected fuel use in a line of vehicles. The formation study compares the energy use of the entire group. An independent test of the proposed rankings could change the order of the vehicles while keeping the fleet, the driving mode and the following rules fixed.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4402567898)

## Relevance Today

### Enduring Contributions

Position can matter as much as the capability of an individual participant.

### What Has Changed

The [study of integrated power and thermal management](https://doi.org/10.1016/j.apenergy.2025.126213) adds a way to examine how a vehicle supplies the power a formation demands. Comparing formations still requires a common vehicle mix and driving mode.

### Practical Applications

A fleet planner can compare feasible lineups under the same demand and keep the group energy and traffic rankings separate.

### When to Use This Method

Compare formations when the operator can influence the order and hold the vehicle mix fixed.

### When Not to Use This Method

For a network with frequent merges, begin with a model that includes entry, exit and lane changes.

## Broader Connections

### Connections to Other Fields

Production lines also transmit delays downstream. Rearranging a buffer can change throughput even when the number of stations stays fixed.

### Connections to My Other Research

The lateral guidance paper studies deviation within a vehicle maneuver. Following models add interactions between vehicles and therefore require a group-level outcome. Read the companion guide to [A unified adaptive control formulation for safe and high-performance ground vehicle lateral guidance](../lateral-guidance/README.md).

### Modern Interpretations

A dispatch rule can be evaluated by following a disturbance through the line and identifying the position where it grows or fades.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1016/j.apenergy.2024.124448)

### Original Motivation

The share of automated vehicles leaves their positions in the line unspecified. The study asks whether moving an automated follower toward the front or the back changes the way other vehicles respond to the same slowdown.

### Lessons Learned

To isolate the effect of follower order, the leader must follow the same speed profile in each comparison. Moving a different vehicle to the front can change the slowdown that every follower experiences. I use the [leader rules on page 9 of the July 2023 draft](README.md#methodology) to interpret travel times in Cases A, B and C.

### What I Would Do Differently Today

I would rearrange the followers behind a leader that repeats a recorded speed profile. Then I would let each new leader choose its own speed and compare travel time and energy use for the whole group. The change in the ranking would show how much the preferred order depends on the leader’s behavior.

## Future Directions

### Unresolved Questions

Can an arrangement that saves energy also preserve traffic performance after a change in driving mode?

### Testable Hypotheses

Keep vehicle identities fixed and compare orderings across modes. A stable joint winner would support transfer. A reversal on either measure would reject universal transfer for those modes.

### Potential Research Opportunities

A fleet dispatcher could use a set of feasible energy and traffic trade-offs when a single ranking hides competing goals.

## Resources

### Code

The [formation model](https://doi.org/10.1016/j.apenergy.2024.124448) distinguishes the rules used by human and automated drivers. The vehicle order selects which rule receives the speed and spacing information from the vehicle ahead.

### Data

The model uses representative vehicle types, driving modes and following rules. The case definitions determine which arrangements can be compared.

### Reproduction Instructions

Use the car-following rules in Figure 4 and Table 2 to identify how each adjacent pair responds. Select a group size and an automation count common to Figures 23 to 25. Within each panel, compare the best and worst orders for the same outcome using Equations 15 and 16.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.apenergy.2024.124448) for the published ranges of energy and traffic efficiency. The case breakdown in this guide follows Figures 23 to 25 of the July 2023 author draft. For a specific formation, give the group size, the share of automated vehicles and the rule that determines the leader’s speed.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `dong2025mixedplatoons`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy saving potentials of connected and automated vehicles](https://doi.org/10.1016/j.trc.2018.09.001) (2018).
- [Quantifying Platoon Fuel Savings: 1999 Field Experiments](https://doi.org/10.4271/2001-01-1268) (2001).
- [Integrated power and thermal management for enhancing energy efficiency and battery life in connected and automated electric vehicles](https://doi.org/10.1016/j.apenergy.2025.126213) (2025).
- [A unified adaptive control formulation for safe and high-performance ground vehicle lateral guidance](https://doi.org/10.1177/09544070251387214) (2026).

## Revision History

On December 15, 2026, the guide added the leader rules and the case comparisons in the July 2023 draft. It also explains how to compare formation rankings with measurements on a line of vehicles.

This guide was revised on December 14, 2026, using [Applied Energy, 2025](https://doi.org/10.1016/j.apenergy.2024.124448). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
