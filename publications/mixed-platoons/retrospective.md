# Revisiting Analyzing the impact of mixed vehicle platoon formations on vehicle energy and traffic efficiencies

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.apenergy.2024.124448) · [Evidence and scope](evidence.yml)

### Original Motivation

The share of automated vehicles leaves their positions in the line unspecified. The study asks whether moving an automated follower toward the front or the back changes the way other vehicles respond to the same slowdown.

### Lessons Learned

To isolate the effect of follower order, the leader must follow the same speed profile in each comparison. Moving a different vehicle to the front can change the slowdown that every follower experiences. I use the [leader rules on page 9 of the July 2023 draft](README.md#methodology) to interpret travel times in Cases A, B and C.

### What I Would Do Differently Today

I would rearrange the followers behind a leader that repeats a recorded speed profile. Then I would let each new leader choose its own speed and compare travel time and energy use for the whole group. The change in the ranking would show how much the preferred order depends on the leader’s behavior.

[Return to the guide](README.md#authors-retrospective)
