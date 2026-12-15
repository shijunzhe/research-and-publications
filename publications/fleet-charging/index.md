# Electric fleet charging management considering battery degradation and nonlinear charging profile

## Overview

**When is a fast charge worth the wear it adds to a fleet battery?**

Junzhe Shi, Teng Zeng, Scott Moura

Journal article · Energy · 2023

[Publication record](https://doi.org/10.1016/j.energy.2023.129094) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:LkGwnXOMwfcC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.energy.2023.129094) appears in *Energy*. The linked abstract is the source for the reported comparison.

### Author Summary

Fast charging can free a vehicle for another job. The value of that job determines how much additional battery wear and electricity cost the operator can justify. The study schedules work and charging together, accounting for how charging slows as a battery fills. Its fleet case shows how battery condition enters the choice between normal and fast charging and how that choice affects operating profit.

### Research Questions

Which vehicles should work and which should charge? When does the next job justify faster charging?

### Keywords

Search terms include fleet scheduling, battery aging, nonlinear charging and electric robots.

## Historical Context

### State of the Field

Research on remaining charging time had already shown why the last part of a charge needs its own model. A shared charger turns an individual prediction into a constraint on the next vehicle.

### Prior Work

[Schneider and colleagues (2014)](https://doi.org/10.1287/trsc.2013.0490) put recharging stops and time windows into the same routing problem. [Shi and colleagues (2022)](https://doi.org/10.1016/j.est.2022.104132) estimated the time remaining during an individual charging session. A fleet scheduler must also value the next use of the connector and the effect of fast charging on the battery.

### Research Gap

Scheduling with a constant charging rate can promise a departure during the slow final part of a charge. Ignoring wear also hides part of the cost of a fast turnaround.

### What Was New at the Time

The fleet objective includes both the time a connector is occupied and a cost for the battery wear incurred while charging.

## Scientific Contributions

![Jobs, chargers and battery condition. Schedule work and charging together. Value the next available departure.](figures/decision.svg)

*Scheduling charging alongside vehicle assignments reveals how a charging decision affects the next departure.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Represent changes in charging speed and battery wear in a form that a fleet scheduler can use alongside assignments and charger limits.

### Methodology

The authors replace nonlinear relationships with linear approximations. A mixed-integer linear program assigns work and charging modes while tracking energy and capacity constraints. Its objective balances operating income with electricity and aging costs.

### Key Findings

The numerical case study shows how battery health affects fleet operation and how the choice between normal and fast charging enters the profit calculation.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1016/j.energy.2023.129094) · Abstract, linear approximations and scheduling objective
- [E2](https://doi.org/10.1016/j.energy.2023.129094) · Abstract, numerical fleet case and managerial insights

## Understanding the Results

### Intuitive Explanation

The value of a faster charge depends on the job it makes possible and on who needs the connector next.

### Examples and Counterexamples

A dispatcher may have a nearly full vehicle at the connector and another due to depart soon. The scheduler weighs the extra energy the first vehicle could take against the time left for the next one. If a second connector is free, the conflict between those departures disappears. This example illustrates how a shared resource changes the value of a minute of charging.

### Assumptions

The scheduler needs job windows, available connectors, starting charge, battery condition and estimates of charging and aging costs.

### Limitations

An approximation near the transition to slower charging can move a predicted completion across a departure deadline.

### Common Misinterpretations

A higher charging rate improves the fleet objective only when the value of the released time justifies the associated costs.

## Research Evolution

### Publication Timeline

- [2023-09-13](https://openalex.org/W4386700242) · OpenAlex gives this date for the journal record.
- [2023-11](https://doi.org/10.1016/j.energy.2023.129094) · The paper appears in Energy.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Leijon (2025)](https://doi.org/10.1016/j.esr.2025.101641) reviewed how charging choices affect battery aging. The timing of a charge and its rate can therefore enter decisions made on different planning horizons.

### Independent Validation

The fleet study compares schedules for a specified set of jobs and available chargers. Leijon reviews how charging affects battery wear. Comparing schedules on the same jobs and chargers would isolate how the assumed cost of wear changes the choice of charging rate.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4386700242)

## Relevance Today

### Enduring Contributions

The economic value of one vehicle’s charging time can depend on another vehicle’s schedule.

### What Has Changed

The [review of charging and battery aging](https://doi.org/10.1016/j.esr.2025.101641) brings the long-term cost of a fast session into a comparison that a dispatcher might otherwise make in minutes. A scheduling decision can affect both the next departure and the next replacement.

### Practical Applications

A depot manager can compare normal and fast slots for the same workload, tracking missed departures, charger occupancy and net income.

### When to Use This Method

Use the scheduler when multiple vehicles compete for connectors or a charging delay can change the next job.

### When Not to Use This Method

For an isolated vehicle with no shared charger or job conflict, a direct time-to-charge estimate may be enough.

## Broader Connections

### Connections to Other Fields

Shared machine scheduling faces a similar trade between processing speed, tool wear and the value of completing the next order.

### Connections to My Other Research

The single-vehicle estimator explains why a charger can stay occupied longer than planned. Here that delay can propagate to another vehicle and its assigned job. Read the companion guide to [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](../charging-time/README.md).

### Modern Interpretations

A charger reservation has an opportunity cost. Keeping it occupied for one vehicle can prevent a different vehicle from accepting a job.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, fleet scheduling](https://doi.org/10.1016/j.energy.2023.129094)

### Original Motivation

The time a vehicle spends at a charger affects which jobs it can take and when the next vehicle can plug in. The study asks how to allocate that time when the vehicles differ in battery health and the fleet has a limited number of chargers.

### Lessons Learned

The value of another minute at a charger depends on the next departure. A nearly full vehicle may gain little energy in that minute. Giving the slot to a vehicle close to its departure deadline could make an entire job feasible. That is why a charging schedule needs to be evaluated alongside the work schedule.

### What I Would Do Differently Today

A dispatcher facing a delay could compare the next feasible departure under normal and fast charging for both vehicles sharing a connector. Showing the jobs each choice preserves and the extra cost of charging would make the trade visible while a reassignment is still possible.

## Future Directions

### Unresolved Questions

Where does the charging approximation most often alter the assignment?

### Testable Hypotheses

Keep workloads fixed and compare a constant-rate schedule with a schedule that represents the taper. The prediction is fewer missed departures near full charge with the taper. A tie or increase would challenge it.

### Potential Research Opportunities

A dispatcher could attach a value to releasing each connector a few minutes earlier and use it to prioritize uncertain charging sessions.

## Resources

### Code

The [fleet scheduling article](https://doi.org/10.1016/j.energy.2023.129094) describes a model that assigns charging time and accounts for battery wear. The key implementation choice is how charging speed changes as a battery fills.

### Data

The numerical case uses job availability, charger limits and information about battery condition. The scheduling model approximates the nonlinear relationships that describe charging and aging.

### Reproduction Instructions

Begin with the [journal abstract](https://doi.org/10.1016/j.energy.2023.129094) and identify the decisions to assign jobs and choose a charging mode. For a particular schedule, follow an available vehicle from its starting charge to its next departure. Compare the income from feasible jobs with electricity and aging costs. Reconstructing a numerical schedule requires the job windows, connector limits, prices and battery parameters for that case.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2023.129094) for fleet scheduling with charging taper and battery wear. The journal abstract describes a numerical scheduling case with normal and fast charging. A profit comparison needs the job windows, electricity prices and battery aging assumptions.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2023fleetcharging`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](https://doi.org/10.1016/j.est.2022.104132) (2022).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Charging strategies and battery ageing for electric vehicles: A review](https://doi.org/10.1016/j.esr.2025.101641) (2025).

## Revision History

This guide was revised on December 14, 2026, using [Energy, 2023](https://doi.org/10.1016/j.energy.2023.129094). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
