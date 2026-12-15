# Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction

## Overview

**Why does the charging countdown become unreliable near the end of a session?**

Junzhe Shi, Min Tian, Sangwoo Han, Tung-Yan Wu, Yifan Tang

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2022.104132) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:UeHWp8X0CEIC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://arxiv.org/pdf/2012.05352v1)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2012.05352v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.est.2022.104132) gives the formal citation.

### Author Summary

A driver needs to know when a charging session will finish. Early in the session, the estimator learns how closely the charger follows the current request. Later, it anticipates the drop in current as the battery fills. In the constant-voltage test, the reported timing error fell from 17.534 minutes to 2.735 minutes.

### Research Questions

How can the algorithm learn what the charger delivers? How should it forecast the decline in current near the end?

### Keywords

Charging time estimates improve when the model tracks the delivered current early in a session and predicts the current taper near the end.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [State Estimation and Uncertainty Quantification](../../research/estimation.md) · [Machine Learning and Deep Learning](../../research/machine-learning.md) |
| Methods | [Radial basis function networks](../by-method.md#radial-basis-function-networks) · [Charging profile prediction](../by-method.md#charging-profile-prediction) |
| Research problems | Remaining charging time estimation · Charging current prediction |
| Applications | [Electric vehicles](../by-application.md#electric-vehicles) · [Battery systems](../by-application.md#battery-systems) |
| Related terms | voltage control |

## Historical Context

### State of the Field

Route planning already depended on charging duration. Many time estimates face a practical mismatch between the requested current and what reaches the battery.

### Prior Work

[Schneider and colleagues (2014)](https://doi.org/10.1287/trsc.2013.0490) showed how a recharging stop fits into a route with time limits. [Yang and colleagues (2017)](https://doi.org/10.1109/tii.2017.2682960) combined charging navigation and observations from road users. Once a car is plugged in, the driver can also use the current actually delivered to refine the departure estimate.

### Research Gap

The current follows a different pattern after the battery reaches its voltage limit. Early in the session the estimator needs to account for the gap between requested and delivered current. Later it needs to predict how quickly the current will fall.

### What Was New at the Time

The algorithm treats charger delivery error and the changing current profile as separate sources of delay.

## Scientific Contributions

![The estimator compares requested and delivered current, identifies the charging stage and predicts how many minutes remain.](figures/decision.svg)

*Comparing the current a battery requests with the current it receives tells the predictor which charging stage to use.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Update the delivered share of requested current during the first stage. Predict the shape of the falling current in the second stage.

### Methodology

While the requested current is steady, the estimator compares the current that reaches the battery with the current the vehicle requests. It begins with a historical estimate of this ratio and gives the current session more weight as the target approaches. Once voltage reaches its limit, the estimator uses a model of battery resistance to predict how the current will fall as the battery fills.

### Key Findings

The conventional estimate had a larger root mean square error during the constant-voltage test than during the constant-current test. In that test, predicting the falling current reduced the reported error from 17.534 minutes to 2.735 minutes.

The authors compute the root mean square error by squaring each difference between estimated and observed time remaining, averaging those squares and taking the square root. This measure gives larger misses more weight and expresses the result in minutes.

| Charging stage | Conventional error (minutes) | Proposed error (minutes) | Reported relative reduction |
| --- | --- | --- | --- |
| Constant current | 7.6288 | 2.0165 | 73.6% |
| Constant voltage | 17.534 | 2.735 | 84.4% |

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. Page numbers below refer to the [source file](https://arxiv.org/pdf/2012.05352v1) (arXiv manuscript v1).

- [E1](https://arxiv.org/pdf/2012.05352v1#page=5) · File page 5, Equation 4 and the current prediction in Figures 15 to 17 on pages 12 and 13
- [E2](https://arxiv.org/pdf/2012.05352v1#page=10) · File pages 10 to 12, Equation 14, Figures 13 to 16 and the errors in minutes

## Understanding the Results

### Intuitive Explanation

Filling a tank takes longer if the available flow is lower than promised. The final stretch needs a different estimate if a valve deliberately reduces flow as the tank fills.

### Examples and Counterexamples

Figure 15 shows the current falling as charging proceeds. A timer that projects the current rate forward predicts an early finish because later minutes deliver less charge. In Figure 16 the estimated time in the left panel falls below the observed time. The right panel shows how the predictions track the remaining time when the controller anticipates the taper.

### Assumptions

The procedure needs aligned current observations, a target charge and a way to recognize which charging stage is active.

### Limitations

An unexpected power restriction after the last observation can invalidate a previously accurate completion time.

### Common Misinterpretations

The percentages measure reductions in the error of the predicted time remaining. Each stage uses the error of the traditional method in that stage as its baseline.

## Research Evolution

### Publication Timeline

- [2020-12-09](https://arxiv.org/abs/2012.05352v1) · The authors posted the first arXiv version.
- [2022-05](https://doi.org/10.1016/j.est.2022.104132) · The paper appears in Journal of Energy Storage.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The 2023 paper [Electric fleet charging management considering battery degradation and nonlinear charging profile](../fleet-charging/README.md) addresses a related decision. The fleet objective includes both the time a connector is occupied and a cost for the battery wear incurred while charging.

### Independent Validation

The authors compared prediction errors during constant-current and constant-voltage charging. A fleet operator could check a new set of charging sessions by recording when each prediction was made and how many minutes remained until the vehicle finished charging. Comparing the same prediction method and baseline within each stage would show when the estimate helps schedule the next vehicle.

[Sources reviewed on 13 December 2026](evidence.yml)

## Relevance Today

### Enduring Contributions

A useful departure prediction must recognize when the physical control mode changes.

### What Has Changed

In the [fleet charging study](https://doi.org/10.1016/j.energy.2023.129094), the duration of one session becomes a constraint on the vehicle waiting for a connector. An estimate made at arrival and one made after the charging current begins to fall serve different decisions.

### Practical Applications

A depot can update its estimate of the next free connector as the session changes stage.

### When to Use This Method

Choose the two-stage estimator when a session enters voltage control and the system records both requested and delivered current.

### When Not to Use This Method

For sessions that end well before current begins to taper, focus first on the delivered-current estimate.

## Broader Connections

### Connections to Other Fields

Industrial filling and thermal processes also switch control modes as a physical limit approaches. The forecast should follow that transition.

### Connections to My Other Research

Fleet scheduling gives the finish time an operational consequence. A small time error can block the next vehicle even if the average error looks acceptable. Read the companion guide to [Electric fleet charging management considering battery degradation and nonlinear charging profile](../fleet-charging/README.md).

### Modern Interpretations

An arrival display can update its estimate when the charger reaches voltage control and explain why the earlier trend has changed.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [arXiv manuscript v1](https://arxiv.org/pdf/2012.05352v1)

### Original Motivation

A driver deciding when to return to a vehicle needs a finish time that stays useful as charging progresses. A prediction based on the present current can change sharply when the battery enters the final stage. The study asks how to anticipate that change from the measurements available during the session.

### Lessons Learned

An unexpectedly low current can mean that a charger is delivering less than requested or that the battery is approaching its voltage limit. I would first compare the current request with the current delivered. The [comparison of charging stages](https://arxiv.org/pdf/2012.05352v1#page=10) shows why the forecast needs to anticipate the drop in current as the battery approaches its voltage limit.

### What I Would Do Differently Today

I would evaluate the forecast at the moment a driver has to decide whether to leave the car or wait. Alongside the error in minutes, I would record how often a predicted finish before a planned departure became a late finish.

## Future Directions

### Unresolved Questions

Does a better taper forecast reduce late handovers of shared chargers?

### Testable Hypotheses

Compare a fixed-current projection with the stage-specific estimate at identical starting charge. The prediction is fewer early promises of charger availability. Equal or more early promises would challenge it.

### Potential Research Opportunities

A reservation system could use the expected completion time and the recent history of prediction changes to assign a buffer.

## Resources

### Code

The [public manuscript](https://arxiv.org/abs/2012.05352v1) describes how to estimate remaining time in each charging stage. A time prediction needs the stage and the current delivered up to that point.

### Data

The source uses charging profiles split into constant-current and constant-voltage stages. The reported error comparison is specific to each stage.

### Reproduction Instructions

For the constant-current example, compare the fixed delivery ratio of 0.9 with the updated ratio in Figure 14. For constant voltage, follow the current trace in Figure 15 and the corresponding time predictions in Figure 16. Use the finish of each recorded session as the reference for Equation 14.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2022.104132) for stage-specific estimates of charging time. Report the stage and the error in minutes beside any percentage reduction. Figures 13 and 16 show the underlying timing traces.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022chargingtime`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric Vehicle Route Selection and Charging Navigation Strategy Based on Crowd Sensing](https://doi.org/10.1109/tii.2017.2682960) (2017).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

On December 15, 2026, the guide added timing errors in minutes and a reading of the two charging stages. It also explains how to compare predictions made at the same charging stage.

This guide was revised on December 14, 2026, using [arXiv 2012.05352v1](https://arxiv.org/abs/2012.05352v1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
