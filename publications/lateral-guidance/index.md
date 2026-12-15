# A unified adaptive control formulation for safe and high-performance ground vehicle lateral guidance

## Overview

**How quickly can a vehicle reduce a steering error while keeping it inside a chosen boundary?**

Xingyu Zhou, Zhenwu Fang, Junzhe Shi, Jinhao Liang

Journal article · Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering · 2026

[Publication record](https://doi.org/10.1177/09544070251387214) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:qxL8FJ1GzNcC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json)

### Original Abstract

The [original abstract](https://doi.org/10.1177/09544070251387214) appears in *Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering*. The linked abstract is the source for the reported comparison.

### Author Summary

A vehicle can finish a lane change in the right place and still stray too far along the way. The controller sets a limit on the allowed distance from the intended path and gradually tightens that limit as the vehicle turns. In simulations of sharp lane changes, it reduced the largest sideways deviation by up to 66% relative to the comparison controllers.

### Research Questions

Can the controller keep the path error inside a prescribed envelope during a maneuver? How quickly does that error settle?

### Keywords

The controller adapts to uncertain vehicle parameters to keep tracking errors within a prescribed range for the modeled disturbances.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Control Theory and Dynamical Systems](../../research/control.md) |
| Methods | [Adaptive control](../by-method.md#adaptive-control) · [Nonlinear control](../by-method.md#nonlinear-control) · [Prescribed performance control](../by-method.md#prescribed-performance-control) |
| Research problems | Trajectory tracking · Disturbance rejection · Tracking error bounds |
| Applications | [Intelligent transportation systems](../by-application.md#intelligent-transportation-systems) · [Vehicle dynamics](../by-application.md#vehicle-dynamics) |
| Related terms | vehicle lateral guidance |

## Historical Context

### State of the Field

Earlier vehicle studies combined steering and turning forces to handle disturbances. Designing a desired path also raises the question of how far the vehicle can deviate during the transition.

### Prior Work

[Fang and colleagues (2024)](https://doi.org/10.1109/tiv.2024.3368050) studied how steering and turning forces can work together to assist a driver. [Kang and colleagues (2024)](https://doi.org/10.1177/09544070241285507) connected path following to lateral stability. A lane change also imposes a deadline. The designer may need a bound on the error throughout the maneuver, including the period before it settles.

### Research Gap

An acceptable final position can conceal an excessive sideways movement early in the maneuver.

### What Was New at the Time

The design makes the allowed transient error part of the controller specification.

## Scientific Contributions

![The driver assistance system compares the car’s motion with the intended path and narrows the allowed tracking error as the turn progresses.](figures/decision.svg)

*The controller compares the vehicle’s motion with the desired path as the permitted tracking error narrows.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Specify a time-varying envelope around the target path. The envelope gives the controller a large initial allowance and a tighter tracking objective as time passes.

### Methodology

The design uses an adaptive rule to handle uncertain vehicle parameters. A nonlinear correction based on the hyperbolic sine function draws the tracking behavior toward a prescribed relation, with a stronger response to larger deviations.

### Key Findings

In the coupled CarSim and Simulink simulations, preview tracking error settled in about two seconds. The authors report reductions of up to 66% in peak lateral deviation during sharp lane changes relative to the comparison controllers.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1177/09544070251387214) · Abstract, adaptive guidance design
- [E2](https://doi.org/10.1177/09544070251387214) · Abstract, CarSim and Simulink validation

## Understanding the Results

### Intuitive Explanation

A narrowing corridor expresses both the room to maneuver initially and the precision required later.

### Examples and Counterexamples

The input is a desired path and the vehicle’s measured motion. The controller produces steering guidance. A vehicle can reach the correct final lane after briefly straying outside the allowed corridor.

### Assumptions

The selected envelope must be feasible for the initial error and vehicle dynamics. The theoretical conditions apply to the modeled class of disturbances.

### Limitations

Steering authority and available tire force constrain how quickly an actual vehicle can change direction.

### Common Misinterpretations

Preview tracking measures error relative to a point ahead. Peak lateral deviation measures the largest sideways departure during the maneuver.

## Research Evolution

### Publication Timeline

- [2025-11-04](https://doi.org/10.1177/09544070251387214) · The publisher released the article online.
- [2026-09](https://doi.org/10.1177/09544070251387214) · The paper appears in Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Li and colleagues (2026)](https://doi.org/10.1177/09544070261503024) considered how to adapt stability boundaries on surfaces with limited grip. Their question concerns the states a vehicle can safely maintain during a maneuver.

### Independent Validation

The authors evaluated the largest sideways departure from the reference path during a simulated lane change. Li and colleagues examined the boundary of stable motion on surfaces with limited grip. A test that records both quantities in the same turn could show how closely a vehicle follows the path as it approaches that boundary.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 4 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4415847385)

## Relevance Today

### Enduring Contributions

A path specification becomes more useful when it includes the allowed deviation along the way.

### What Has Changed

The [low-adhesion study](https://doi.org/10.1177/09544070261503024) describes a stability boundary that adapts to available grip. Read it alongside the prescribed tracking envelope. One boundary describes a stable vehicle state and the other describes acceptable tracking error over time.

### Practical Applications

A controls team can compare two designs on a common simulated path using peak deviation and settling time together.

### When to Use This Method

Use the design when a feasible tracking envelope can be specified and the modeled steering limits represent the vehicle.

### When Not to Use This Method

If the requested path demands more force than the vehicle can supply, revise the path or envelope before tightening the controller.

## Broader Connections

### Connections to Other Fields

Robotic path tracking uses a similar error allowance. Joint torque and workspace limits determine which envelope is feasible.

### Connections to My Other Research

The platoon study evaluates effects across vehicles. Here the outcome is the trajectory of a single vehicle, which would become an input to any following-vehicle analysis. Read the companion guide to [Analyzing the impact of mixed vehicle platoon formations on vehicle energy and traffic efficiencies](../mixed-platoons/README.md).

### Modern Interpretations

A requirement on the largest deviation can be audited at the instant it occurs, even when final tracking is nearly perfect.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Journal abstract, simulated lane changes](https://doi.org/10.1177/09544070251387214)

### Original Motivation

A designer planning a [lane change](https://doi.org/10.1177/09544070251387214) needs to specify how far the vehicle may depart from the path during the maneuver and how quickly it should settle afterward. The study brings those requirements together in a control rule that adapts to uncertainty in the vehicle’s motion.

### Lessons Learned

Peak deviation and recovery time answer different questions about a turn. The peak tells a designer how far the vehicle strayed from its intended path. The time needed to settle describes how long the vehicle takes to regain steady tracking. I would check the peak against the room available in the lane and the recovery time against the time left before the next turn.

### What I Would Do Differently Today

At the tightest point in a turn, I would compare the steering requested by the controller with the maximum the vehicle can deliver. The remaining margin would help a designer decide whether to change the control rule or revise the path.

## Future Directions

### Unresolved Questions

Which loss of steering authority first makes the prescribed boundary infeasible?

### Testable Hypotheses

Hold the path fixed and compare adaptive and baseline designs at the same actuator limits. The prediction is a smaller peak error with equal or shorter settling time. A larger peak or slower settling would challenge it.

### Potential Research Opportunities

A design chart could connect feasible error envelopes to vehicle load and available tire force.

## Resources

### Code

The [article](https://doi.org/10.1177/09544070251387214) describes a controller coupled to a vehicle simulator. To follow the implementation, identify where the preview error enters the controller and which steering command returns to the vehicle model.

### Data

The validation uses a vehicle dynamics simulator coupled to a control simulation. The sharp lane-change case supplies the peak deviation comparison.

### Reproduction Instructions

Find the sharp lane-change case and identify the reference controller. Read the peak lateral distance and the settling time of the preview error separately, preserving their different units.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1177/09544070251387214) for prescribed tracking performance in simulated lateral guidance. The abstract reports settling time and peak lateral deviation for the coupled simulations. The percentage reduction refers to peak deviation during sharp lane changes.

Read the settling time from the preview tracking comparison. The peak reduction belongs to the sharp lane-change comparison against the reference controller. Both comparisons use the coupled vehicle and control simulation.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `zhou2026lateralguidance`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Enhancing Robust Driver Assistance Control in Distributed Drive Electric Vehicles through Integrated AFS and DYC Technology](https://doi.org/10.1109/tiv.2024.3368050) (2024).
- [Robust integrated control of autonomous vehicles path following with response performance improvement considering lateral stability](https://doi.org/10.1177/09544070241285507) (2024).
- [Adaptive stability boundary-based model predictive control for vehicle lateral stability under low-adhesion conditions](https://doi.org/10.1177/09544070261503024) (2026).
- [Analyzing the impact of mixed vehicle platoon formations on vehicle energy and traffic efficiencies](https://doi.org/10.1016/j.apenergy.2024.124448) (2025).

## Revision History

On December 15, 2026, the guide clarified how to examine tracking error and stability during the same maneuver.

This guide was revised on December 14, 2026, using [Proceedings of the Institution of Mechanical Engineers, Part D: Journal of Automobile Engineering, 2026](https://doi.org/10.1177/09544070251387214). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
