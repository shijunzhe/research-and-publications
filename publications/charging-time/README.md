# Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction

## Overview

**Why does the charging countdown become unreliable near the end of a session?**

Junzhe Shi, Min Tian, Sangwoo Han, Tung-Yan Wu, Yifan Tang

Journal article · Journal of Energy Storage · 2022

[Publication record](https://doi.org/10.1016/j.est.2022.104132) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:UeHWp8X0CEIC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [preprint abstract](https://arxiv.org/abs/2012.05352v1) describes the study in the authors’ words. The [journal record](https://doi.org/10.1016/j.est.2022.104132) gives the formal citation.

### Author Summary

A charger can deliver less current than a battery requests, and the battery can also draw less current by design as it fills. The method uses the charging stage to interpret the drop in current. It tracks the shortfall while the requested current is steady and learns how current tapers once the voltage is held constant. Compared with the traditional method in the study, the error rate for time remaining fell by 73.6% during constant-current charging and 84.4% during constant-voltage charging.

### Research Questions

How can the algorithm learn what the charger delivers? How should it forecast the decline in current near the end?

### Keywords

Search terms include electric vehicles, remaining charging time, charging current and voltage control.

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

![Requested and delivered current. Identify the active charging stage. Predict the remaining time.](figures/decision.svg)

*Comparing the current a battery requests with the current it receives tells the predictor which charging stage to use.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Update the delivered share of requested current during the first stage. Predict the shape of the falling current in the second stage.

### Methodology

During constant-current charging, the algorithm updates its assessment of charger accuracy from incoming observations. During constant-voltage charging, a radial basis function network combines responses centered on similar operating points to estimate battery resistance and predict the current profile.

### Key Findings

The paper reports improvements in its remaining-time error rate of 73.6% in the constant-current stage and 84.4% in the constant-voltage stage relative to the traditional method used in the study.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/abs/2012.05352v1) · Abstract, constant-current and constant-voltage methods
- [E2](https://arxiv.org/abs/2012.05352v1) · Abstract, stage-specific error comparisons

## Understanding the Results

### Intuitive Explanation

Filling a tank takes longer if the available flow is lower than promised. The final stretch needs a different estimate if a valve deliberately reduces flow as the tank fills.

### Examples and Counterexamples

The inputs include the current request and the delivered current. A persistent shortfall moves the estimated finish later. Once voltage is held constant, extending the last current reading straight to the finish can predict an early departure.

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

The charging study compares prediction errors during constant-current and constant-voltage charging. An independent test would record when each prediction was made and compare it with the same baseline within each charging stage. A fleet scheduler can then use the predicted duration to assign the next vehicle.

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

[Reading notes, 14 December 2026](retrospective.md) · [Preprint abstract, charging stages](https://arxiv.org/abs/2012.05352v1)

### Original Motivation

A driver deciding when to return to a vehicle needs a finish time that stays useful as charging progresses. A prediction based on the present current can change sharply when the battery enters the final stage. The study asks how to anticipate that change from the measurements available during the session.

### Lessons Learned

The same fall in current calls for different predictions at different stages. Early in a session, comparing the requested and delivered current reveals how quickly the charger is meeting the request. Near the end, the finish time depends on how the current will continue to fall. The change in charging mode determines which evidence to use.

### What I Would Do Differently Today

A driver might set a return time on arrival and revise it when charging begins to slow. Comparing the predicted finish at those moments with the actual finish would show when a driver could rely on the estimate and how much a later update would help.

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

Identify the stage transition and the target charge in the source. Compare the proposed and traditional errors within each stage before reading the percentage improvement.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1016/j.est.2022.104132) for stage-specific estimation of charging duration. The preprint abstract reports the change in remaining-time error separately for constant current and constant voltage. Keep the traditional estimator as the reference for each stage. The [version used in this guide](https://arxiv.org/abs/2012.05352v1) gives the relevant details.

Pair each percentage with its charging stage. A smaller prediction error helps forecast departure time. The time the car actually spends charging is a separate measurement.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2022chargingtime`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Electric Vehicle Route Selection and Charging Navigation Strategy Based on Crowd Sensing](https://doi.org/10.1109/tii.2017.2682960) (2017).
- [The Electric Vehicle-Routing Problem with Time Windows and Recharging Stations](https://doi.org/10.1287/trsc.2013.0490) (2014).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

This guide was revised on December 14, 2026, using [arXiv 2012.05352v1](https://arxiv.org/abs/2012.05352v1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
