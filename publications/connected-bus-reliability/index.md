# Cybersecurity of Hybrid Electric City Bus With V2C Connectivity

## Overview

**How much of a city bus’s energy management performance depends on cloud availability?**

Junzhe Shi, Jingbo Wu, Bin Xu, Ziyou Song

Journal article · IEEE Transactions on Intelligent Vehicles · 2024

[Publication record](https://doi.org/10.1109/tiv.2023.3281032) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:_FxGoFyzp5QC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1109/tiv.2023.3281032) appears in *IEEE Transactions on Intelligent Vehicles*. The linked abstract is the source for the reported comparison.

### Author Summary

A bus can use route updates from a remote service to plan how it draws power. The study follows a disruption from the availability of those updates to their effect on energy use and battery life. The reported performance comparison concerns a device that retained service. A fleet operator can pair that result with the share of buses still receiving updates to assess both service quality and coverage.

### Research Questions

Which vehicles retain service under the modeled interruption? What happens to energy performance for that group?

### Keywords

Search terms include connected buses, service availability, energy management and vehicle-to-cloud communication.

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

![Planning service availability. Identify which vehicles receive updates. Interpret their operating outcomes.](figures/decision.svg)

*During a disruption, the energy cost of losing service depends on which buses still receive updates.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Evaluate continuity of service and vehicle performance together. Identify which vehicles remain connected before interpreting the reported operating effects.

### Methodology

The study models communication between vehicles and a cloud service under disruption. It evaluates its proposed protection architecture through service availability and downstream energy management metrics.

### Key Findings

For a surviving field device in the reported stress case, the authors give a 0.2288% degradation in the assessed energy efficiency and battery life performance relative to the benchmark.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1109/tiv.2023.3281032) · Abstract, service continuity model
- [E2](https://doi.org/10.1109/tiv.2023.3281032) · Abstract, surviving field device result

## Understanding the Results

### Intuitive Explanation

A dispatch office can send a useful plan to every bus it reaches during a disruption. The number of buses reached determines how much of the fleet can use that plan.

### Examples and Counterexamples

Suppose a bus receives a new plan and the next bus continues with its previous plan. Record the energy use of each bus and whether it received the update. The first bus belongs to the group that retained service, and both buses contribute to the fleet total.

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

The original study measures operating performance for devices that retain service. A continuity study tracks which devices keep receiving updates. Recording both outcomes during the same disruption would show how service coverage affects the fleet as a whole.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, service availability](https://doi.org/10.1109/tiv.2023.3281032)

### Original Motivation

Moving part of a bus’s energy planning to a remote computer makes timely updates part of the operating plan. The study asks how a disruption changes access to the plan and what happens to energy management on vehicles that retain access.

### Lessons Learned

Service quality and service coverage can move in different directions. In the reported stress case, the energy and battery performance measure for a device that remained in service deteriorated by 0.2288% relative to the benchmark. A fleet operator also needs to know how many vehicles stopped receiving updates and how those vehicles performed.

### What I Would Do Differently Today

For a fleet decision, a report could follow the same vehicles throughout a disruption. Recording when each bus lost or regained access and how it used energy in each period would show which part of the fleet experienced a change and how long it lasted.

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

Read the benchmark definition and identify the surviving-device population. Keep service blocking and the energy outcome in separate columns when using the published comparison.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1109/tiv.2023.3281032) for the dependence of cloud-assisted bus performance on service availability. The abstract reports the stress case for a surviving field device. State that population when quoting the degradation in energy and battery performance.

Report the population used in the comparison alongside the percentage. A fleet-level assessment would also need the share of vehicles still receiving service.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2024connectedbusreliability`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction](https://doi.org/10.1016/j.est.2021.103749) (2022).
- [Predictive Equivalent Consumption Minimization Strategy With Segmented Traffic Information](https://doi.org/10.1109/tvt.2020.3034552) (2020).
- [Enhancing Cyber-Resilience in Electric Vehicle Charging Stations: A Multi-Agent Deep Reinforcement Learning Approach](https://doi.org/10.1109/tits.2024.3408238) (2024).

## Revision History

This guide was revised on December 14, 2026, using [IEEE Transactions on Intelligent Vehicles, 2024](https://doi.org/10.1109/tiv.2023.3281032). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
