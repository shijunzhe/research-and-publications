# Which prediction errors change a decision?

[Junzhe Shi](../README.md) · 15 December 2026

I judge a prediction by the decision it changes. When a controller misreads traffic conditions, I want to know whether it sends more power to the motor. When a visual assistant misses a button, I want to know whether it had already found a good place to click. In both cases, I need the prediction and the action that followed it.

## Follow the label into the controller

The [driving conditions study](../publications/driving-conditions/README.md#key-findings) compared ways to combine the predictions of several classifiers. Letting the classifiers vote gave the right driving label in 91.76% of cases, the highest accuracy among the methods tested. In the vehicle simulation, weighted averaging gave the highest fuel economy when each driving cycle was weighted by its duration. [Table 2 on page 7](https://doi.org/10.1109/tte.2021.3127194) reports 25.21 miles per gallon of gasoline equivalent for weighted averaging and 25.18 for voting.

The label matters when it changes how much work the controller assigns to the engine and the electric motor. Suppose two traffic categories call for the same power split while the vehicle coasts. Confusing the categories changes the accuracy score and leaves the command unchanged. During acceleration, the same confusion could change which power source carries the load.

## Hold the decision rule fixed

For a bus operator deciding whether to replace a fixed rule, I would compare the cost of running the same trip with each controller. In the [passenger load study](../publications/passenger-load/README.md#key-findings), the noon forecast missed the observed load by [20% of the passengers on board](https://arxiv.org/pdf/2010.15239v2#page=24). The estimated trip cost was 2.6869 US dollars with the forecast and 2.7973 US dollars with the fixed rule.

A planner that knew the actual passenger loads in advance achieved the minimum cost of 2.6861 US dollars. I use that figure to judge how close the controller came to the best plan for the trip. [Table 7 and the paragraph below it](https://arxiv.org/pdf/2010.15239v2#page=27) give the costs and identify the reference for each percentage.

To measure what better information is worth, I would keep the planner, route and initial charge fixed. I would give that planner a historical average, a forecast and the observed loads in separate comparisons. The first change in a power command would tell me where the information mattered. Following battery charge and energy use to the end of the route would show how the resulting sequence of decisions affected the trip cost.

## Carry the question into a visual system

A visual assistant can propose a point inside a button and still click outside it. The [screen evaluation](https://arxiv.org/html/2610.25503v1#S7.SS7) measures whether the final point lands inside the intended button. I would also keep every point the model proposed for that screen.

On a recorded screen, I can apply two selection rules to the same candidate points and compare the clicks they would choose. If the candidates include a valid point and the chosen click misses, the selection rule is where I would start. If every point misses, the next question is [which part of the image to show the model](../publications/vlm-small-objects/README.md#methodology).

The decision determines how long I need to follow the consequences. A labeled button lets me judge a click immediately. A power command changes the energy available later, so I follow the vehicle over the rest of the trip.

[Inspect the screen results](../publications/visual-set-reporting/README.md#key-findings) · [Trace a visual count](visual-counts.md) · [Discuss a decision problem](../open-questions/README.md#research-collaboration) · [All publications](../publications/README.md)

[Research topics](../research/README.md) · [Research perspectives](README.md) · [Research home](../README.md)
