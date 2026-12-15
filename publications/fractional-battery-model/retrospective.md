# Revisiting Nonlinear Fractional Dynamics Integrated Physics-Informed Neural Network Model for LiFePO4 Batteries in Electric Vehicles

## 2026-12-15

[Conference abstract, voltage prediction](https://doi.org/10.23919/acc60939.2024.10644590) · [Evidence and scope](evidence.yml)

### Original Motivation

A lithium iron phosphate cell can show little change in voltage across a wide range of charge levels. The study asks how to preserve the effects of past loads in a model that can still predict the small voltage changes a vehicle measures during operation.

### Lessons Learned

I would examine the voltage just after a change in current to see how much of the load history the model retains. Two cells carrying the same current can be recovering from different earlier loads. The [combined model](https://doi.org/10.23919/acc60939.2024.10644590) gives a neural network the physical model’s description of those histories. This lets the network distinguish conditions that look alike in the latest reading.

### What I Would Do Differently Today

To see how long an earlier load affects voltage, I would compare load sequences that end at the same current and charge level. Following the measured and predicted voltages as they settle would show how long the earlier loads remain useful for prediction.

[Return to the guide](README.md#authors-retrospective)
