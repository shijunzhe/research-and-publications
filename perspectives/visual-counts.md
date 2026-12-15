# When a visual count goes wrong, where should you look first?

[Junzhe Shi](../README.md) · 15 December 2026

I start with the decision the count will support. For a purchase order, I need the right quantity of each item. For an inspection route, I need the right locations. A drawing can give me the correct total and still send an inspector to the wrong places.

A vision-language model answers questions about images in text. It can list objects and their locations, then give a count for each class. I keep the complete reply so I can compare the written counts with the objects the model listed.

## A closer look can bring back the wrong objects too

On [drawing d029](../publications/vlm-small-objects/example/README.md), the whole sheet produced one correct location for three targets. Separate views recovered both missing symbols. The combined list also contained nine extra locations, all from the upper left view. An estimator who used the list length would order twelve items.

![On drawing d029 the split found all three targets and also marked nine similar symbols.](../publications/vlm-small-objects/figures/drawing-comparison.svg)

*The extra locations came from a different region than the recovered symbols.* The panels show the same drawing before and after the split. Green circles mark matches, blue diamonds mark misses and orange crosses mark returned positions without a matching target. Locations are plotted in source pixels using the archived Gemini 3.8 Flash responses.

The [coverage theorem](https://arxiv.org/html/2610.09313v3#S5) explains what the closer views can preserve. Each eligible target must fit inside a view with room for the allowed position error. If increasing detail and reducing the surrounding content each preserve the expected number of detections under the paper’s assumptions, the planned views find at least as many eligible targets in expectation as the full sheet does.

On d029, I would check the similar circles in the upper left view before sending the order. Both recovered symbols were beside a curved counter in a different part of the drawing.

## A correct total can hide mistakes

On [drawing d020](../publications/vlm-small-objects/example/legendspot.csv), the model reported 29 locations for 29 symbols on the full sheet. Three extra marks canceled three misses in the total. An inspector following those points would skip three stops.

The pairing rule determines which locations count as correct. On a labeled drawing, I require a point to fall within the allowed distance of a symbol of the right type. Each point and each symbol can belong to at most one pair. An unpaired symbol identifies a stop to add. An unpaired report identifies a place to inspect before assigning a visit.

## A correct list can survive a wrong report

On [image 028](../publications/visual-set-reporting/example/README.md), the correct quantities were already in the model’s reply. Each of its 173 entries matched a different labeled shape of the right class. The written counts added up to 188. [Figure 3](https://arxiv.org/html/2610.25503v1#S7.F3) shows that the model listed 30 circles and wrote 34 in its summary. Counting the entries recovered the right quantity for every class.

![The input for image 028 shows outlines of five shape classes.](../publications/visual-set-reporting/figures/shapes-028.png)

*The archived reply located every shape in this input.* The outlines identify circles, triangles, squares, stars and pentagons. The image shows the input as the model received it. The [saved evaluation](../publications/visual-set-reporting/example/reported.json) supplies the match count. The image is by Junzhe Shi, Yuan Gan and Shida Jiang under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).

For an archive of completed requests, I want to know how much I can recover from the replies I already have. The authors measured the absolute difference between the reported and correct counts for each class, then added those differences for each image. This measure counts a shortage of circles and a surplus of squares as separate errors.

For GPT-6.1 and Claude Sonnet 5.5 on 50 dense synthetic images, counting the listed objects reduced the sum of absolute count errors across classes by 71% to 84% compared with reading the written counts in the same replies. [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) reports the results separately for replies that gave the counts first and replies that gave the list first.

For a new request, I can also change the instructions. The complete procedure asks for the list first, checks the entries and counts them by class. On the same images, it reduced the error by 85.2% for GPT-6.1 and 98.8% for Claude Sonnet 5.5 relative to the written counts from a request that asked for counts first.

## A practical sequence for reviewing a count

For an order, I first compare the written quantities with the number of listed objects in each class. If they differ, I trace the discrepancy to the individual entries. A shortage of one item and an excess of another can cancel in the total.

For an inspection, I start by placing the points back on the original image. When the job requires both quantities and locations, I use the checked locations to prepare the order. Keeping the image, instructions, raw reply and final list together lets another person follow each quantity back to the drawing.

Each check tells me what to change. On d029 I would check which marks belong in the order. On d020 I would replace the three misplaced stops. On image 028, counting the existing entries resolves the discrepancy.

## Which paper supports the claim?

Cite the [small-object paper](../publications/vlm-small-objects/README.md#when-to-cite) when the question is how a change of view affects the probability of finding a target. Cite the [visual reporting preprint](../publications/visual-set-reporting/README.md#when-to-cite) when the question is how a list of detections becomes a count or a click. A comparison of input choice and reporting rules uses both papers. The examples on d020 and d029 come from the [saved drawing records](../publications/vlm-small-objects/example/legendspot.csv).

[Discuss a counting or selection error](../open-questions/README.md#research-collaboration) · [Which prediction errors change a decision?](prediction-and-decisions.md) · [Open research questions](../open-questions/README.md) · [Research perspectives](README.md) · [Research home](../README.md)
