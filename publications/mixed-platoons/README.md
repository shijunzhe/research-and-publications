# Analyzing the impact of mixed vehicle platoon formations on vehicle energy and traffic efficiencies

## Overview

**Where should an automated vehicle sit in a line of human drivers?**

Haoxuan Dong, Junzhe Shi, Weichao Zhuang, Zhaojian Li, Ziyou Song

Journal article · Applied Energy · 2025

[Publication record](https://doi.org/10.1016/j.apenergy.2024.124448) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:3fE2CSJIrl8C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.apenergy.2024.124448) appears in *Applied Energy*. The linked abstract is the source for the reported comparison.

### Author Summary

The position of an automated vehicle in a line of human drivers can change how a speed disturbance travels through the group. The study rearranges the same vehicles and compares energy use and traffic flow under different driving conditions. The preferred order varies with the scenario, so a planner needs to specify the driving conditions and the outcome the formation should improve.

### Research Questions

Which order best serves the whole group? Do energy use and traffic flow favor the same positions?

### Keywords

Search terms include mixed traffic, vehicle platoons, energy efficiency and traffic efficiency.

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

![Same vehicles in different orders. Follow the speed change down the line. Compare energy and traffic outcomes.](figures/decision.svg)

*Changing the order of the same vehicles can change how a speed disturbance travels through the line.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Treat order as a decision variable while holding the composition of the group fixed.

### Methodology

The study represents human and connected automated followers with different models. It compares arrangements under three driving modes using five representative vehicles and examines how the preferred formation changes with group size and the share of automation.

### Key Findings

The authors report that the effect of formation on energy efficiency ranged from 1.24% to 26.27% and the effect on traffic efficiency from 0.49% to 29.47% across the cases. The preferred ordering varied with the scenario.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.apenergy.2024.124448) · Abstract, formation model and driving modes
- [E2](https://doi.org/10.1016/j.apenergy.2024.124448) · Abstract and Highlights, efficiency ranges

## Understanding the Results

### Intuitive Explanation

A speed change travels through the line one following response at a time. Moving a vehicle capable of smoothing that change also moves the point where smoothing begins.

### Examples and Counterexamples

Move an automated follower from the front of a group toward the back. The last vehicle might accelerate more smoothly while vehicles ahead brake more often. Comparing the energy use and traffic flow of the whole group captures both effects.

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

Field experiments show that position in a line can affect fuel use. The formation study ranks entire groups. To compare those rankings, hold the mix of vehicles, driving mode and following rules fixed while changing the order of the vehicles.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, vehicle order](https://doi.org/10.1016/j.apenergy.2024.124448)

### Original Motivation

The share of automated vehicles leaves their positions in the line unspecified. The study asks whether moving an automated follower toward the front or the back changes the way other vehicles respond to the same slowdown.

### Lessons Learned

A vehicle’s position changes how a slowdown reaches the drivers behind it. A small change in speed at the front can prompt several responses along the line. The energy used by the group and the flow of traffic capture the combined effect of those responses.

### What I Would Do Differently Today

For a fixed set of vehicles, it would help to rank the formations separately by total energy use and traffic flow under each driving condition. A change in the preferred order would identify where the planner needs to decide which outcome matters more.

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

Select a group size, automation share and driving mode. Compare orderings within that case and record which measure determines the preferred order. Read the cross-case ranges separately.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.apenergy.2024.124448) for formation effects in modeled mixed platoons. The abstract and highlights give separate ranges for energy efficiency and traffic efficiency. A particular ordering also requires the group composition and driving scenario.

Keep vehicle mix, group size and driving mode together when describing a result. In each scenario the comparison changes the positions of the vehicles. The two ranges describe sensitivity to formation for different performance measures.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `dong2025mixedplatoons`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Energy saving potentials of connected and automated vehicles](https://doi.org/10.1016/j.trc.2018.09.001) (2018).
- [Quantifying Platoon Fuel Savings: 1999 Field Experiments](https://doi.org/10.4271/2001-01-1268) (2001).
- [Integrated power and thermal management for enhancing energy efficiency and battery life in connected and automated electric vehicles](https://doi.org/10.1016/j.apenergy.2025.126213) (2025).
- [A unified adaptive control formulation for safe and high-performance ground vehicle lateral guidance](https://doi.org/10.1177/09544070251387214) (2026).

## Revision History

This guide was revised on December 14, 2026, using [Applied Energy, 2025](https://doi.org/10.1016/j.apenergy.2024.124448). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
