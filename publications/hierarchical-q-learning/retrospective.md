# Revisiting Hierarchical Q-learning network for online simultaneous optimization of energy efficiency and battery life of the battery/ultracapacitor electric vehicle

## 2026-12-14

[Original record](https://doi.org/10.1016/j.est.2021.103925) · [Institutional abstract, battery capacity loss](https://research.birmingham.ac.uk/en/publications/hierarchical-q-learning-network-for-online-simultaneous-optimizat/) · [Evidence and scope](evidence.yml)

### Original Motivation

A controller that learns from driving experience must choose both whether the energy buffer should be active and how much work it should do. When the buffer is idle, all of its possible power settings lead to the same immediate choice. The study gives the decision to engage it a separate place in the learning process.

### Lessons Learned

The first decision shapes what the controller can learn about the second. If the controller rarely activates the buffer during a power peak, it gets few opportunities to learn which setting would help in that situation. Counting the power settings tried during those peaks gives a direct measure of the experience available to the second decision.

### What I Would Do Differently Today

For a fixed amount of driving, a useful comparison would record how often the controller encountered a peak, how often it engaged the buffer and which settings it tried. That record would help distinguish limited experience with a decision from a poor choice among settings the controller already knows.

[Return to the guide](README.md#authors-retrospective)
