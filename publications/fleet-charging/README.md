# Electric fleet charging management considering battery degradation and nonlinear charging profile

## Overview

**When is a fast charge worth the wear it adds to a fleet battery?**

Junzhe Shi, Teng Zeng, Scott Moura

Journal article · Energy · 2023

[Publication record](https://doi.org/10.1016/j.energy.2023.129094) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:LkGwnXOMwfcC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1016/j.energy.2023.129094) appears in *Energy*.

### Author Summary

An operator earns revenue while a robot works and pays for the electricity and battery wear that make its next job possible. The study schedules those decisions together. In a simulated fleet sharing a charger, the robot with the middle-aged battery worked the longest and earned the most. Its schedule shows how charger access and the rate at which each battery accepts energy shape the value of a job.

### Research Questions

Which vehicles should work and which should charge? When does the next job justify faster charging?

### Keywords

The scheduler uses linear approximations of nonlinear charging and battery aging to assign jobs and charging times to robots that share a charger.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Mathematical Optimization and Scheduling](../../research/optimization.md) |
| Methods | [Mixed-integer linear programming](../by-method.md#mixed-integer-linear-programming) · [Linearization](../by-method.md#linearization) · [Task scheduling](../by-method.md#task-scheduling) |
| Research problems | Fleet charging optimization · Battery degradation costs · Nonlinear charging profiles |
| Applications | [Electric vehicles](../by-application.md#electric-vehicles) · [Fleet operations](../by-application.md#fleet-operations) · [Energy management](../by-application.md#energy-management) |
| Related terms | fleet scheduling · battery aging · electric robots |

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

![The scheduler assigns jobs and charging times together, so the next job and the electricity price both affect which vehicle uses a charger.](figures/decision.svg)

*When electricity prices peak, the fleet can switch the charger to a robot that needs less power.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Represent changes in charging speed and battery wear in a form that a fleet scheduler can use alongside assignments and charger limits.

### Methodology

The scheduler assigns each robot an activity for each five-minute interval of a three-hour shift. A robot can work, return, wait or charge at a normal or fast rate. The model limits how many robots can charge together. It approximates the energy gained and the battery wear in each interval with straight line segments, so a mixed-integer linear program can choose a feasible sequence that maximizes revenue after electricity and wear costs.

### Key Findings

In the simulation with one charger, the robot with the middle-aged battery earned the highest profit. It worked for 100 minutes and used fast charging for 60 minutes.

Table III reports work and charging time during a three-hour shift. The robots shared a charger and earned 100 US dollars per hour of work.

| Robot and battery condition | Work (minutes) | Normal charging (minutes) | Fast charging (minutes) |
| --- | --- | --- | --- |
| 1, beginning of life | 95 | 5 | 55 |
| 2, middle of life | 100 | 0 | 60 |
| 3, end of life | 60 | 20 | 25 |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the September 2023 author manuscript. The links lead to the [publication record](https://doi.org/10.1016/j.energy.2023.129094).

- [E1](https://doi.org/10.1016/j.energy.2023.129094) · File page 5, Figure 3 and constraint 18, with the scheduling horizon on page 8
- [E2](https://doi.org/10.1016/j.energy.2023.129094) · File page 12, Table III and Figures 17 and 18, with the switch at minute 115 in Figures 13 to 16 on page 11

## Understanding the Results

### Intuitive Explanation

The value of a faster charge depends on the job it makes possible and on who needs the connector next.

### Examples and Counterexamples

The price of electricity reaches its peak at minute 115. Robot 1 stops fast charging and waits, while Robot 3 takes the connector at the normal rate. Figures 13 and 15 show the handover. Figure 16 shows why the fleet can pay less for electricity at that instant even as the price rises.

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

The authors compared schedules for a specified set of jobs and available chargers. Leijon reviewed how charging choices affect battery wear. A dispatcher could test the scheduling consequence by changing the assumed cost of wear while holding jobs, charger availability and electricity prices fixed, then comparing the chosen rates and completion times.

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

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1016/j.energy.2023.129094)

### Original Motivation

The time a vehicle spends at a charger affects which jobs it can take and when the next vehicle can plug in. The study asks how to allocate that time when the vehicles differ in battery health and the fleet has a limited number of chargers.

### Lessons Learned

The charger changes hands at the moment electricity reaches its peak price. At [minute 115 in Figures 13 to 16 on page 11](https://doi.org/10.1016/j.energy.2023.129094), Robot 1 stops fast charging and Robot 3 begins charging at the normal rate. The fleet draws less power. For a dispatcher, I would show the handover alongside the electricity price and each robot’s next assignment.

### What I Would Do Differently Today

I would give a dispatcher the option to hold the current reservation or transfer it to the waiting robot. For each choice I would display the next job each robot could finish, the expected energy bill and the wear cost.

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

Start with the battery conditions in Table II and the price trace in Figure 12. Read the action of each robot at minute 115 in Figure 13, then follow its energy level and charging rate in Figures 14 and 15. Use Table III for the single charger schedule and Table IV for the separate case with three chargers.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.energy.2023.129094) for the scheduling formulation. Identify the number of chargers and the task payment when citing the allocation of time in Tables III and IV of the author manuscript.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2023fleetcharging`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](https://doi.org/10.1016/j.est.2022.104132) (2022).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Charging strategies and battery ageing for electric vehicles: A review](https://doi.org/10.1016/j.esr.2025.101641) (2025).

## Revision History

On December 15, 2026, the guide added a comparison of the robots’ schedules and the handover at peak electricity price. It also explains how to compare charging schedules under different assumptions about wear.

This guide was revised on December 14, 2026, using [Energy, 2023](https://doi.org/10.1016/j.energy.2023.129094). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
