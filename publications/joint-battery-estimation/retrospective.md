# Revisiting Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation

## 2026-12-14

[Conference abstract, joint estimation](https://doi.org/10.23919/acc60939.2024.10644628) · [Evidence and scope](evidence.yml)

### Original Motivation

A voltage reading that differs from a prediction can reflect an error in the estimate of remaining charge or a change in the cell’s capacity. The study asks how a filter can use that reading to update both estimates when the relationship between them is itself changing.

### Lessons Learned

The filter uses its uncertainty about charge and capacity to decide how to correct a voltage discrepancy. A filter that treats its capacity estimate as highly reliable can assign most of the correction to charge. The uncertainty attached to each quantity helps explain why two filters can react differently to the same reading.

### What I Would Do Differently Today

A large difference between measured and predicted voltage would be a good time to examine how the filter updates its estimates. Showing the predicted voltage, the measured voltage and the separate changes in charge and capacity would reveal which estimate absorbed the discrepancy. Repeating the comparison with an independently measured capacity would help assess that choice.

[Return to the guide](README.md#authors-retrospective)
