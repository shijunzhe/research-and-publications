# Revisiting Electric fleet charging management considering battery degradation and nonlinear charging profile

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.energy.2023.129094) · [Evidence and scope](evidence.yml)

### Original Motivation

The time a vehicle spends at a charger affects which jobs it can take and when the next vehicle can plug in. The study asks how to allocate that time when the vehicles differ in battery health and the fleet has a limited number of chargers.

### Lessons Learned

The charger changes hands at the moment electricity reaches its peak price. At [minute 115 in Figures 13 to 16 on page 11](https://doi.org/10.1016/j.energy.2023.129094), Robot 1 stops fast charging and Robot 3 begins charging at the normal rate. The fleet draws less power. For a dispatcher, I would show the handover alongside the electricity price and each robot’s next assignment.

### What I Would Do Differently Today

I would give a dispatcher the option to hold the current reservation or transfer it to the waiting robot. For each choice I would display the next job each robot could finish, the expected energy bill and the wear cost.

[Return to the guide](README.md#authors-retrospective)
