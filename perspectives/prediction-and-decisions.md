# Which prediction errors change a decision?

An engineer choosing a model needs to know what the next step does with its answer. A wrong label can leave the action unchanged. A small error close to a decision boundary can change the action entirely. Following the answer into that decision gives a useful way to compare studies that measure very different things.

## Follow the label into the controller

A driving classifier assigns a label to the current conditions so a controller can choose how to use energy. In the [driving conditions study](../publications/driving-conditions/README.md#key-findings), voting among classifiers reached 91.76% accuracy. In a separate vehicle simulation the reported fuel economy gains ranged from 3.88% to 5.82% relative to the study baseline. The first comparison asks how often the label was right. The second depends on the rule chosen after classification and the driving conditions in the simulation.

Consider a controller that chooses the same power split for two adjacent traffic categories. Confusing those categories costs a correct classification but leaves that action unchanged. A rarer confusion during acceleration could alter the power split. This hypothetical example suggests a useful addition to a table of classification errors. Record the action each mistaken label would select under the same vehicle state.

## Hold the decision rule fixed

The [passenger forecast study](../publications/passenger-load/README.md#key-findings) reports bus operating costs for the morning peak and noon. In [Table 7 of the second preprint version](https://arxiv.org/pdf/2010.15239v2), the proposed controller costs less than a fixed rule in both cases. The reference for the percentages is a planner supplied with actual passenger loads. A reader estimating the savings from replacing the fixed rule can use the dollar amounts for those controllers directly.

A different question is how much the forecast alone is worth. A useful comparison would keep the planner, route and starting charge fixed and supply a historical average, a forecast or the observed load. The time at which a different power decision first appears would help explain any cost difference. This is a proposed comparison.

## Carry the question into a visual system

A visual interface can offer a correct candidate to a selection rule that ultimately chooses another point. The [screen evaluation in the reporting preprint](../publications/visual-set-reporting/README.md#key-findings) measures the point that would be used for the click. A record of every candidate and the selected point could also tell an engineer where to intervene.

The connection between these studies is the evaluation question. For a classifier, preserve the label and the action. For a model reading a screen, preserve the candidates and the chosen point. In each case, changing only the final choice on a fixed record would isolate the influence of that choice. The data, models and units belong to their respective studies.

[Research topics](../research/README.md) · [Research perspectives](README.md) · [Research home](../README.md)
