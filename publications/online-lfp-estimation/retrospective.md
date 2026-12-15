# Revisiting Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.ifacol.2023.12.012) · [Evidence and scope](evidence.yml)

### Original Motivation

Adding up the current over time shows how much charge has entered or left a cell. A bias in the same direction at every reading accumulates throughout a trip. The study asks how to track charge when the voltage curve is too flat over much of the operating range to reveal that drift easily.

### Lessons Learned

The pattern of error over time tells me how to combine charge estimates. A persistent bias in the current reading accumulates each time the estimator adds up the flow of charge. A neural network whose charge estimates fluctuate around the true value can provide a reference for correcting that drift. The [charge estimates in Figures 5 and 6](https://doi.org/10.1016/j.ifacol.2023.12.012) help distinguish those patterns.

### What I Would Do Differently Today

I would compare long intervals of steady current with intervals that contain braking and acceleration. At the same sensor bias, I would measure how quickly each interval gives the estimator enough information to recover from an incorrect initial charge.

[Return to the guide](README.md#authors-retrospective)
