# Why VLMs Miss Small Objects, and When Zooming In Is Safe

**Junzhe Shi, Yuan Gan and Shida Jiang** · [arXiv preprint](https://arxiv.org/abs/2610.09313v3) · First posted 7 October 2026 · Revised 30 October 2026

[Full paper](https://arxiv.org/html/2610.09313v3) · [Code and data](https://github.com/shijunzhe/vlm-small-objects) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:dhFuZR0502QC)

[Summary](#author-summary) · [Results](#key-findings) · [Drawing and replies](example/README.md) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Article PDF](../../fulltext/vlm-small-objects/article.pdf) · [Page text](../../fulltext/vlm-small-objects/article.jsonl)

## Overview

A vision-language model (VLM) found all three instances of a symbol on an engineering drawing, yet its combined list contained twelve locations. When the model saw the whole drawing at once, it found just one of the three. Why did a more complete search give a worse count?

Splitting the drawing into four overlapping views recovered two symbols beside a curved counter. In the upper left view the model also marked nine circles with a different pattern of strokes. A reviewer can now inspect both recovered symbols. An estimator who uses the length of the list as the quantity would go from two items short to nine over.

![The split recovered two targets and added nine false locations on drawing d029.](figures/drawing-comparison.svg)

*The split recovered both missing targets, while all nine unmatched predictions came from the upper left view.* The green circles mark matches, the blue diamonds mark misses and the orange crosses mark unmatched predictions. Both panels show the same LegendSpot drawing, d029, with Gemini 3.8 Flash responses plotted in source pixels. [Inspect the original inputs and replies](example/README.md).

### Original Abstract

The [full original abstract](https://arxiv.org/abs/2610.09313v3) connects the detail a model receives with the number of objects it can find. A visual token is a unit the model uses to represent part of an image. Recall measures the share of targets found. Precision measures the share of reported locations that match targets. The F1 score is their harmonic mean. A low value for either measure pulls that score down.

<details>
<summary>Read the opening of the abstract from the 30 October 2026 preprint</summary>

> Screenshots, documents, engineering drawings, shelves and maps hold many small objects of kinds that change from task to task, and vision-language models (VLMs) promise to find them from an instruction and an example. Yet they see each image through a fixed token budget and miss small objects, so every user, and every agent that calls a model, must choose whether to send an image whole, raise its resolution, split it, or zoom. We show that VLMs miss small objects for two reasons a caller can estimate before any call: an object gets too few visual tokens (S), and a call must search and report too much (L).

Junzhe Shi, Yuan Gan and Shida Jiang, 2026. [Original manuscript text](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/paper_v3/sec/0_abstract.tex) · [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).

</details>

### Author Summary

A vision-language model can miss a small symbol because it sees too little detail or has too much of the drawing to search at once. A closer view can change both conditions. The paper separates these effects and uses them to plan overlapping views before the first model call.

The [coverage rule](https://arxiv.org/html/2610.09313v3#S5) applies to targets that fit inside the original image with room for the allowed position error. Wherever such a target lies, at least one planned view must show it with the same margin and at least the original scale after resizing. The guarantee depends on how the model behaves in every region that fits in both views. The expected number of targets found there must stay the same or increase when the region is shown in finer detail. Showing less surrounding content at a fixed scale must also preserve or increase that expectation. **Under these conditions, the planned views find at least as many of the protected targets in expectation as the whole image does.**

On 34 LegendSpot drawings, mean matched recall for Gemini 3.8 rose from 62.30% with the whole image to 90.14% with planned views. Matched recall is the share of targets on a drawing paired with distinct predictions. The planned views used 7.6 times as many billed input tokens, the units used to charge for the images and instructions. On four drawings in the [archived comparison](example/legendspot.csv), the model found more targets and the count became less accurate. The [archived examples](../../perspectives/visual-counts.md) show why a reader who needs a quantity should also check the extra locations.

### Research Questions

The decision starts with the outcome the reader needs. If a reviewer wants to find every possible location, which regions deserve another look? If the result goes straight into a quantity estimate, how many extra locations accompany the recovered targets? Before paying for either workflow, how much detail reaches the model, and how much would it cost to cover the entire drawing at that detail?

### Keywords

The study separates the effect of magnification from the amount of content a model searches in each view. On LegendSpot drawings it also compares tiling with candidate verification.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Vision-Language Models and Visual Reasoning](../../research/vision-and-language.md) · [Artificial Intelligence (AI) Reliability and Model Evaluation](../../research/model-evaluation.md) |
| Methods | [Image tiling](../by-method.md#image-tiling) · [Scale-controlled comparisons](../by-method.md#scale-controlled-comparisons) · [Geometric coverage analysis](../by-method.md#geometric-coverage-analysis) |
| Research problems | Small-object detection · Visual search · Recall guarantees · Visual counting |
| Applications | [Engineering drawings](../by-application.md#engineering-drawings) · [Computer vision](../by-application.md#computer-vision) |
| Related terms | symbol spotting in engineering drawings |

## Historical Context

By October 2026, researchers already knew how to divide large images into smaller views and how to ask a model where to look next. The open question for a caller with a fixed model was how to protect every possible target location and put a lower bound on the cost of doing so.

### State of the Field

An engineering drawing makes the distinction between searching and recognizing especially clear. The legend supplies a clean example, but the drawing can contain hundreds of similar marks and thousands of lines. A team can train a detector for a stable set of symbols. When the meaning of a mark changes with the legend, it is useful to hand the model a fresh example on each job.

### Prior Work

| Work available before October 2026 | What the researchers could do | What that gives a drawing reader |
| --- | --- | --- |
| [Fan and colleagues, 2021](https://openaccess.thecvf.com/content/ICCV2021/papers/Fan_FloorPlanCAD_A_Large-Scale_CAD_Drawing_Dataset_for_Panoptic_Symbol_Spotting_ICCV_2021_paper.pdf) | FloorPlanCAD provided annotated floor plans for locating and classifying symbols. | A source of labeled drawings for training and testing. |
| [Akyon, Altinuc and Temizel, 2022](https://arxiv.org/abs/2202.06934) | Slicing Aided Hyper Inference divided images into overlapping regions for an existing detector. | A practical way to keep small objects visible during detection. |
| [Wu and Xie, first posted in 2023](https://arxiv.org/abs/2312.14135) | V\* guided a search toward image regions that could answer a visual question. | A way to spend more computation where a particular detail is likely to be. |
| [Liu and colleagues, first posted in 2025](https://arxiv.org/abs/2510.00054) | Their experiments isolated background interference as an explanation for gains from cropping. | A reason to test whether removing surrounding marks helps at unchanged target size. |

### Research Gap

A closer view can enlarge a symbol and reduce the number of similar marks the model must search at once. Which change helped the model find the symbol? For a drawing that needs a complete inventory, how should a search policy cover every possible location?

### What Was New at the Time

The paper turned the choice of views into a condition that can be checked across the entire image. Under explicit assumptions about the model, it characterizes which locations need coverage, proves what can go wrong at an uncovered location and gives a lower bound on the cost of that coverage. This gives a precise way to compare a regular grid with views selected by a model, even before either returns a prediction.

## Scientific Contributions

A proposed split can protect expected hits at every eligible location, even when the locations of the symbols are unknown. The drawing dimensions, reference size and input settings determine the geometry. The assumptions about the model are measurable with paired calls.

### Core Ideas

**Target scale measures how much of the model’s image represents a symbol.** Suppose a symbol is 30 pixels wide. The image service shrinks the drawing to 40% of its original width, leaving the symbol 12 pixels wide. If a visual token spans 32 pixels, the symbol spans 12 / 32 = 0.375 tokens across. The fraction measures the size of the symbol relative to the grid. A symbol can straddle a grid line even when it is narrower than a cell.

The paper calls this scale *S*. For a target of width *w* and height *h*, it uses the side of an equal-area square, *m* = √(*w* × *h*). If *s* is the final resize factor and *t* is the token side in pixels, **S = m × s / t**. For an interface that fits the longer side of a view into a fixed grid, divide the target side by the length of that view and multiply by the number of grid cells along the longer side.

**The work in a call includes both searching and reporting.** The paper calls this content *L*. A model has to scan the view, distinguish similar marks and return a position for every match. A rough target count helps estimate the work. A dense cluster of look-alikes can also make a region expensive to search.

### Methodology

A controlled comparison changes one property of the input at a time. To test scale, show the same region at different effective resolutions. To test load, keep the target scale fixed and vary the surrounding content. Score only targets that are fully visible in both inputs. Use the same request and coordinate convention within each controlled comparison.

The caller measures the target in the original drawing and chooses a desired scale and an allowed position error. The planner then computes the views automatically. It leaves the model calls and the conversion of returned points to the application. In the paper’s main comparison the desired scale is 1.5 tokens per target side, and the allowed distance between a predicted centre and the label is half the equal-area side, denoted by *τ*.

1. Compute the scale of a target in the whole image after all resizing. Use the larger of this scale and the desired scale for the views.
2. Fit each view into the model’s image budget. For views that keep predictions across their whole area, overlap horizontally by the larger of *w* and 2*τ*, and vertically by the larger of *h* and 2*τ*. Cut from the original image so the view can use the available detail.
3. Send the reference and each view in a separate call. Convert the returned centres to coordinates on the original drawing. Keep all points for the main comparison, including repeated reports in an overlap.

Subdividing a crowded view at the same scale costs extra calls. Keeping the original points alongside the new ones preserves every existing hit. The main comparison uses the initial views.

A target that lies on the cut illustrates why the margin matters. For a 30 pixel square and a 15 pixel tolerance, two views that meet at 100 leave a gap between the last usable centre at 85 and the first at 115. Extending each view by 15 pixels makes their usable centres meet at 100.

![An overlap of 30 pixels closes the gap between valid centre positions.](figures/overlap.svg)

*An overlap as wide as the symbol lets either view contain the symbol at the cut.* Teal bars show valid horizontal centre positions for a 30 pixel square, pale ends show the required margins, and the dashed line marks a possible centre 100 pixels from the left edge. The vertical calculation uses the target height.

The model can also judge locations proposed by a program. In the verification experiment, template matching finds patches that resemble the reference symbol. The model accepts or rejects each candidate. The program keeps the location of each accepted candidate. This separates finding places to inspect from deciding what appears there.

### Key Findings

The [packed-view experiment in Table 9](https://arxiv.org/pdf/2610.09313v3#page=34) isolates the cost of asking for more results at once. On 14 full drawing sheets, GPT-5.6 recall fell from 0.77 with separate tiles to 0.47 with eight tiles packed into one call at the same target scale. The paired difference before rounding was −0.31, with a 95% interval from −0.44 to −0.16.

The planned views raised matched recall significantly in five of the ten model and dataset comparisons. The largest gain came from Gemini 3.8 on LegendSpot. Its mean matched recall rose by 27.8 percentage points at 7.6 times the input cost measured in tokens.

**Matched recall and billed input cost for whole images and planned views at a requested scale of 1.5 tokens per target side:**

| Test set | Model | Whole | Planned | Change in percentage points (95% interval) | Input ratio |
| --- | --- | ---: | ---: | ---: | ---: |
| LegendSpot | GPT-6.1 | 0.968 | 0.996 | +2.8 (−0.4 to +8.9) | 8.6× |
| LegendSpot | Claude Opus 5.5 | 0.829 | 0.925 | +9.6 (−0.4 to +20.0) | 5.2× |
| LegendSpot | Gemini 3.8 | 0.623 | 0.901 | +27.8 (+15.4 to +40.5) | 7.6× |
| LegendSpot | Gemini 4 | 0.850 | 0.977 | +12.7 (+4.6 to +23.0) | 7.5× |
| LegendSpot | Qwen3-VL | 0.370 | 0.557 | +18.7 (+6.3 to +32.8) | 6.1× |
| Floor plans | GPT-6.1 | 0.628 | 0.609 | −1.9 (−6.9 to +2.8) | 4.4× |
| Floor plans | Claude Opus 5.5 | 0.510 | 0.560 | +5.0 (−0.4 to +11.2) | 3.1× |
| Floor plans | Gemini 3.8 | 0.249 | 0.430 | +18.1 (+11.2 to +25.2) | 6.8× |
| Floor plans | Gemini 4 | 0.504 | 0.571 | +6.6 (−0.4 to +13.6) | 6.7× |
| Floor plans | Qwen3-VL | 0.052 | 0.117 | +6.5 (+1.9 to +12.1) | 3.5× |

Each drawing has equal weight within its test set. Matched recall is the fraction of labeled targets paired with a prediction within the allowed distance, with each target and prediction used at most once. LegendSpot contains 34 test drawings. The floor plan test contains 60 mosaics, with points near block edges excluded as specified in Appendix C. The changes use unrounded means. Each interval comes from 4,000 paired resamples of drawings or source plans. An interval entirely above zero indicates a gain at this confidence level. The input ratio divides total billed input tokens for the planned views by those for the whole images, including instructions and reference images. The comparison retains duplicate reports from the initial views. [Table 2](https://arxiv.org/html/2610.09313v3#S6) and [released interval estimates](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/paper_v3/generated/tab1.json) supply the values.

On the LegendSpot drawings, asking GPT-5.6 to verify candidates reduced misses per annotated symbol from 0.15 to 0.10 and raised spurious reports from 0.15 to 0.35. For Gemini 3.8 Flash the direction reversed. The relative cost of overlooking a symbol and checking an extra mark helps determine which workflow to use.

[Table 11](https://arxiv.org/pdf/2610.09313v3#page=38) pools one run over the 34 LegendSpot test drawings. A miss is an annotated symbol left unmatched. A spurious report is an extra mark outside the regions used to identify duplicates and displaced points. Both columns count events per annotated symbol. The tiling workflow asks the model to locate symbols in cropped views. The verification workflow asks it to judge proposed locations.

| Model on LegendSpot | How locations are obtained | Misses per symbol | Spurious reports per symbol |
| --- | --- | --- | --- |
| GPT-5.6 | Tiling | 0.15 | 0.15 |
| GPT-5.6 | Verification | 0.10 | 0.35 |
| Gemini 3.8 Flash | Tiling | 0.09 | 0.06 |
| Gemini 3.8 Flash | Verification | 0.21 | 0.02 |

### Supporting Evidence

Each claim below points to the evidence that lets a reader check it. The [evidence record](evidence.yml) gives the exact sources, versions and scope.

| Question | Evidence | Where to check |
| --- | --- | --- |
| What sets the target scale and its cost? | E01 | [Section 4.1](https://arxiv.org/html/2610.09313v3#S4), Equation 1 and the area bound. |
| Does work per call matter at fixed scale? | E02 | [Section 4.3](https://arxiv.org/html/2610.09313v3#S4) and [Table 9 on page 34](https://arxiv.org/pdf/2610.09313v3#page=34), with the same symbol size on 14 sheets. |
| Which locations does the theorem protect? | E03 | [Section 5](https://arxiv.org/html/2610.09313v3#S5), Theorems 2 and 3 and Corollary 1. |
| When do the assumptions hold in the tests? | E04 | [Sections 5.3 and 5.4](https://arxiv.org/html/2610.09313v3#S5) and Appendix F. |
| What did the rule cost on real drawings? | E05 | [Section 6, Table 2](https://arxiv.org/html/2610.09313v3#S6) and the paired estimates above. |
| How much do models differ? | E06, E07 | [Appendices D and J](https://arxiv.org/html/2610.09313v3), recognition thresholds and the experiment that changes crop detail. |
| Can recall rise while the count gets worse? | E08, E09 | [Saved responses](example/README.md) and the [archived analysis of 34 drawings](example/legendspot.csv). |
| Where does the cost jump? | E10 | [Executable calculation](replay.py) using the released planner. |
| What has another research group tested? | E11, E12 | [Later studies](#independent-validation) on photographs and visual questions. |

Page numbers below refer to the [source file](https://arxiv.org/pdf/2610.09313v3) (arXiv preprint v3).

- [E13](https://arxiv.org/pdf/2610.09313v3#page=34) · File pages 34 to 35, Candidate verification and error definitions
- [E14](https://arxiv.org/pdf/2610.09313v3#page=38) · File page 38, Table 11, LegendSpot test drawings

## Understanding the Results

The proof gives a way to protect the chance of finding a symbol wherever it lies. A count depends on the other points in the answer as well. Separating those questions explains how the opening drawing can give such different verdicts.

### Intuitive Explanation

Imagine assigning every possible target centre on the drawing to a view before looking at the answers. Each assigned view must contain the entire symbol and leave the centre at least *τ* inside the region where predictions will be kept. It must also show the symbol at least as large as the whole drawing would. In an overlap, assign the centre to the first view that qualifies.

For each assigned region, first remove surrounding content at the original scale and then enlarge the region. If each step preserves or increases the expected number of hits there, the assigned view finds at least as many targets in expectation as the whole image does in that region. Each eligible centre belongs to exactly one region, so summing these expectations gives the guarantee. The argument also holds when the errors in different calls are correlated.

### Examples and Counterexamples

The saved answer for the lower left view of drawing d029 shows exactly how a location becomes a match. For this view, the model was asked for coordinates from 0 to 1,000 on each axis, measured from the upper left. Its first point is (724, 208) on a 658 × 658 pixel input. The input begins at (0, 628) on the drawing. Converting back gives (0 + 0.724 × 658, 628 + 0.208 × 658) = (476.39, 764.86). The label is at (474.58, 765.75), about 2.02 pixels away. The allowed distance is √(32 × 28) / 2 = 14.97 pixels.

![The lower left input contains two matching symbols near the curved counter.](figures/tile-0-1.png)

*Both positions returned for the lower left view match the symbols beside the curved counter.* The blue rectangle encloses the part of the drawing that the model should search. White space below it pads the image to a square. The [exact system instruction, reference image, user message and replies](example/README.md) let you check every input. In the saved reply below, `cx` and `cy` give the horizontal and vertical coordinates of each centre.

~~~~text
```json
{
  "target_type": "target_symbol",
  "count": 2,
  "shapes": [
    {"type": "target_symbol", "cx": 724, "cy": 208},
    {"type": "target_symbol", "cx": 737, "cy": 393}
  ]
}
```
~~~~

A different failure occurs when a fixed resizing recipe makes a symbol smaller. On the small drawing in [Figure 1c](https://arxiv.org/html/2610.09313v3#S1), a recipe that first resized symbols to 44 pixels reduced their effective scale from 2.86 to 1.40 tokens per side. GPT-5.4 recall fell from 1.00 to 0.75. Checking the scale after resizing would have exposed that risk before the call.

### Assumptions

The guarantee depends on how the model behaves under the actual resizing and prompting procedure. The image service must let the caller preserve a region’s effective scale, for example by padding a smaller crop to the original canvas. First, showing the same source region at a finer scale preserves or increases expected hits. Second, cropping to less surrounding content at the same scale preserves or increases expected hits. Each comparison applies to every region interior to both views. A hit means at least one accepted prediction falls within the allowed distance of the target.

For a plan fixed from the image dimensions and target size before any calls, coverage by qualifying views is sufficient. When target centres are more than twice the tolerance apart, it is also necessary for a guarantee across **all** models satisfying those properties. Leave a location uncovered and a model can satisfy both properties, find the target in the whole drawing and always miss it in the split. Weight each drawing by the reciprocal of its target count to express the guarantee in terms of mean hit recall for the protected targets.

### Limitations

An image service can change the size of a symbol when it resizes an upload. Check the scale the model receives before choosing how to split the drawing. The paper tests whether recall moves in the predicted direction when the target scale or the search area changes.

**Tests of the predicted direction of change in recall:**

| Test inputs | Direction of change in recall | Statistically significant changes out of all comparisons |
| --- | --- | ---: |
| 12 controlled scenes, 8 models | As predicted | 24 of 40 |
| 12 controlled scenes, 8 models | Opposite to prediction | 0 of 40 |
| Other experiments | Opposite to prediction | 4 of 89 |

[Sections 5.3 and 5.4](https://arxiv.org/html/2610.09313v3#S5) and Appendix F report the comparisons. The first two rows refer to the same 40 tests. The four reversals in the other experiments occurred with OpenAI models receiving images larger than the standard inputs prepared by the researchers.

When two target centres are close, the choice of matching rule affects recall. A point within tolerance of both centres gives each target a hit. A one-to-one assignment pairs that point with one target. Hit recall and matched recall coincide when the centres are more than twice the tolerance apart.

### Common Misinterpretations

A perfect count can conceal quite different location errors. On drawing d020, the whole-image answer contained exactly 29 points for 29 targets. Of those points, 26 matched. Three misses and three unmatched points canceled in the total. The planned views recovered all 29 targets and produced 30 points. A quantity check favors the first list, while a location check favors the second.

**The difference between the reported count and the true count equals unmatched predictions minus missed targets.** Repeated reports count as unmatched once a target already has a match. On drawing d029, all nine unmatched points fell on similar circles in the upper left view. Their positions identify which marks a reviewer should compare with the reference symbol.

## Research Evolution

The October revisions expanded the experimental evidence. Later work tested related questions about which pixels survive resizing and which parts of a second look help a model answer a question.

### Publication Timeline

The [arXiv history](https://arxiv.org/abs/2610.09313v3) records all three versions under the same title. The dates below identify public preprint versions. This article uses the third version for all reported measurements.

| Date in 2026 | Record | Why the version matters |
| --- | --- | --- |
| 7 October | [First preprint](https://arxiv.org/abs/2610.09313v1) | The abstract already presents the scale and load account, the overlap rule and its cost. It reports about 177,000 requests on 797 images. |
| 19 October | [Second preprint](https://arxiv.org/abs/2610.09313v2) | This revision retains the earlier study totals in its abstract. Use this link when checking a citation to the intermediate text. |
| 30 October | [Third preprint](https://arxiv.org/abs/2610.09313v3) | The study reports about 187,000 requests to 12 models on 3,398 images. Its released scorer also reads points written with alternative coordinate keys. |

The [dated source record](history.yml) keeps these revisions separate from the date of this article and from subsequent work by other authors.

### Subsequent Developments

A question about a single small detail can favor a different search strategy. On 17 November 2026, [Siddharth Vohra and Min Xu](https://arxiv.org/html/2611.22709v1) reported tests of printed codes and 601 questions about real photographs. Their two-step method first asks where to look, then examines that region. On Gemini, their two-step method used about 40% of the image tokens required by tiling. In their discussion of [reference 28](https://arxiv.org/html/2611.22709v1), Vohra and Xu cite the link between the size of an object in the model’s input and the decision to enlarge or divide the image. For a question about one sign, the model can stop once it finds the sign. For an inventory, every unvisited region can still contain another item.

### Independent Validation

Aidan Andrews tested the effect of enlargement in a different task, answering questions about images. In [Study 3 of *Why Looking Again Works*](https://arxiv.org/html/2612.08138v1), posted on 1 December 2026, Andrews adapted the enlarged preview crop from the drawing study. Andrews kept the conversation up to the image request fixed and varied the crop the model received. Enlarging the crop while limiting its detail accounted for much of the improvement across four combinations of model and budget.

The original drawing experiment in [Appendix J](https://arxiv.org/html/2610.09313v3) separates enlargement from the detail available in the source pixels. On 14 full sheets, enlarging the preview crop raised the F1 score for GPT-5.6 by 0.11 (95% interval 0.02 to 0.26). For Claude Sonnet 5.5, retrieving the original pixels after enlargement raised the score by 0.09 (95% interval 0.02 to 0.19).

[Sources reviewed on 12 December 2026](evidence.yml)

## Relevance Today

The most useful test for a new model is to measure the scale it needs on your symbols, then check the price of reaching that scale across your drawing. Small changes in the desired scale can add a whole column of calls.

### Enduring Contributions

The area calculation explains why large images remain expensive. A drawing of width *W* and height *H* contains *W × H / m²* areas the size of the target. At a desired scale *S*, each such area takes *S²* image tokens. Covering the drawing therefore costs at least **(W × H / m²) × S²** image tokens before overlap. Doubling the required target scale multiplies this lower bound by four. Doubling a single call’s image budget raises the scale ceiling by about 41%.

On a 9,000 × 6,000 pixel drawing with 30 × 30 pixel targets, the planner puts the whole image at about 0.370 tokens per target side. The interface accepts at most 8,192 image tokens per view, with 32 pixels to a token side. At a requested scale of 1.50, the area bound is 135,000 tokens. Theorem 3 adds the margins needed to protect every eligible position. For this drawing the planner gives a lower bound of about 138,427 image tokens for that coverage. The planner uses 90 × 90 tokens per view, so each full view spans 90 × 30 / 1.50 = 1,800 source pixels. Five columns with 30 pixel overlaps cover 5 × 1,800 − 4 × 30 = 8,880 pixels. The last 120 pixels require another column.

![Moving from 1.48 to 1.50 tokens per target side increases planned image tokens by 20 percent.](figures/tiling-cost.svg)

*Increasing the requested scale from 1.48 to 1.50 adds a sixth column and raises planned image cost by 20%.* Each green block represents a view in the first five columns. Orange blocks mark the extra column. Both plans use four rows and charge 8,100 image tokens per view including padding. The calculation covers the image portion of the input.

Five columns fit once each view spans at least (9,000 + 4 × 30) / 5 = 1,824 pixels. Dividing 2,700 by 1,824 puts the boundary at about 1.4803 tokens per side. A request of 1.48 costs 162,000 image tokens. Both 1.49 and 1.50 cost 194,400. A useful experiment is to compare detection quality on either side of that boundary. The planner supplies the costs.

### What Has Changed

A better model can make a previously useful split unnecessary. In [Appendix D, Table 8](https://arxiv.org/html/2610.09313v3), Gemini 3.8 and Gemini 4 used the same 1,090-token grid. On controlled images, the target scale needed for recall and precision to reach 0.90 fell from 0.76 to 0.29 tokens per side. The corresponding 90% intervals were 0.58 to 1.63 and 0.21 to 0.38. The authors resampled 12 base scenes at the models’ default reasoning settings. This gives a way to recalibrate scale when the model changes.

### Practical Applications

For a quantity estimate, the relevant question is how often recovery of missed objects improves the count. The [archived analysis](example/legendspot.csv) covers the released Gemini 3.8 answers for all 34 LegendSpot test drawings. It uses the locations retained after mapping them back to the drawing and the paper’s one-to-one distance rule. The absolute count error is the distance between that list length and the labeled count, regardless of which is larger.

The archived comparison uses Gemini 3.8 Flash responses for whole images and planned views of the same 34 drawings.

| Measure | Whole image | Planned views |
| --- | ---: | ---: |
| Targets matched out of 660 labeled instances | 325 | 542 |
| Returned locations without a match | 119 | 104 |
| Total retained locations | 444 | 646 |
| Mean matched recall per drawing | 62.30% | 90.14% |
| Mean absolute count error in symbols per drawing | 6.88 | 4.29 |
| Total billed input tokens including prompts and references | 84,731 | 644,613 |

Each mean gives equal weight to each drawing. The totals pool locations, so dividing 325 by 660 answers a different question from averaging recall across drawings. The archived run contains 34 whole-image calls and 249 view calls. [Inspect the per-drawing values](example/legendspot.csv) or [reproduce the calculations](#reproduction-instructions).

The planned views recovered a larger share of targets on 19 drawings. Within those 19, the count error fell on 13, stayed equal on two and rose on four. Drawings d009, d020, d028 and d029 are the four cases to inspect when deciding how to review a longer list. Across all 34 drawings, the mean absolute error fell by 88 / 34 = 2.59 symbols.

### When to Use This Method

Use planned views when missing a location matters, the target can occur anywhere and the whole image gives it too little detail. Start with representative labeled drawings. Measure whole-image recall, precision, count error and billed input. On the same drawings, test the planned views and record the extra locations that a reviewer would need to examine. For a dense region that is already legible, try smaller views at unchanged scale.

### When Not to Use This Method

Start with the whole image when it already meets the task’s accuracy requirement. For a single question about a known region, take a crop directly from the original. If a symbol’s meaning depends on a distant label or a continuous line, retain the context that resolves it. When the output goes straight into an estimate, choose the procedure by its count error and review cost on representative sheets.

## Broader Connections

The idea travels best to tasks in which a person can point to each object and check the answer at that position. A task that depends on relationships across the image also needs a way to preserve those relationships.

### Connections to Other Fields

On a satellite image, a vehicle near the border of a crop creates the same geometric problem as a symbol on a floor plan. On a scanned form, the full checkbox might fit in a view while the text that gives it meaning lies outside. To transfer the method to the form, first measure how much context a reader needs to pair the box with its label. Then test whether keeping that whole region in view preserves performance. This is a proposed application of the coverage idea.

### Connections to My Other Research

The companion preprint, [*From Seeing to Reporting*](../visual-set-reporting/README.md), follows the answer from the model’s text through the records a program reads, the set it constructs and the answer the user receives. The two papers meet at the coordinates. A location can be missing from the model’s reply, present in an unfamiliar format or removed when a program combines repeated reports.

Drawing d029 gives a concrete way to tell these cases apart. The lower left reply contains both correct points. A program that treats 724 as a pixel coordinate on a 658 pixel image will discard the first point. Reading it on the requested 0 to 1,000 scale puts it beside the counter. Keeping the raw reply makes that error diagnosable without another model call.

### Modern Interpretations

As of December 2026, an image tool can use these results to decide what to delegate. A model can choose where another look might help. Software can keep the exact crop origin, resizing factor and coordinate convention, then map each point back to the source image. For a task that needs every occurrence, the software can also highlight regions that lack a qualifying view. A human reviewer can then see where a search might have missed something.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [arXiv preprint v3](https://arxiv.org/pdf/2610.09313v3)

### Original Motivation

A person sending a large drawing to a model has to choose the views before knowing where the symbols are. Cropping can both enlarge the symbol and reduce the area the model must search. Separating those effects makes it possible to choose how much of the drawing to send in each request.

### Lessons Learned

The cost of an error depends on how the estimator can find it. An extra mark gives the estimator a place to inspect. A missing symbol can send the estimator back through the entire drawing. I use [Table 11](https://arxiv.org/pdf/2610.09313v3#page=38) to compare how often each search strategy creates those two kinds of work.

The area searched in each request matters even when the symbols stay the same size. On [14 drawing sheets in Table 9](https://arxiv.org/pdf/2610.09313v3#page=34), GPT-5.6 found a smaller fraction of the targets when it received eight views in a single request. That fraction, called recall, fell from 0.77 with separate requests to 0.47 with the views combined.

### What I Would Do Differently Today

I would let an estimator switch between the full drawing and the overlapping views while keeping the reported locations marked on the original sheet. On [drawing d029](example/README.md), both recovered symbols were beside a curved counter, while all nine extra marks came from another part of the drawing. On [drawing d020](example/legendspot.csv), three misses and three extra locations canceled in the total of 29. Highlighting the changes on the drawing would show the estimator where to look even when the total is correct.

## Future Directions

A useful next experiment would ask whether a small amount of context can remove the false locations in an otherwise successful search. The drawing example suggests where to look, and the saved answers supply a baseline.

### Unresolved Questions

The nine extra points on d029 fall on visually similar marks. Which feature distinguishes those marks from the reference for the model? A crop may hide the lines that give a mark its meaning. It may also make the wrong shape look more convincing. A comparison that changes context while holding the centre and scale fixed can separate these explanations.

### Testable Hypotheses

**A context margin may improve precision at the same target scale.** On new labeled drawings, fix the region whose predictions count. Compare a view with blank padding against a view that fills the same padding with neighboring drawing pixels. Keep the central pixels, input dimensions, scale, text and coordinate rules identical. Pair the results by drawing and record unmatched locations, missed targets and absolute count error. The hypothesis predicts fewer unmatched locations and at least as many matched targets. More missed targets would count against it, as would an equal or higher number of unmatched locations.

**A scale of 1.48 may meet the application’s accuracy requirements at a lower input cost than 1.50.** On drawings with the dimensions in the planner example, compare the whole image and the 1.48 and 1.50 plans. Before running the test, set the maximum loss in matched recall the application can tolerate. Measure recall, count error and billed input on the same drawings. Choose 1.48 if the upper bound of the paired interval for recall loss stays within the preset tolerance and the count error meets the application’s requirement.

### Potential Research Opportunities

A dataset of confusing symbol pairs could help researchers study the cost of an extra look. Each example would include the legend, a true match, a similar mark that should be rejected and enough surrounding linework to explain the distinction. Recording the time a reader spends accepting or rejecting a candidate would make it possible to compare methods by the cost of delivering a checked inventory.

## Resources

The [illustrated example](example/README.md) shows the exact input, output and locations for d029. The archived analysis includes an optional Python 3.10 script for readers who want to follow the calculations. The replay uses the standard library and runs offline once the data are on your computer.

### Code

The [research release used here](https://github.com/shijunzhe/vlm-small-objects/tree/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6) contains the original [planner](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/tools/safe_tiles.py) and [experiment scorer](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/experiments/cs_analyze.py). The [replay script for this article](replay.py) reads the saved Gemini 3.8 responses, maps the positions onto the original drawings and computes a one-to-one matching. It checks each drawing’s recall and F1 against the released scores before reporting the count analysis.

### Data

LegendSpot contains 40 drawings with 1,028 annotated instances. Six drawings were used to design the instructions and settings. The other 34 contain the 660 test instances used here. The [example record](example/requests.json) includes the system and user messages for each input format, the five replies and the image paths. The [illustrated transcript](example/README.md) shows the reference, whole image and reconstructed views in the order used by the experiment.

Junzhe Shi, Yuan Gan and Shida Jiang released the [LegendSpot material and model responses](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/LICENSE-DATA) under [Creative Commons Attribution NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The comparison figure adds marks to their drawing. The floor plan images follow the same terms. For the ten drawings that use a separate symbol library, the release provides scores and model answers. The natural image benchmark requires obtaining the original images separately.

### Reproduction Instructions

For the optional script, start in the directory containing `replay.py`. The commands below use Git to download the public research code and data into a new folder. If you already have that revision locally, run the last command with its directory in place of `study`. Use a new filename for the optional table, which stores the results as comma-separated values.

~~~~sh
git clone https://github.com/shijunzhe/vlm-small-objects.git study
git -C study checkout --detach 342a187a8651db87e9a3b73b5f57aa35dbd9a0b6
python3 -B replay.py study --csv my-results.csv
~~~~

The output should give mean matched recall of 0.62300 and 0.90142, and mean absolute count error of 6.88235 and 4.29412. Compare the new file with the [saved per-drawing results](example/legendspot.csv). The planner should return 20, 24 and 24 views for the requested scales of 1.48, 1.49 and 1.50 respectively.

For a direct check of a model response, open the [lower left input](figures/tile-0-1.png) and its [complete instructions and output](example/README.md#lower-left-view). Follow the coordinate conversion in [Examples and Counterexamples](#examples-and-counterexamples). The full study’s [reproduction instructions](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/README.md#reproduce-the-papers-numbers-no-api-calls) cover the other models and datasets.

To trace the verification comparison, follow the candidate selection on [page 34](https://arxiv.org/pdf/2610.09313v3#page=34) and read the adjacent rows for each model in [Table 11](https://arxiv.org/pdf/2610.09313v3#page=38). The middle columns separate repeated marks on an object from marks near a missed object.

## Citation

Choose the source that supports the claim you are making. The paper establishes the guarantee and reports the experiments. The [saved drawing comparison](example/legendspot.csv) and the cost example illustrate how to apply those results to a particular decision.

### When to Cite

Cite [Section 4](https://arxiv.org/html/2610.09313v3#S4) for the distinction between target scale and content per call. Cite [Section 5 and Appendix A](https://arxiv.org/html/2610.09313v3#S5) for the exact coverage condition, assumptions and minimum cost. Cite [Table 2](https://arxiv.org/html/2610.09313v3#S6) for measured recall and billed input. Cite Appendix J for the effect of enlarging an existing crop versus reading the original pixels.

If you reuse the count comparison, identify the saved Gemini 3.8 run, the 34 test drawings and the rule for counting retained points. Include the [replay script](replay.py) and [per-drawing results](example/legendspot.csv) with your calculation. For the 20 versus 24 view calculation, give the planner revision, dimensions and scale settings so another reader can reproduce it.

For an independent comparison of how cropping changes a model’s input, cite [Study 3 in Andrews](https://arxiv.org/html/2612.08138v1). For a complete list whose written counts disagree, cite [Figure 3 of the reporting study](https://arxiv.org/html/2610.25503v1#S7.F3).

For the choice between locating symbols in tiles and verifying proposed locations, cite [Table 11](https://arxiv.org/pdf/2610.09313v3#page=38). Give the model name and report misses and spurious marks per annotated symbol together.

### BibTeX

Junzhe Shi, Yuan Gan and Shida Jiang (2026). *Why VLMs Miss Small Objects, and When Zooming In Is Safe*. arXiv:2610.09313, version 3. [Persistent identifier](https://doi.org/10.48550/arXiv.2610.09313) · [Download the BibTeX citation](cite.bib) · [Structured publication record](paper.yml)

### References

The [reference file](references.bib) contains the sources used for the comparisons. The historical discussion draws on [FloorPlanCAD](https://openaccess.thecvf.com/content/ICCV2021/papers/Fan_FloorPlanCAD_A_Large-Scale_CAD_Drawing_Dataset_for_Panoptic_Symbol_Spotting_ICCV_2021_paper.pdf), [Slicing Aided Hyper Inference](https://arxiv.org/abs/2202.06934), [guided visual search](https://arxiv.org/abs/2312.14135) and [background interference](https://arxiv.org/abs/2510.00054). The later comparisons draw on [*From Seeing to Reporting*](https://arxiv.org/abs/2610.25503v1), [*Know When to Zoom*](https://arxiv.org/abs/2611.22709v1) and [*Why Looking Again Works*](https://arxiv.org/abs/2612.08138v1).

## Revision History

On December 15, 2026, the guide added the comparison of misses and spurious marks under tiling and verification. It also explains the link between the drawing experiment and the independent study of visual question answering.

The guide dated 12 December 2026 used the 30 October preprint and the archived drawing examples. The 13 December revision connects the locations on d029 to the separate study of how a model reports a set of objects. The comparison of d020 and d029 uses the saved per-drawing records. The 14 December revision links the drawing evidence to the [comparison of search and reporting errors](../../perspectives/visual-counts.md) and separates the conditions for protecting recall from the evidence for a correct count.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
