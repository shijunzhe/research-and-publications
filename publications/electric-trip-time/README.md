# The Nature and Strategy of Minimizing the Total Travel Time for Long-Distance Driving of an EV

## Overview

**Why might a longer route get an electric vehicle to its destination sooner?**

Junzhe Shi, Teng Zeng, Scott Moura

Journal article · IEEE Transactions on Transportation Electrification · 2024

[Publication record](https://doi.org/10.1109/tte.2024.3365009) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:UebtZRa9Y70C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1109/tte.2024.3365009) appears in *IEEE Transactions on Transportation Electrification*.

### Author Summary

A shorter charging stop can justify another stop later in the trip. This route planner weighs driving time, detours and the rate at which the battery accepts energy. In the simulated cross-country trip, accounting for the slowdown near full charge produced a faster itinerary with more stops. The study also reports a separate schedule that follows posted speed limits.

### Research Questions

Which stops minimize total time? How do road conditions and time spent charging change the preferred itinerary?

### Keywords

The study compares charging curves and constant charging power when planning driving speeds and charging stops together.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Mathematical Optimization and Scheduling](../../research/optimization.md) |
| Methods | [Mixed-integer linear programming](../by-method.md#mixed-integer-linear-programming) · [Route planning](../by-method.md#route-planning) · [Charging time prediction](../by-method.md#charging-time-prediction) |
| Research problems | Travel time minimization · Charging stop selection |
| Applications | [Electric vehicles](../by-application.md#electric-vehicles) · [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) |
| Related terms | trip planning · route optimization |

## Historical Context

### State of the Field

Earlier route planners had already combined road selection with charging navigation. Vehicle-specific charging behavior adds a decision about how much energy to take at each stop.

### Prior Work

[Schneider and colleagues (2014)](https://doi.org/10.1287/trsc.2013.0490) studied routes with time windows and recharging stations. [Yang and colleagues (2017)](https://doi.org/10.1109/tii.2017.2682960) incorporated information collected from road users into charging navigation. For a driver comparing two trips, the decision depends on how a stop changes the time of arrival at the destination.

### Research Gap

A longer route can take less time if it reduces the time spent charging.

### What Was New at the Time

The planner evaluates a charging stop through its effect on arrival time for the whole route.

## Scientific Contributions

![The planner compares driving and charging time along feasible routes before selecting an itinerary.](figures/decision.svg)

*The quickest feasible trip depends on time spent charging as well as time spent driving.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Treat the charging stop and its duration as part of choosing the route. A change in the next road segment also changes how much energy is needed before departure.

### Methodology

The planner divides a road route into segments and locates nearby charging stations. For each stop it estimates the detour and the battery charge on arrival. Subtracting the time at the arrival charge from the time at the departure charge on the cumulative charging curve gives the dwell time. A mixed-integer linear program chooses speeds and stops together because driving faster can bring the next charge forward.

### Key Findings

In the high-speed simulation, using a charging curve that slows as the battery fills gave a trip time of 37.61 hours. With charging power fixed at 159.9 kilowatts, the plan made fewer stops and took 40.43 hours.

The authors report a separate time of 46 hours and 11 minutes when the planner observes the posted speed limits. Figure 16 then varies how far apart the route points are, which changes the set of stations available to the planner.

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the author manuscript of the road trip study. The links lead to the [publication record](https://doi.org/10.1109/tte.2024.3365009).

- [E1](https://doi.org/10.1109/tte.2024.3365009) · File page 7, Figures 4 to 6 and the charging approximation in Figure 7 on page 10
- [E2](https://doi.org/10.1109/tte.2024.3365009) · File pages 13 to 14, Figures 12, 15 and 16 and the speed limits comparison

## Understanding the Results

### Intuitive Explanation

A short detour can save time if it replaces a long wait for the last part of a charge with a faster stop along the route.

### Examples and Counterexamples

Figure 15 shows departures clustering near the upper charge limit in the constant-power case. At a fixed rate, staying longer avoids a later detour without a penalty for a nearly full battery. In Figure 12 the charging rate falls at high charge, so the planner can save time by leaving sooner and charging again later.

### Assumptions

The energy model, road constraints and station data must describe the actual vehicle and route.

### Limitations

Unexpected queues can reverse the ranking of two otherwise feasible plans.

### Common Misinterpretations

The predicted trip time combines driving and charging along the proposed itinerary. The reference time comes from the journey the authors used for comparison.

## Research Evolution

### Publication Timeline

- [2024-02-09](https://openalex.org/W4391697100) · OpenAlex gives this date for the journal record.
- [2024-12](https://doi.org/10.1109/tte.2024.3365009) · The paper appears in IEEE Transactions on Transportation Electrification.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The [citation index](https://api.openalex.org/works?filter=cites:W4391697100) lists later papers that refer to the route study. For any later comparison of travel times, first check whether it includes both waiting at a station and time spent charging. Those choices change which itinerary can finish first.

### Independent Validation

The authors compared a simulated itinerary with the travel time of an actual journey. A field test of the proposed itinerary could record driving time, time spent waiting for a connector and time spent charging between the same endpoints. Those measurements would show which parts of the trip account for the difference in total time.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4391697100)

## Relevance Today

### Enduring Contributions

Time spent at a stop has to be valued against the rest of the journey.

### What Has Changed

The [fleet scheduling study](https://doi.org/10.1016/j.energy.2023.129094) shows why elapsed time has a different value when a charger is shared. Finishing a stop earlier frees the connector for the next vehicle in line.

### Practical Applications

A delivery planner can compare legal itineraries with the same origin, destination and energy reserve while updating station availability.

### When to Use This Method

Use the formulation when both route and charging choices are flexible and the station data cover the trip.

### When Not to Use This Method

When queue times dominate and vary widely, compare arrival-time ranges under different waiting assumptions.

## Broader Connections

### Connections to Other Fields

Delivery routing with loading docks also couples travel decisions to the time spent at facilities.

### Connections to My Other Research

The charging-time estimator addresses the duration of a stop. The route planner uses that type of estimate when comparing complete itineraries. Read the companion guide to [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](../charging-time/README.md).

### Modern Interpretations

A useful itinerary can identify the specific delay that would justify changing stops as updated station information arrives.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1109/tte.2024.3365009)

### Original Motivation

A driver choosing a route also chooses which charging stations are within reach. The study asks how to minimize the time to the destination when the charge left on arrival at a station affects how long the next stop will take.

### Lessons Learned

Counting stops would have led me to prefer the slower itinerary in the [charging model comparison](https://doi.org/10.1109/tte.2024.3365009). The deciding quantity is the time spent gaining the last part of a charge relative to driving to another station and plugging in again.

### What I Would Do Differently Today

I would show the driver how long the next station could keep the car waiting before charging longer at the current stop becomes faster. I would update that comparison as the queue and the predicted charge on arrival change.

## Future Directions

### Unresolved Questions

Which charging-time errors are large enough to change the preferred route?

### Testable Hypotheses

Compare a fixed-speed charging approximation with a vehicle-specific curve using identical routes. The prediction is fewer itinerary ranking errors with the curve. Equal or more errors would challenge it.

### Potential Research Opportunities

A planner could highlight the station whose availability matters most to the arrival window.

## Resources

### Code

The [route-planning paper](https://doi.org/10.1109/tte.2024.3365009) describes how an itinerary combines road segments and charging stops. The time assigned to each stop links the charging calculation to the route search.

### Data

The case study combines route information, road-dependent energy estimates, a charging model and a recorded reference travel time.

### Reproduction Instructions

Use the arrival and departure levels in Figure 12 to identify the interval on the charging curve in Figure 6. Read the stop time in Figure 13 and the detour in Figure 14. Compare Figure 15 at the same route spacing before examining the spacing study in Figure 16.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tte.2024.3365009) for joint speed and charging decisions. For the travel times, distinguish the charging model comparison from the speed-limited itinerary and from the recorded drive used as a reference.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024electrictriptime`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric Vehicle Route Selection and Charging Navigation Strategy Based on Crowd Sensing](https://doi.org/10.1109/tii.2017.2682960) (2017).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](https://doi.org/10.1016/j.est.2022.104132) (2022).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

On December 15, 2026, the guide added the charging curve comparison and the separate speed-limited trip. It also explains how to separate driving, waiting and charging on an actual trip.

This guide was revised on December 14, 2026, using [IEEE Transactions on Transportation Electrification, 2024](https://doi.org/10.1109/tte.2024.3365009). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
