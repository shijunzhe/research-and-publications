# Open research questions

The following proposals ask where a change in a visual system would do the most good. Each starts from an observation in an existing study and names a result that would challenge the proposed explanation.

## Can surrounding detail help a model reject similar symbols?

All nine extra locations on [drawing d029](../publications/vlm-small-objects/example/README.md) came from a region without a target. A plausible explanation is that nearby strokes help distinguish a target from a similar circle. The drawing identifies a useful place to look. Testing that explanation would require additional labeled sheets.

A comparison could keep the scored region, target size, image dimensions and instructions fixed. One input would surround the region with blank space and the other would show the neighboring source pixels. The prediction is fewer false reports in the central region with the same number of matches. An unchanged false-report count or a loss of matches would challenge that prediction.

## When should a program count the records it receives?

The [173-shape example](../publications/visual-set-reporting/example/README.md) shows why a complete list can be more useful than the written totals. A practical system must decide what to do before it knows which records match real objects.

A study could use openly labeled images and fix each model reply. Compare always reading the stated counts with counting the list when its class names and coordinates satisfy a predefined format. Report class count error separately for replies that pass and fail the format checks. If well-formed but incomplete lists erase the benefit, a format check alone would be a poor basis for that decision.

## When does a second view change the final action?

The [search study](../publications/vlm-small-objects/README.md#key-findings) measures locations and the [screen comparison](../publications/visual-set-reporting/README.md#key-findings) measures the selected click. A follow-up could ask whether an improved set of candidates translates into a better click at a fixed input budget.

The comparison would hold the selection rule constant and record both the presence of a valid candidate and the success of the selected point. If valid candidates become more common while click success stays flat, examine how the rule chooses among them. If both improve, count the extra views and the input cost required for those gains.

## Research collaboration

A useful starting point for a collaboration is an example where a better intermediate result could change a real decision. For a drawing, describe the target, the positions reported and the quantity someone needed. For a screen task, explain what made a candidate click valid. A public image or a short de-identified description is enough to frame the question.

You can reach Junzhe Shi through the author contact link in the submission history of the [visual reporting preprint](https://arxiv.org/abs/2610.25503v1). Please include the task, the evidence available and the result that would make a different approach worthwhile.

[Read the visual counting essay](../perspectives/visual-counts.md) · [Find examples and code](../resources/README.md) · [Research home](../README.md)
