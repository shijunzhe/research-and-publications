# Revisiting Multiple Time Scale Energy Management for a Fuel Cell Ship Propulsion System

## 2026-12-14

[Original record](https://doi.org/10.23919/ecc64448.2024.10591110) · [Conference abstract, ship power demand](https://www.paperhost.org/proceedings/controls/ECC24/files/0313.pdf#page=1) · [Evidence and scope](evidence.yml)

### Original Motivation

Choosing when to run a fuel cell stack and choosing how much power the battery supplies serve different purposes. The study asks how frequently each decision needs updating when the operator pays for fuel and for wear on both the stacks and the battery.

### Lessons Learned

A short peak in demand can require a new fuel cell command when the battery reaches its power limit. Averaging that peak into a longer interval can hide the need to change a stack command. The value of a shorter interval therefore depends on the power available to absorb changes between decisions.

### What I Would Do Differently Today

With a fixed amount of computing time, a planner could allocate shorter intervals to parts of the voyage where demand changes rapidly and longer intervals to steady cruising. Comparing that schedule with a fixed interval on the same recorded voyage would show where a more frequent decision changes fuel use or wear.

[Return to the guide](README.md#authors-retrospective)
