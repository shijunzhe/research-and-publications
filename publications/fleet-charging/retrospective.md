# Revisiting Electric fleet charging management considering battery degradation and nonlinear charging profile

## 2026-12-14

[Journal abstract, fleet scheduling](https://doi.org/10.1016/j.energy.2023.129094) · [Evidence and scope](evidence.yml)

### Original Motivation

The time a vehicle spends at a charger affects which jobs it can take and when the next vehicle can plug in. The study asks how to allocate that time when the vehicles differ in battery health and the fleet has a limited number of chargers.

### Lessons Learned

The value of another minute at a charger depends on the next departure. A nearly full vehicle may gain little energy in that minute. Giving the slot to a vehicle close to its departure deadline could make an entire job feasible. That is why a charging schedule needs to be evaluated alongside the work schedule.

### What I Would Do Differently Today

A dispatcher facing a delay could compare the next feasible departure under normal and fast charging for both vehicles sharing a connector. Showing the jobs each choice preserves and the extra cost of charging would make the trade visible while a reassignment is still possible.

[Return to the guide](README.md#authors-retrospective)
