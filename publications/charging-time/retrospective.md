# Revisiting Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.est.2022.104132) · [Source, page 10](https://arxiv.org/pdf/2012.05352v1#page=10) · [Evidence and scope](evidence.yml)

### Original Motivation

A driver deciding when to return to a vehicle needs a finish time that stays useful as charging progresses. A prediction based on the present current can change sharply when the battery enters the final stage. The study asks how to anticipate that change from the measurements available during the session.

### Lessons Learned

An unexpectedly low current can mean that a charger is delivering less than requested or that the battery is approaching its voltage limit. I would first compare the current request with the current delivered. The [comparison of charging stages](https://arxiv.org/pdf/2012.05352v1#page=10) shows why the forecast needs to anticipate the drop in current as the battery approaches its voltage limit.

### What I Would Do Differently Today

I would evaluate the forecast at the moment a driver has to decide whether to leave the car or wait. Alongside the error in minutes, I would record how often a predicted finish before a planned departure became a late finish.

[Return to the guide](README.md#authors-retrospective)
