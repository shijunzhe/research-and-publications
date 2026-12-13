[Junzhe Shi · Research & Publications](../../README.md) / Vision-language models

# Why VLMs Miss Small Objects, and When Zooming In Is Safe

**Junzhe Shi, Yuan Gan, Shida Jiang** · arXiv preprint 2610.09313 · Computer Vision and Pattern Recognition

[Original abstract](https://arxiv.org/abs/2610.09313) · [Full text, v3](https://arxiv.org/html/2610.09313v3) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:dhFuZR0502QC) · [Code and data](https://github.com/shijunzhe/vlm-small-objects) · [BibTeX](cite.bib)

*Research note · 12 December 2026 · Based on the [30 October revision](https://arxiv.org/abs/2610.09313v3) of the [7 October preprint](https://arxiv.org/abs/2610.09313v1)*

## A model misses a symbol. Should you zoom in?

Imagine asking a vision-language model (VLM) to locate every instance of a symbol on an engineering drawing. A close-up of the legend works perfectly. On the full sheet, the model misses half the instances. You try a crop, and the missing symbols reappear.

What fixed the problem? The crop may have made each symbol larger. It also removed hundreds of other marks the model had to search. A single successful crop leaves those two explanations tangled together.

**Try two comparisons.** Give the model more visual tokens for the same region. Then keep the tokens per symbol fixed and give it a smaller region to search. The first comparison tests whether the symbol had enough detail. The second tests whether the call had too much to do. Both effects can be present on the same sheet.

[The paper](https://arxiv.org/html/2610.09313v3) gives a way to plan the views before making a call. Its guarantee concerns expected hit recall under explicit assumptions. The cost of the plan is a separate calculation. In the [worked example below](#why-a-small-change-can-add-four-views), a change of just 0.02 tokens per target side adds four whole views.

## Two reasons the same symbol can disappear

### How much of the model's input does one symbol occupy?

The relevant size is the size **after the image interface has resized the sheet**. Call the number of visual tokens across a target **S**. For a square symbol with side length *m* pixels, a resize factor *s*, and visual tokens spanning *t* pixels on a side, the paper uses *S = m × s / t*. A fractional value describes the scale of the symbol relative to the token grid. It conveys no hard threshold for recognition.

Consider a 30-pixel symbol. If the interface scales the sheet to 40% and each visual token spans 32 pixels, the symbol reaches the model at 12 pixels, or 0.375 tokens across. Doubling the uploaded pixel dimensions may accomplish very little if the interface simply scales the image back down to its input budget.

### How much must the model find and report in one call?

The paper uses **L** for the content a call must handle. The number of targets is one useful proxy. Distractors and the need to return many locations also matter.

A telling comparison in [Section 4.3](https://arxiv.org/html/2610.09313v3#S4) holds the tokens per target fixed. On drawing sheets, packing eight tiles into a single GPT-5.6 call reduced recall from **0.77 to 0.47**. The symbols had the same scale in both conditions. Enlarging them further would answer a different question from asking the model to search fewer tiles at once.

For a practical diagnosis, record the actual input dimensions, the target size after resizing, the number of objects per view and whether the response ended normally. Otherwise an output limit can look like a visual failure.

## What makes a split safe?

A symbol can lie across a tile boundary. With two disjoint tiles, each view may contain only a fragment. Even an overlap can fail if the model receives a smaller rendition of the object than it saw in the full image.

[Section 5.1, Theorems 2 and 3](https://arxiv.org/html/2610.09313v3#S5) connects geometry with two assumptions about the model. On average, for the region being compared, giving the same content more tokens per target must not hurt detection. Cropping away other content at the same target scale must not hurt it either.

Under those assumptions, the plan protects expected hits on targets that were interior to the original view if **every eligible target position has at least one qualifying view**. In that view the target fits, its center has the required margin for the matching tolerance, and its scale is at least the original scale. The paper gives a sufficient construction and a lower bound on image-token cost. The planner takes target dimensions and a matching tolerance into account when it sets the overlap.

There are three practical limits.

- **The model can violate the assumptions.** Section 5.4 reports violations on an input path that sent larger images than the standard setup. Test a new resizing path on a few matched regions before relying on it.
- **A hit and a unique match answer different questions.** Hit recall asks whether a point landed close enough to each target. In a one-to-one evaluation, a prediction can match at most one target. Extra points from overlapping views can lower precision.
- **An expectation is an average.** A particular drawing can still lose detections. Inspect the misses along tile edges as well as the mean score.

## What happened on real drawings?

The following rows are from [v3, Table 2](https://arxiv.org/html/2610.09313v3#S6). The comparison used the rule at a target scale of 1.5 without the optional extra subdivision. It covered 34 LegendSpot drawings and 60 floor-plan mosaics.

| Dataset and model | Whole-image recall | Planned-view recall | Billed input tokens relative to whole |
|---|---:|---:|---:|
| LegendSpot · Gemini 3.8 | 0.62 | 0.90 | 7.6× |
| LegendSpot · GPT-6.1 | 0.97 | 1.00 | 8.6× |
| Floor plans · Gemini 3.8 | 0.25 | 0.43 | 6.8× |
| Floor plans · GPT-6.1 | 0.63 | 0.61 | 4.4× |

Recall here is the per-image mean under one-to-one matching. The paper reports a significant recall gain in five of the ten model–dataset pairs. Of the four rows shown, only the two Gemini 3.8 recall differences had paired 95% bootstrap intervals excluding zero. The token ratios include prompts and reference images.

The first two rows show why measuring a whole-image baseline matters. On LegendSpot, the GPT-6.1 baseline left three percentage points of recall available. That makes the extra cost a very different decision from the one facing a user starting at 0.62. Where a missed symbol is expensive, inspect which particular symbols were recovered before deciding what those points are worth.

## Why a small change can add four views

**A worked example for this note.** These numbers come from the authors' [public planning tool at a fixed revision](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/tools/safe_tiles.py). They describe planned image tokens only. No model ran, and no recall measurement enters the calculation.

![At a target scale of 1.48 the planner uses five columns and four rows. At 1.50 it needs a sixth column in every row, raising image tokens by 20 percent.](tiling-cost.svg)

Take a 9,000 × 6,000 pixel sheet, 30 × 30 pixel targets and a resolution-scaled interface with 32-pixel tokens and an 8,192-token image budget per view. The full sheet gives about 0.370 tokens per target side. The planner chooses a 90 × 90 token canvas for each view, with 30 pixels of overlap in the source image.

At a requested scale of 1.50, each view spans 90 × 30 / 1.50 = **1,800 source pixels**. Five adjacent views have four shared margins. Together they cover 5 × 1,800 − 4 × 30 = **8,880 pixels**. That leaves just 120 pixels of new width to cover. The planner adds a sixth column, with a padded view in each of four rows.

At 1.48, each view spans about 1,824.3 source pixels. The five columns now reach the right edge. The change saves 32,400 planned image tokens per sheet.

| Requested scale | Columns × rows | Planned views | Planned image tokens |
|---:|---:|---:|---:|
| 1.48 | 5 × 4 | 20 | 162,000 |
| 1.49 | 6 × 4 | 24 | 194,400 |
| 1.50 | 6 × 4 | 24 | 194,400 |

**The useful comparison is right at the boundary.** Five columns require a view width of at least (9,000 + 4 × 30) / 5 = 1,824 pixels. That puts the transition near 2,700 / 1,824 ≈ 1.4803 tokens per side for this planner. If a workload includes thousands of similarly sized sheets, it is worth evaluating the plans just below and above that transition. The calculation alone cannot tell us whether the cheaper one finds enough symbols.

### Reproduce the plan

Run the following in an empty directory with Git, a POSIX shell and Python 3. The first two commands retrieve the pinned planner. Planning uses only the Python standard library and requires no image file or API key.

```sh
git clone --filter=blob:none --no-checkout https://github.com/shijunzhe/vlm-small-objects.git &&
git -C vlm-small-objects checkout 342a187a8651db87e9a3b73b5f57aa35dbd9a0b6 -- tools/safe_tiles.py &&
for scale in 1.48 1.49 1.50
do
  python3 vlm-small-objects/tools/safe_tiles.py plan \
    --image-size 9000 6000 --target 30 30 \
    --interface res --token 32 --budget 8192 --s-star "$scale"
done
```

Compare `view_size`, `pitch`, `n_views` and `tokens`. To reproduce the paper's evaluations, follow the [separate instructions for rescoring saved responses](https://github.com/shijunzhe/vlm-small-objects/blob/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6/README.md#reproduce-the-papers-numbers-no-api-calls).

## Where the work fits

[Akyon, Altinuc and Temizel's SAHI work](https://arxiv.org/abs/2202.06934) in 2022 showed how slicing could improve detection of small objects. [Wu and Xie's V*](https://arxiv.org/abs/2312.14135), first posted in 2023, explored how a multimodal model could direct a search toward visual details. The 2026 paper asks a more specific question for someone using a fixed VLM interface. If the target could be anywhere, what must a collection of views cover, and how much can that coverage cost?

The distinction matters as models improve. [Appendix D, Table 8](https://arxiv.org/html/2610.09313v3) measures how much target scale different models needed on controlled images. That threshold can change with the model. A useful habit to carry forward is to remeasure it and then compute the cost of the resulting grid.

## A question worth testing next

**If a split recovers more symbols, does it also produce a better count?** A missed symbol and a duplicate can cancel in the total. A cleaner list can even produce a larger count error if it removes only one of those two mistakes.

One follow-up experiment would compare the whole image and the two plans on either side of the cost boundary, using drawings with individually labeled symbols. Save each raw list and map the locations back to the sheet. On the same outputs, compare counts before and after duplicate removal. Report misses, duplicates, distinct neighbors merged by mistake, absolute count error and billed tokens. If removing duplicates erases newly recovered neighbors, the merge rule is the next part to investigate.

For the separate question of whether a model reports its own list faithfully, see the companion preprint [From Seeing to Reporting](https://arxiv.org/abs/2610.25503). The proposed experiment above remains an open test.

## How to cite the paper

Use Section 4 for the distinction between scale and content, Section 5 for the conditional coverage result, and Table 2 for the drawing benchmarks. The 20-versus-24-view example is a calculation in this note. Cite the pinned planner if reusing it.

Junzhe Shi, Yuan Gan, and Shida Jiang (2026). *Why VLMs Miss Small Objects, and When Zooming In Is Safe*. arXiv:2610.09313 [cs.CV]. [Preprint DOI](https://doi.org/10.48550/arXiv.2610.09313) · [BibTeX](cite.bib) · [Publication record](paper.yml)

[Back to Research & Publications](../../README.md)
