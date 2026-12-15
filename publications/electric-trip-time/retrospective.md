# Revisiting The Nature and Strategy of Minimizing the Total Travel Time for Long-Distance Driving of an EV

## 2026-12-14

[Journal abstract, simulated itinerary](https://doi.org/10.1109/tte.2024.3365009) · [Evidence and scope](evidence.yml)

### Original Motivation

A driver choosing a route also chooses which charging stations are within reach. The study asks how to minimize the time to the destination when the charge left on arrival at a station affects how long the next stop will take.

### Lessons Learned

The station that changes the route decision can be more important than the longest stop. A few extra minutes at a particular charger may erase the time saved on the road. That comparison explains why the charging curve for the actual vehicle belongs in a route planner.

### What I Would Do Differently Today

When two itineraries have similar arrival times, the planner could identify the delay at a charging stop that would make the other route faster. A driver could then decide whether a fresh estimate of the queue at that station is worth obtaining before taking the detour.

[Return to the guide](README.md#authors-retrospective)
