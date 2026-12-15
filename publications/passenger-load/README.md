# A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction

## Overview

**What can a bus do differently if it knows how many passengers will board?**

Junzhe Shi, Bin Xu, Xingyu Zhou, Jun Hou

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2021.103749) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:eQOLeE2rZwMC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://arxiv.org/pdf/2010.15239v2)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2010.15239v2) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.est.2021.103749) gives the formal citation.

### Author Summary

Predicting how many passengers will board a bus can change how much it costs to run the route. The study uses the forecast to plan when the battery should supply power and when a supercapacitor, a device that stores and releases energy quickly, should help. The bus follows a rule derived from the plan as it travels.

The rule based on the forecast cost less per trip than a fixed rule in both [the morning and noon cases](https://arxiv.org/pdf/2010.15239v2#page=27). For the 8 a.m. trip, the forecast rule cost 3.6890 US dollars and the fixed rule cost 4.1181 US dollars. The difference was smaller at noon. A fleet operator can use the trip cost to judge where a better passenger forecast would be most useful.

### Research Questions

How accurately can boarding patterns be forecast? How close does a policy based on that forecast come to one with measured passenger loads?

### Keywords

The study links passenger load forecast errors to the operating cost of sharing power between a battery and a supercapacitor.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Machine Learning and Deep Learning](../../research/machine-learning.md) · [Mathematical Optimization and Scheduling](../../research/optimization.md) · [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Decision trees](../by-method.md#decision-trees) · [Gradient boosting](../by-method.md#gradient-boosting) · [Dynamic programming](../by-method.md#dynamic-programming) · [Rule extraction](../by-method.md#rule-extraction) |
| Research problems | Passenger load prediction · Power allocation |
| Applications | [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) · [Energy management](../by-application.md#energy-management) · [Electric vehicles](../by-application.md#electric-vehicles) |
| Related terms | electric city buses · cloud computing |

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

![The planner forecasts passenger loads along the route and uses the forecast to choose how the battery and supercapacitor share power.](figures/decision.svg)

*Forecasting the load before departure lets the bus plan how to share power between the battery and the supercapacitor.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Separate the expensive planning calculation from the immediate power decision. The cloud can examine the upcoming trip and supply a rule that the vehicle can evaluate at each step.

### Methodology

The study compares a historical average, a decision tree, a sequence of trees that correct earlier prediction errors and a neural network. The sequence of trees gave the preferred accuracy and stability. Dynamic programming works backward through possible energy choices using the predicted passenger load. The system extracts rules for sharing power between the battery and a supercapacitor, a device that can supply short bursts of power.

The cost of a rule depends on what it leaves in the energy buffer. Figure 25d and Figure 25e show the charge paths, and Figure 25f follows cumulative cost. A short interval in which the fixed rule spends less can precede a higher cost at the end of the route.

Time of day, holiday status and day of the week carried the most weight in the selected forecasting model. Figure 21 ranks these inputs. The authors counted weekends as holidays, so a Saturday affects both calendar inputs.

### Key Findings

At both 8 a.m. and noon, a controller using the load forecast reduced operating cost relative to a fixed rule. The difference between their costs was larger in the morning peak. The paper also compares each controller with a planner given the actual passenger loads in advance.

[Table 7 of the second preprint](https://arxiv.org/pdf/2010.15239v2#page=27) reports the operating cost of each bus trip in US dollars. The last row gives the extra cost of the fixed rule as a percentage of the minimum cost for that trip. The planner used the observed passenger loads to calculate that minimum. The paragraph below Table 7 gives the noon minimum of 2.6861 US dollars.

| Bus operating cost per trip | 8 a.m. | Noon |
| --- | ---: | ---: |
| Rule using the forecast (US dollars) | 3.6890 | 2.6869 |
| Fixed rule (US dollars) | 4.1181 | 2.7973 |
| Fixed rule above the minimum for the observed load | 11.647% | 4.1398% |

The morning forecast put passenger load at 98% of bus capacity when the observed load was 90%. At noon the forecast was 24% and the observed load was 30%. Table 6 gives the corresponding relative errors as 8.9% in the morning and 20% at noon.

The morning miss was larger in percentage points of bus capacity. The noon miss was larger as a fraction of the passengers on board. For the controller, the passenger mass affects the power needed to follow the route. Table 7 traces the consequences in dollars per trip.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/pdf/2010.15239v2) · Passenger load prediction and rule extraction sections
- [E2](https://arxiv.org/pdf/2010.15239v2#page=27) · Table 7 and the following paragraph, trip costs and the minimum with known loads
- [E3](https://arxiv.org/pdf/2010.15239v2) · Figure 25f and discussion following Table 7

Page numbers below refer to the [source file](https://arxiv.org/pdf/2010.15239v2) (arXiv manuscript v2).

- [E4](https://arxiv.org/pdf/2010.15239v2#page=23) · File page 23, Figure 21 and the inputs to the passenger forecast
- [E5](https://arxiv.org/pdf/2010.15239v2#page=24) · File page 24, Figure 22 and Table 6

## Understanding the Results

### Intuitive Explanation

A bus can prepare its energy buffer before a crowded stretch of the route. A controller that reacts only to the immediate power request learns about the extra demand when acceleration begins.

### Examples and Counterexamples

At noon the controller planned for a bus carrying 24% of its passenger capacity. It applied that rule to a trip with an observed load of 30%. The modeled cost was 2.6869 US dollars. A planner given the actual load in advance achieved 2.6861 US dollars. This comparison puts the forecast error in the units a route operator pays.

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

The authors calculated the benchmark cost in Table 7 using the passenger loads observed on each trip. Zhang and colleagues studied the value of traffic information. An independent comparison could hold the route, traffic information and initial battery charge fixed, then measure how much the cost per trip changes when the planner receives a passenger forecast.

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

[Reading notes, 15 December 2026](retrospective.md) · [arXiv manuscript v2](https://arxiv.org/pdf/2010.15239v2)

### Original Motivation

A bus may need a burst of power after a busy stop. If the controller has already used much of the energy in the supercapacitor, the battery has to supply more of that burst. The study asks whether predicting passenger loads early enough to plan the trip can improve those choices.

### Lessons Learned

I use the cost of the existing service to judge a proposed change in control. At noon the passenger forecast missed the observed load by [20% of the passengers on board](https://arxiv.org/pdf/2010.15239v2#page=24). The simulated trip cost 2.6869 US dollars with the forecast and 2.7973 US dollars under the fixed rule.

The [minimum cost of 2.6861 US dollars](https://arxiv.org/pdf/2010.15239v2#page=27) tells me how close the controller came to the best plan for that trip. The planner knew the actual passenger loads in advance. It could therefore reserve energy for the stops where the bus would need it most.

### What I Would Do Differently Today

To measure the value of a better forecast, I would keep the planner, route and initial charge fixed. I would compare the cost of planning with a historical average, a forecast and the actual loads. The first change in a power command would show where the information affected the plan. Comparing costs over the full trip would tell me how much each source of information was worth.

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

Match each departure time in [Table 6](https://arxiv.org/pdf/2010.15239v2#page=24) with the same departure in Table 7. Read each controller’s trip cost before the relative figures. Follow the charge remaining in the supercapacitor through Figure 25d and Figure 25e before reading the cumulative cost in Figure 25f.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2021.103749) for planning bus power allocation with a passenger forecast. Use [Table 6](https://arxiv.org/pdf/2010.15239v2#page=24) for forecast and observed loads, [Table 7](https://arxiv.org/pdf/2010.15239v2#page=27) for trip costs relative to a planner with advance knowledge and [Figure 25](https://arxiv.org/pdf/2010.15239v2#page=26) for the sequence of decisions at noon.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022passengerload`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Improving urban bus emission and fuel consumption modeling by incorporating passenger load factor for real world driving](https://doi.org/10.1016/j.apenergy.2015.09.096) (2016).
- [Predictive Equivalent Consumption Minimization Strategy With Segmented Traffic Information](https://doi.org/10.1109/tvt.2020.3034552) (2020).
- [Real-Time Global Optimal Energy Management Strategy for Connected PHEVs Based on Traffic Flow Information](https://doi.org/10.1109/tits.2024.3464757) (2024).
- [Energy management strategy for battery/supercapacitor hybrid electric city bus based on driving pattern recognition](https://doi.org/10.1016/j.energy.2021.122752) (2022).

## Revision History

On December 15, 2026, the guide added the morning and noon forecasts alongside their observed loads and trip costs. It also explains why the cost of a trip and the error of a passenger forecast answer different questions.

This guide was revised on December 14, 2026, using [arXiv 2010.15239v2](https://arxiv.org/pdf/2010.15239v2). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
