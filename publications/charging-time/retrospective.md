# Revisiting Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction

## 2026-12-14

[Original record](https://doi.org/10.1016/j.est.2022.104132) · [Preprint abstract, charging stages](https://arxiv.org/abs/2012.05352v1) · [Evidence and scope](evidence.yml)

### Original Motivation

A driver deciding when to return to a vehicle needs a finish time that stays useful as charging progresses. A prediction based on the present current can change sharply when the battery enters the final stage. The study asks how to anticipate that change from the measurements available during the session.

### Lessons Learned

The same fall in current calls for different predictions at different stages. Early in a session, comparing the requested and delivered current reveals how quickly the charger is meeting the request. Near the end, the finish time depends on how the current will continue to fall. The change in charging mode determines which evidence to use.

### What I Would Do Differently Today

A driver might set a return time on arrival and revise it when charging begins to slow. Comparing the predicted finish at those moments with the actual finish would show when a driver could rely on the estimate and how much a later update would help.

[Return to the guide](README.md#authors-retrospective)
