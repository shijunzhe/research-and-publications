# Cybersecurity of Hybrid Electric City Bus With V2C Connectivity

## Overview

**How much of a city bus’s energy management performance depends on cloud availability?**

Junzhe Shi, Jingbo Wu, Bin Xu, Ziyou Song

Journal article · IEEE Transactions on Intelligent Vehicles · 2024

[Publication record](https://doi.org/10.1109/tiv.2023.3281032) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:_FxGoFyzp5QC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1109/tiv.2023.3281032) appears in *IEEE Transactions on Intelligent Vehicles*.

### Author Summary

A bus can receive enough remote guidance to manage energy efficiently while other buses on its route lose access. The study examines service availability and follows a bus that retains service through a simulated drive. Its combined cost of electrical losses and battery wear differed by 0.2288% from the reference controller that knew the complete drive.

### Research Questions

Which vehicles retain service under the modeled interruption? What happens to energy performance for that group?

### Keywords

The study relates remote service availability to the combined cost of electrical losses and battery wear for a bus that retains service.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Cybersecurity and System Resilience](../../research/cybersecurity.md) |
| Methods | [Service availability modeling](../by-method.md#service-availability-modeling) · [Network protection](../by-method.md#network-protection) · [Network simulation](../by-method.md#network-simulation) |
| Research problems | Distributed denial of service · Service continuity · Vehicle-to-cloud security |
| Applications | [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) · [Connected vehicles](../by-application.md#connected-vehicles) · [Energy management](../by-application.md#energy-management) |
| Related terms | connected buses · vehicle-to-cloud communication |

## Historical Context

### State of the Field

Earlier bus work moved planning to a remote computer and kept simpler decisions on the vehicle. That separation made continued access to a service part of the operating assumptions.

### Prior Work

[Chen and colleagues (2020)](https://doi.org/10.1109/tvt.2020.3034552) used advance traffic information to guide energy management. [Shi and colleagues (2022)](https://doi.org/10.1016/j.est.2021.103749) used passenger forecasts to plan power sharing on a bus. These approaches make information available beyond the vehicle. The reliability question is what operating performance depends on continued access to that information.

### Research Gap

How does losing access to updated plans affect energy use and battery life across a fleet? Answering that question requires knowing which vehicles retained service and how the vehicles in each group performed.

### What Was New at the Time

The study carries a service interruption through to the consequences for bus energy management.

## Scientific Contributions

![The comparison identifies the buses that received planning updates and examines their operating costs.](figures/decision.svg)

*The vehicle comparison measures electrical losses and battery wear for a bus that continues to receive updates.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Evaluate continuity of service and vehicle performance together. Identify which vehicles remain connected before interpreting the reported operating effects.

### Methodology

The study evaluates availability at the service level and energy use at the vehicle level. For a bus that retains service, the controller divides power demand between a battery and supercapacitors, which can supply brief bursts of power. The comparison assigns a monetary cost to energy losses and battery wear. A dynamic program uses the complete drive to choose a reference allocation over time.

### Key Findings

For the bus that retained service, the authors report a 0.2288% difference in cumulative cost over the simulated drive.

| Power allocation on the same bus driving cycle | Final cost of energy losses and battery wear (US dollars) |
| --- | --- |
| Reference using the complete driving cycle | 2.9282 |
| Proposed system with remote updates | 2.9349 |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The page numbers refer to the June 2023 author manuscript. The links lead to the [publication record](https://doi.org/10.1109/tiv.2023.3281032).

- [E1](https://doi.org/10.1109/tiv.2023.3281032) · File page 10, Energy management objective and Figure 6, with the driving cycle on page 11
- [E2](https://doi.org/10.1109/tiv.2023.3281032) · File page 13, Figures 12 to 14 and the cumulative cost comparison

## Understanding the Results

### Intuitive Explanation

A dispatch office can send a useful plan to every bus it reaches during a disruption. The number of buses reached determines how much of the fleet can use that plan.

### Examples and Counterexamples

Figure 12 shows how the two power sources share a burst of demand. Figure 13 tracks the charge left in each source. Figure 14 accumulates the cost through the drive, so a temporary separation between the curves and the difference at the finish answer different questions.

### Assumptions

The result depends on the studied service configuration, disruption conditions and definition of a surviving device.

### Limitations

A disruption can change which vehicles remain connected. If the vehicles that lose access also face the heaviest loads, performance among connected vehicles can give an optimistic picture of the fleet.

### Common Misinterpretations

The reported percentage compares operating performance for a device that retained service with the benchmark. Service availability measures the probability that a device retains access.

## Research Evolution

### Publication Timeline

- [2023-05-29](https://openalex.org/W4378647915) · OpenAlex gives this date for the journal record.
- [2024-02](https://doi.org/10.1109/tiv.2023.3281032) · The paper appears in IEEE Transactions on Intelligent Vehicles.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Sepehrzad and colleagues (2024)](https://doi.org/10.1109/tits.2024.3408238) examined continuity of electric vehicle charging. Their infrastructure setting offers a comparison with the remote planning service used by a bus.

### Independent Validation

The bus study measured operating performance for vehicles that retained service. Sepehrzad and colleagues examined service continuity in electric vehicle charging. A fleet operator could track which buses receive updates during a disruption and record each bus’s operating cost over the same period. Together those records would show how the cost varies with service availability.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4378647915)

## Relevance Today

### Enduring Contributions

Service reliability has a population dimension and a performance dimension.

### What Has Changed

A [study of charging infrastructure](https://doi.org/10.1109/tits.2024.3408238) examines continuity of a shared service. For a fleet, the scope of the measurement matters. The number of vehicles retaining service and the efficiency of those vehicles describe different aspects of the outcome.

### Practical Applications

A transit operator can include both the fraction of buses receiving service and their energy outcomes in a reliability review.

### When to Use This Method

Use this evaluation when operating decisions rely on timely plans from an external service.

### When Not to Use This Method

If the dispatch question concerns the entire fleet, include vehicles that lost service and document how they continued operating.

## Broader Connections

### Connections to Other Fields

Remote industrial maintenance faces the same distinction between receiving advice and benefiting from it.

### Connections to My Other Research

Passenger load prediction explains what cloud planning can contribute. The connectivity study asks when that contribution remains accessible. Read the companion guide to [A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction](../passenger-load/README.md).

### Modern Interpretations

Measuring availability by completed service hours can give a different operating picture from measuring it by connected devices.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Publication record](https://doi.org/10.1109/tiv.2023.3281032)

### Original Motivation

Moving part of a bus’s energy planning to a remote computer makes timely updates part of the operating plan. The study asks how a disruption changes access to the plan and what happens to energy management on vehicles that retain access.

### Lessons Learned

I read a cost comparison alongside the share of buses that received timely guidance. The [costs on page 13](https://doi.org/10.1109/tiv.2023.3281032) describe a bus that retained service. The share of the fleet receiving guidance tells an operator how many buses could use the proposed plan.

### What I Would Do Differently Today

I would compare routes with similar passenger loads and driving cycles. For each route, I would report the share of service hours with timely updates alongside the cost of operating the buses during those hours.

## Future Directions

### Unresolved Questions

How much of the fleet-wide operating cost comes from intervals without fresh plans?

### Testable Hypotheses

Compare matched service days with complete and interrupted planning records. The prediction is a wider fleet-wide cost gap than the gap among connected vehicles. An equal or smaller gap would challenge it.

### Potential Research Opportunities

Transit agencies could pair ordinary service availability records with aggregate operating costs to choose where continuity investments matter most.

## Resources

### Code

The [publication](https://doi.org/10.1109/tiv.2023.3281032) defines the service scenarios and the performance measure. For interpreting the result, the essential implementation detail is which vehicles contribute to the reported metric.

### Data

The source reports a modeled connectivity scenario and conditional performance for surviving field devices. Its benchmark defines the comparison population.

### Reproduction Instructions

Read the service measure in Figure 6 separately from the vehicle comparison. For the latter, follow the demand trace in Figure 9, the charge histories in Figure 13 and the final costs in Figure 14. Use the same driving cycle and the same definition of cost for both controllers.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tiv.2023.3281032) for the link between service availability and energy management. For the 0.2288% figure, identify the bus that retained service, the reference controller and the combined operating cost.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024connectedbusreliability`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction](https://doi.org/10.1016/j.est.2021.103749) (2022).
- [Predictive Equivalent Consumption Minimization Strategy With Segmented Traffic Information](https://doi.org/10.1109/tvt.2020.3034552) (2020).
- [Enhancing Cyber-Resilience in Electric Vehicle Charging Stations: A Multi-Agent Deep Reinforcement Learning Approach](https://doi.org/10.1109/tits.2024.3408238) (2024).

## Revision History

On December 15, 2026, the guide added the cumulative costs and the population used in the vehicle comparison. It also explains how to pair service availability with fleet costs.

This guide was revised on December 14, 2026, using [IEEE Transactions on Intelligent Vehicles, 2024](https://doi.org/10.1109/tiv.2023.3281032). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
