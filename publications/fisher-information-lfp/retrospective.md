# Revisiting An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries

## 2026-12-14

[Journal abstract, voltage and current estimates](https://doi.org/10.1016/j.egyai.2026.100693) · [Evidence and scope](evidence.yml)

### Original Motivation

Tracking current works well while the sensor is accurate, but even a small persistent bias accumulates over time. Voltage offers another way to estimate charge. The difficulty is deciding when a voltage reading carries enough information to correct that drift.

### Lessons Learned

A precise voltage reading can still tell us very little about charge. On the flat part of the voltage curve, a wide range of charge levels fits nearly the same reading. Where the curve becomes steep, even a small change in charge can be visible above the measurement noise. That change in sensitivity explains why the best weight for voltage varies during a trip.

### What I Would Do Differently Today

The transition out of the flat part of the voltage curve offers a way to test the timing of a correction. Comparing the weight given to voltage with the charge error before and after the transition would show when the estimator starts to recover from an accumulated current bias.

[Return to the guide](README.md#authors-retrospective)
