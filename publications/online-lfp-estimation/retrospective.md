# Revisiting Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks

## 2026-12-14

[Conference abstract, current bias and noise](https://doi.org/10.1016/j.ifacol.2023.12.012) · [Evidence and scope](evidence.yml)

### Original Motivation

Current measurements tell us how much charge has entered or left a cell. A bias in the same direction at every reading accumulates throughout a trip. The study asks how to track charge when the voltage curve is too flat over much of the operating range to reveal that drift easily.

### Lessons Learned

A steady bias and a random fluctuation have different consequences for tracking. In the reported test, the current bias was 0.2 amperes. The random noise levels were 5 milliamperes in current and 5 millivolts in voltage. Under those conditions, the root mean square error in charge was 2.248%. This measure gives larger misses more weight by squaring the errors before averaging and taking the square root.

### What I Would Do Differently Today

To see when the estimator recovers from drift, the same trip could be divided into periods when voltage changes little with charge and periods when it changes sharply. The charge error at each transition would show how much drift accumulated and how quickly the next informative readings reduced it.

[Return to the guide](README.md#authors-retrospective)
