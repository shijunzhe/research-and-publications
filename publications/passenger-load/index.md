# A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction

## Overview

**What can a bus do differently if it knows how many passengers will board?**

Junzhe Shi, Bin Xu, Xingyu Zhou, Jun Hou

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2021.103749) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:eQOLeE2rZwMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2010.15239v2) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.est.2021.103749) gives the formal citation.

### Author Summary

Predicting how many passengers will board a bus can change how much it costs to run the route. The study uses the forecast to plan when the battery should supply power and when a supercapacitor, a device that stores and releases energy quickly, should help. The bus follows a rule derived from the plan as it travels.

The rule based on the forecast cost less per trip than a fixed rule in both [the morning and noon cases](https://arxiv.org/pdf/2010.15239v2#page=27). For the 8 a.m. trip, the forecast rule cost 3.6890 US dollars and the fixed rule cost 4.1181 US dollars. The difference was smaller at noon. A fleet operator can use the trip cost to judge where a better passenger forecast would be most useful.

### Research Questions

How accurately can boarding patterns be forecast? How close does a policy based on that forecast come to one with measured passenger loads?

### Keywords

Search terms include passenger load, electric city buses, energy management, dynamic programming and cloud computing.

## Historical Context

### State of the Field

Earlier bus research had treated vehicle weight as a source of variation in energy demand. A scheduled city bus also has repeated stops and times of day that make part of that variation predictable.

### Prior Work

[Yu and colleagues (2016)](https://doi.org/10.1016/j.apenergy.2015.09.096) incorporated passenger load into estimates of bus fuel consumption and emissions. [Chen and colleagues (2020)](https://doi.org/10.1109/tvt.2020.3034552) used advance traffic information in energy management. For a scheduled bus, forecasting who will board at later stops supplies information about future demand before the vehicle reaches those stops.

### Research Gap

A passenger forecast can save energy by changing when the controller draws power from storage. How much can a controller save by preparing the energy buffer for the passengers expected at later stops?

### What Was New at the Time

Passenger forecasts enter trip planning before the resulting power rules are sent to the vehicle.

## Scientific Contributions

![Passenger history and route. Plan power use and extract a rule. Share power as the bus moves.](figures/decision.svg)

*Forecasting the load before departure lets the bus plan how to share power between the battery and the supercapacitor.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Separate the expensive planning calculation from the immediate power decision. The cloud can examine the upcoming trip and supply a rule that the vehicle can evaluate at each step.

### Methodology

The study compares a historical average, a decision tree, a sequence of trees that correct earlier prediction errors and a neural network. The sequence of trees gave the preferred accuracy and stability. Dynamic programming works backward through possible energy choices using the predicted passenger load. The system extracts rules for sharing power between the battery and a supercapacitor, a device that can supply short bursts of power.

The cost of a rule depends on what it leaves in the energy buffer. Figure 25d and Figure 25e show the charge paths, and Figure 25f follows cumulative cost. A short interval in which the fixed rule spends less can precede a higher cost at the end of the route.

### Key Findings

At both 8 a.m. and noon, a controller using the load forecast reduced operating cost relative to a fixed rule. The difference between their costs was larger in the morning peak. The paper also compares each controller with a planner given the actual passenger loads in advance.

[Table 7 of the second preprint](https://arxiv.org/pdf/2010.15239v2#page=27) reports the operating cost of each bus trip in US dollars. The last row gives the extra cost of the fixed rule as a percentage of the minimum cost for that trip. The planner used the observed passenger loads to calculate that minimum.

| Bus operating cost per trip | 8 a.m. | Noon |
| --- | ---: | ---: |
| Rule using the forecast (US dollars) | 3.6890 | 2.6869 |
| Fixed rule (US dollars) | 4.1181 | 2.7973 |
| Fixed rule above the minimum for the observed load | 11.647% | 4.1398% |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/pdf/2010.15239v2) · Passenger load prediction and rule extraction sections
- [E2](https://arxiv.org/pdf/2010.15239v2) · Table 7 and Figure 25, peak and noon comparisons
- [E3](https://arxiv.org/pdf/2010.15239v2) · Figure 25f and discussion following Table 7

## Understanding the Results

### Intuitive Explanation

A bus can prepare its energy buffer before a crowded stretch of the route. A controller that reacts only to the immediate power request learns about the extra demand when acceleration begins.

### Examples and Counterexamples

A forecast of heavier boarding enters the planner, which returns a rule for the next part of the route. On an unusually quiet holiday, the same time of day may predict the wrong load. Comparing with the actual-load solution reveals how much that matters.

### Assumptions

Stop patterns must be regular enough to support prediction. The planner also needs a route description, a power demand model and a cost assigned to battery aging.

### Limitations

An unusual crowd can make the forecast stale. A rule extracted for a particular route may then allocate the buffer poorly.

### Common Misinterpretations

Table 7 uses the known-load optimum as the denominator for each percentage. The direct comparison between controllers is most transparent in the reported dollar amounts.

## Research Evolution

### Publication Timeline

The second preprint version postdates the journal issue. Table numbers here refer to that version.

- [2020-10-28](https://arxiv.org/abs/2010.15239v1) · The authors posted the first arXiv version.
- [2021-12-10](https://openalex.org/W4200296139) · OpenAlex gives this date for the journal record.
- [2022-01](https://doi.org/10.1016/j.est.2021.103749) · The paper appears in Journal of Energy Storage.
- [2023-02-07](https://arxiv.org/abs/2010.15239v2) · The authors posted arXiv v2.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Zhang and colleagues (2024)](https://doi.org/10.1109/tits.2024.3464757) investigated energy management using real-time traffic information. Traffic and passenger forecasts supply different inputs to the planner before the next part of a trip.

### Independent Validation

The planner in Table 7 uses the passenger loads observed on each trip to calculate a benchmark cost. Zhang and colleagues use traffic information. To measure the value of the passenger forecast, keep traffic information fixed and vary what the controller knows about passenger loads.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4200296139)

## Relevance Today

### Enduring Contributions

An advance forecast has value when it changes a decision before demand arrives.

### What Has Changed

The [traffic-informed control study](https://doi.org/10.1109/tits.2024.3464757) illustrates another source of advance information. Traffic changes the speed a bus can sustain. Passenger load changes how much mass it must accelerate. A route planner needs to know which forecast can change a power decision.

### Practical Applications

A transit agency can use repeated passenger histories to plan power sharing for a route and evaluate cost separately at busy and quiet times.

### When to Use This Method

Use a predicted load when boarding demand repeats and the controller can prepare stored energy ahead of a busy segment.

### When Not to Use This Method

Where passenger patterns change abruptly or load histories are sparse, compare with an onboard rule that uses current observations.

## Broader Connections

### Connections to Other Fields

Building cooling can be scheduled before a meeting using expected occupancy. The useful outcome is operating cost at the required comfort level.

### Connections to My Other Research

The driving-pattern paper classifies how a bus moves. The load paper predicts how much mass it will move. Both signals can change the same power request for different reasons. Read the companion guide to [Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition](../bus-driving-patterns/README.md).

### Modern Interpretations

A prediction about future passengers becomes actionable only while the controller still has time to prepare the energy buffer.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Table 7 and Figure 25, route costs](https://arxiv.org/pdf/2010.15239v2#page=27)

### Original Motivation

A bus may need a burst of power after a busy stop. If the controller has already used much of the energy in the supercapacitor, the battery has to supply more of that burst. The study asks whether predicting passenger loads early enough to plan the trip can improve those choices.

### Lessons Learned

The lowest cost at an intermediate stop can point to the wrong rule for the full trip. Figure 25 shows how the energy left in the supercapacitor affects later decisions on the noon route. A rule that spends less early in the trip can finish with a higher total cost. The remaining energy explains how that reversal can occur.

### What I Would Do Differently Today

To judge whether a better forecast is worth obtaining, the comparison could give the same planner a historical average, a forecast and the passenger loads observed on the trip. With the route and initial charge held fixed, the cost difference between the first two cases would measure the value of the forecast. The third would show how much room remains for improvement with perfect advance information.

## Future Directions

### Unresolved Questions

How much of the operating benefit survives an unexpected change in boarding demand?

### Testable Hypotheses

Keep the power-sharing procedure fixed and change only the load forecast. The prediction is lower total cost with the learned forecast than with the historical mean during busy periods. Equal or higher cost would challenge it.

### Potential Research Opportunities

A dispatch system could prioritize revised forecasts for stops where a change in occupancy is likely to alter the next power decision.

## Resources

### Code

The [public manuscript](https://arxiv.org/pdf/2010.15239v2) describes passenger prediction, trip planning and the extraction of rules for use on the bus. Table 7 identifies which information is available to each controller.

### Data

The preprint identifies Guangdong Transit Bus Line 11 and the December 15, 2014 load example. Table 7 gives the peak and noon cost comparisons.

### Reproduction Instructions

Open Table 7 of the second preprint version and identify the 8 a.m. and noon columns. Read each controller’s total cost before the relative figures. Figure 25 shows how the energy buffer and cumulative cost evolve in the noon case.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2021.103749) for the link between predicted passenger load and bus operating cost. Use Table 7 in version 2 for dollar costs and for percentages relative to the planner with measured passenger loads. Figure 25 shows when the control decisions diverge. The [version used in this guide](https://arxiv.org/pdf/2010.15239v2) gives the relevant details.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022passengerload`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Improving urban bus emission and fuel consumption modeling by incorporating passenger load factor for real world driving](https://doi.org/10.1016/j.apenergy.2015.09.096) (2016).
- [Predictive Equivalent Consumption Minimization Strategy With Segmented Traffic Information](https://doi.org/10.1109/tvt.2020.3034552) (2020).
- [Real-Time Global Optimal Energy Management Strategy for Connected PHEVs Based on Traffic Flow Information](https://doi.org/10.1109/tits.2024.3464757) (2024).
- [Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition](https://doi.org/10.1016/j.energy.2021.122752) (2022).

## Revision History

This guide was revised on December 14, 2026, using [arXiv 2010.15239v2](https://arxiv.org/pdf/2010.15239v2). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
