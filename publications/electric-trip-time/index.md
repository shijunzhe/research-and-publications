# The Nature and Strategy of Minimizing the Total Travel Time for Long-Distance Driving of an EV

## Overview

**Why might a longer route get an electric vehicle to its destination sooner?**

Junzhe Shi, Teng Zeng, Scott Moura

Journal article · IEEE Transactions on Transportation Electrification · 2024

[Publication record](https://doi.org/10.1109/tte.2024.3365009) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:UebtZRa9Y70C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1109/tte.2024.3365009) appears in *IEEE Transactions on Transportation Electrification*. The linked abstract is the source for the reported comparison.

### Author Summary

A longer drive can lead to an earlier arrival if it takes an electric vehicle to a faster charger. The planner chooses a route and charging stops together, using the energy each road segment requires and the time needed to recharge. In the cross-country case study, the simulated itinerary took less time than the real trip used for comparison.

### Research Questions

Which stops minimize total time? How do road conditions and time spent charging change the preferred itinerary?

### Keywords

Search terms include electric vehicles, trip planning, charging time and route optimization.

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

![Road options and available chargers. Combine driving and charging time. Choose a feasible itinerary.](figures/decision.svg)

*The quickest feasible trip depends on time spent charging as well as time spent driving.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Treat the charging stop and its duration as part of choosing the route. A change in the next road segment also changes how much energy is needed before departure.

### Methodology

The planner processes route data, estimates energy consumption under different road conditions and predicts charging time. A mixed-integer linear program chooses among discrete route options and continuous quantities such as energy under linear constraints.

### Key Findings

The simulated itinerary in the cross-country case study had a shorter total time than the real-world reference time used by the authors.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1109/tte.2024.3365009) · Abstract, route and charging modules
- [E2](https://doi.org/10.1109/tte.2024.3365009) · Abstract, cross-country simulation

## Understanding the Results

### Intuitive Explanation

A short detour can save time if it replaces a long wait for the last part of a charge with a faster stop along the route.

### Examples and Counterexamples

Supply a route with candidate stops and a starting charge. The output is a feasible sequence of stops and charge amounts. Removing an available charger may invalidate the proposed itinerary.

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

The authors compare a simulated itinerary with the travel time of a real journey. A field test of the planned itinerary would time the drive, the wait for a connector and the charging stops between the same endpoints.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, simulated itinerary](https://doi.org/10.1109/tte.2024.3365009)

### Original Motivation

A driver choosing a route also chooses which charging stations are within reach. The study asks how to minimize the time to the destination when the charge left on arrival at a station affects how long the next stop will take.

### Lessons Learned

The station that changes the route decision can be more important than the longest stop. A few extra minutes at a particular charger may erase the time saved on the road. That comparison explains why the charging curve for the actual vehicle belongs in a route planner.

### What I Would Do Differently Today

When two itineraries have similar arrival times, the planner could identify the delay at a charging stop that would make the other route faster. A driver could then decide whether a fresh estimate of the queue at that station is worth obtaining before taking the detour.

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

Trace the road data, energy estimate and stop duration feeding the optimization. Keep the simulated total and the observed reference trip in separate rows and preserve the assumptions of each.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tte.2024.3365009) for joint route and charging-time optimization in a simulated trip. The abstract compares a simulated cross-country itinerary with a recorded reference time. Identify which travel time came from the planner when quoting the result.

Compare elapsed time from departure to arrival, including both time spent on the road and time assigned to charging stops. Keep any station waiting time explicit.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024electrictriptime`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric Vehicle Route Selection and Charging Navigation Strategy Based on Crowd Sensing](https://doi.org/10.1109/tii.2017.2682960) (2017).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](https://doi.org/10.1016/j.est.2022.104132) (2022).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

This guide was revised on December 14, 2026, using [IEEE Transactions on Transportation Electrification, 2024](https://doi.org/10.1109/tte.2024.3365009). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
