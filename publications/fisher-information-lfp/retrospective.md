# Revisiting An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.egyai.2026.100693) · [Source, page 14](https://arxiv.org/pdf/2507.01173v1#page=14) · [Evidence and scope](evidence.yml)

### Original Motivation

Tracking current works well while the sensor is accurate, but even a small persistent bias accumulates over time. Voltage offers another way to estimate charge. The difficulty is deciding when a voltage reading carries enough information to correct that drift.

### Lessons Learned

An incorrect starting value tests how quickly an estimator can learn from a voltage signal that barely changes. In [Figure 11](https://arxiv.org/pdf/2507.01173v1#page=15), I look at the first correction and at later peaks separately because a driver needs a credible initial range and a stable reading over the rest of the trip.

### What I Would Do Differently Today

I would report the time to reach a chosen error tolerance alongside the error over the next complete charge and discharge cycle. Repeating that comparison at different temperatures would show when the voltage reading becomes useful again.

[Return to the guide](README.md#authors-retrospective)
