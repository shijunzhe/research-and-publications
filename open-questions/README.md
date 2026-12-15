# Open research questions

The following proposals ask where a change in a visual system would do the most good. Each starts from an observation in an existing study and names a result that would challenge the proposed explanation.

## Can surrounding detail help a model reject similar symbols?

All nine extra locations on [drawing d029](../publications/vlm-small-objects/example/README.md) came from a region without a target. A plausible explanation is that nearby strokes help distinguish a target from a similar circle. Other labeled drawings with similar circles could help test that explanation.

A comparison could keep the scored region, target size, image dimensions and instructions fixed. One input would surround the region with blank space and the other would show the neighboring source pixels. The prediction is fewer false reports in the central region with the same number of matches. An unchanged false-report count or a loss of matches would challenge that prediction.

## When should a program count the records it receives?

The [173-shape example](../publications/visual-set-reporting/example/README.md) shows why a complete list can be more useful than the written totals. A practical system must decide what to do before it knows which records match real objects.

A study could use openly labeled images and fix each model reply. Compare always reading the stated counts with counting the list when its class names and coordinates satisfy a predefined format. Report class count error separately for replies that pass and fail the format checks. The prediction is that the rule reduces count error on replies that pass. An equal or higher error in that group would challenge the prediction.

## When does a second view change the final action?

The [search study](../publications/vlm-small-objects/README.md#key-findings) measures locations and the [screen comparison](../publications/visual-set-reporting/README.md#key-findings) measures the selected click. A follow-up could ask whether an improved set of candidates translates into a better click at a fixed input budget.

The comparison would hold the selection rule constant and record both the presence of a valid candidate and the success of the selected point. If valid candidates become more common while click success stays flat, examine how the rule chooses among them. If both improve, count the extra views and the input cost required for those gains.

## Research collaboration

[Email Junzhe Shi about a research collaboration](mailto:junzhe@berkeley.edu?subject=Research%20collaboration) with a task where a more accurate prediction could change a decision. A public example or a short description with identifying details removed is enough to start. Please include the decision, the evidence available at the time and the outcome that would make a different method useful.

A particularly useful example is a model that identifies a point inside a button and then clicks elsewhere. Which locations did the model propose, which one did the program select and what would count as a successful click? For a drawing, the corresponding evidence is the target symbol, the reported locations and the quantity needed for the estimate.

[Read the visual counting essay](../perspectives/visual-counts.md) · [Find examples and code](../resources/README.md) · [Research home](../README.md)
