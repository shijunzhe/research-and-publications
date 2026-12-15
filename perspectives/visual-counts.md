# When a visual count goes wrong, where should you look first?

A reviewer can often choose the next step by asking for the locations behind a count. A vision-language model answers questions about images in text. Its answer can include a location for each object, a total for each class and a final count. Keeping those parts together lets a reader check whether the error appeared during search or in the report.

## A closer look can bring back the wrong objects too

On [drawing d029](../publications/vlm-small-objects/example/README.md), the whole sheet produced one correct location for three targets. Separate views recovered both missing symbols. The combined list also contained nine extra locations, all from the upper left view. An estimator who used the list length would order twelve items.

![On drawing d029 the split found all three targets and also marked nine similar symbols.](../publications/vlm-small-objects/figures/drawing-comparison.svg)

*The extra locations came from a different region than the recovered symbols.* The panels show the same drawing before and after the split. Green circles mark matches, blue diamonds mark misses and orange crosses mark returned positions without a matching target. Locations are plotted in source pixels using the archived Gemini 3.8 Flash responses.

The [coverage result](../publications/vlm-small-objects/README.md#methodology) explains why a closer look can be valuable. A view must preserve target size and leave enough room around the complete target for the allowed position error. If finer detail and less surrounding content each preserve expected hits under the paper’s conditions, the planned views yield at least as many hits on eligible targets, in expectation, as the whole image does. The cost of checking extra marks enters a different decision. A reviewer on d029 would learn more by inspecting the similar circles in the upper left than by counting the same list again.

## A correct total can hide mistakes

The full-sheet answer on [drawing d020](../publications/vlm-small-objects/example/legendspot.csv) returned 29 positions for 29 targets. The saved comparison records three missed positions and three false reports. A quantity check would accept that answer. A person using the locations to plan an inspection would miss three stops.

This example puts the choice of measurement before the choice of algorithm. A reviewer who needs positions can pair each reported point with at most one labeled target and examine the remaining points on both sides. A reviewer who needs quantities can also compare the counts within each class, where a substitution can disappear in the overall total.

## A correct list can survive a wrong report

The [reply for image 028](../publications/visual-set-reporting/example/README.md) gives the opposite diagnosis. Each of its 173 records matched a labeled shape. The written class counts in the same reply added up to 188. In this case, software could recover the correct counts from the records already present.

![The input for image 028 shows outlines of five shape classes.](../publications/visual-set-reporting/figures/shapes-028.png)

*The archived reply located every shape in this input.* The outlines identify circles, triangles, squares, stars and pentagons. The image shows the input as the model received it. The [saved evaluation](../publications/visual-set-reporting/example/reported.json) supplies the match count. The image is by Junzhe Shi, Yuan Gan and Shida Jiang under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).

Holding a reply fixed isolates what a change in reporting can accomplish. In [Table 8 of the preprint](https://arxiv.org/html/2610.25503v1), counting the raw records reduced per-class error by 71% to 84% in the fixed-reply comparison. The complete protocol also changes how the model is asked to respond. On 50 synthetic images, the reported reductions against asking for counts first were 85.2% for GPT-6.1 and 98.8% for Claude Sonnet 5.5. A team deciding whether to modify an existing archive needs the fixed-reply result.

## A practical sequence for reviewing a count

Start by keeping the image, complete instructions, raw reply and the list actually used. Compare the written counts with the class totals implied by that list. If they disagree, inspect how the software reads and aggregates records. If they agree, place the points back on the image and look for missing targets, repeated reports and similar objects. The first check can run on a saved reply. The second needs image evidence or checked labels.

The location of the error determines which result to cite. The [small-object paper](../publications/vlm-small-objects/README.md#when-to-cite) covers the search conditions and cost of the views. The [reporting paper](../publications/visual-set-reporting/README.md#when-to-cite) covers how a set of records becomes a count or a selected point. The drawing examples above come from the archived replies accompanying the guide.

## Which paper supports the claim?

Cite the [small-object paper](../publications/vlm-small-objects/README.md#when-to-cite) when the question is how a change of view affects the probability of finding a target. Cite the [visual reporting preprint](../publications/visual-set-reporting/README.md#when-to-cite) when the question is how a list of detections becomes a count or a click. A comparison of input choice and reporting rules uses both papers. The examples on d020 and d029 come from the [saved drawing records](../publications/vlm-small-objects/example/legendspot.csv).

[Open research questions](../open-questions/README.md) · [Research perspectives](README.md) · [Research home](../README.md)
