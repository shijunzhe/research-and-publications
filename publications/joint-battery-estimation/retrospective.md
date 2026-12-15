# Revisiting Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation

## 2026-12-15

[Conference abstract, joint estimation](https://doi.org/10.23919/acc60939.2024.10644628) · [Evidence and scope](evidence.yml)

### Original Motivation

A voltage reading that differs from a prediction can reflect an error in the estimate of remaining charge or a change in the cell’s capacity. The [study of joint estimation](https://doi.org/10.23919/acc60939.2024.10644628) asks how a filter can use that reading to update both estimates as the cell ages.

### Lessons Learned

When the measured voltage differs from the prediction, I would look at how much confidence the filter places in its charge and capacity estimates. A filter that treats its capacity estimate as highly reliable can assign most of the correction to charge. The uncertainty attached to each quantity helps explain why two filters can react differently to the same reading.

### What I Would Do Differently Today

I would plot the measured and predicted voltages alongside the corrections to charge and capacity. Each time the gap between the voltages widens, the plot would show which estimate the filter changes most. An independent capacity measurement would help assess that choice.

[Return to the guide](README.md#authors-retrospective)
