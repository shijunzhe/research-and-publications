# From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models

## Overview

**How can a model list every shape correctly and still give the wrong count?**

Junzhe Shi, Yuan Gan, Shida Jiang

Preprint · arXiv · 2026 · Not submitted for publication

[Publication record](https://arxiv.org/abs/2610.25503) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:7PzlFSSx8tAC)

[Summary](#author-summary) · [Results](#key-findings) · [Input and reply](example/README.md) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The paper studies vision-language models (VLMs), which answer questions about images in text. The [original abstract](https://arxiv.org/abs/2610.25503v1) describes the reporting problem, the mathematical results and the evaluations. The summary below follows a single saved answer through that process.

### Author Summary

A vision-language model can locate every object in an image and still give the wrong count. In a [saved reply](example/README.md), GPT-6.1 listed all 173 shapes correctly, but its counts for the different shapes added up to 188. Counting the entries in that same reply recovered the correct answer without another model call.

The paper separates what the model reports from what software does with the report. On 50 dense synthetic images, the authors compared the written counts with counts obtained from the lists in the same replies. They measured the absolute error for each class and added those errors across classes. Reading the lists reduced that error by 71% to 84% for GPT-6.1 and Claude Sonnet 5.5. The comparison in [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) holds the entire reply fixed, so the gain can be attributed to how the answer was read.

The paper also proves exactly when deleting reported locations improves a result on a labeled image. Suppose a missed object costs as much as a false report. Deletion helps if and only if the number of matches lost is less than half the number of records removed. To apply the rule, match the remaining locations to the labels again. Another record may still identify the same object.

### Research Questions

Can a different way of reading the same reply improve the final answer? Which errors require a new view or another candidate?

### Keywords

Search terms include visual counting, vision-language models, object localization, set prediction and screen interaction.

## Historical Context

### State of the Field

By October 2026, researchers could ask a vision-language model for a number, inspect information inside the model or let a program operate on its detections. These options expose different evidence. A reader using a hosted model can inspect the reply even when the model’s internal computations are inaccessible.

### Prior Work

[Gupta and Kembhavi (2023)](https://arxiv.org/abs/2211.11559) showed how a program could combine visual operations to answer a question. Once the program has a collection of objects, counting them can be an ordinary software operation.

[Pang and colleagues (2026)](https://proceedings.mlr.press/v306/pang26c.html) used synthetic Go boards to distinguish identifying individual objects, representing a quantity and producing a numeral. [El-Shangiti and colleagues (2026)](https://arxiv.org/abs/2607.09544) examined internal model representations and found that they can contain useful information about a count even when the model reports an incorrect number.

The [small-object preprint of October 7](https://arxiv.org/abs/2610.09313v1) studies the choice of views before a response is generated. The reporting study begins with a different observation. The locations in a single reply may already contain the information the user needs.

### Research Gap

When a prompt changes, both the detected objects and the way the model reports them can change. How much of a count error can a user recover from a reply that has already been paid for?

### What Was New at the Time

The study isolates the effect of reading an answer by holding the entire model reply fixed. Counting its records by class and comparing that count with the written totals requires access only to the response. The authors then examine what changes when the request itself asks for the list first. This separation lets a reader distinguish the value of processing an existing answer from the value of requesting a different one.

## Scientific Contributions

![One reply with locations and counts. Read the locations by class. Compare the list with the stated totals.](figures/decision.svg)

*Counting the locations in a saved answer by class reveals whether the written totals agree with the list.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

A visual answer can be inspected at each decision that produced it. The model writes a reply, software reads candidate records, a selection rule retains a set, and the application delivers a count or a click. Preserving those stages makes it possible to locate a loss of information.

### Methodology

The list-first protocol asks for one class and position per object before requesting totals. The decoder accepts declared names, maps allowed synonyms and counts records by class. The evaluation pairs predictions and labels one to one. For a screen click, the system instead groups candidate points, chooses a representative for each group and selects a final point. When the list fails the checks in Section 5, the counting procedure can fall back to the stated counts.

The paper gives an exact test for deleting detections. With equal costs for false reports and missed targets, deleting records improves the set precisely when the matches lost are fewer than half the reduction in scored records. The matching must be evaluated again because another record may take over a match. If locations are also averaged, Proposition 3 separates that movement from the effect of selection.

### Key Findings

On 50 dense synthetic images with five classes, counting the records in the same reply reduced per-class count error by 71% to 84% for GPT-6.1 and Claude Sonnet 5.5. The complete single-call procedure also changed the instructions and how records were accepted. Compared with asking for counts first, that procedure reduced per-class count error by 85.2% for GPT-6.1 and 98.8% for Claude Sonnet 5.5.

On 600 screen targets in the ScreenSpot-Pro benchmark, combining candidates from three models gave a miss rate of 9.33%. The reported miss rates were 13.67% for two-stage zoom with GPT-6.1 and 12.67% for a vote over three zoom attempts. Here a miss means the final click falls outside the target region.

The error measure adds up the absolute differences between predicted and actual counts for each class. An extra circle and a missed square both contribute to the error even if the overall total is correct.

The choice of comparison depends on the decision a developer faces.

| Decision | Inputs held fixed | Evidence to inspect |
| --- | --- | --- |
| Can software recover a count from this answer? | The image, instructions and complete reply stay fixed. | [Figure 3](https://arxiv.org/html/2610.25503v1#S7.F3) shows the locations, their matching labels and the totals in one reply. |
| Should the next request ask for a list first? | Both procedures use the same images and one model call per image. | [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) separates the effect of reading the list from the complete change of procedure. |
| Which candidate should a program click? | Each method is evaluated on the same 600 screen targets. | [Section 7.7](https://arxiv.org/html/2610.25503v1#S7.SS7) reports the proportion of selected clicks outside the target. |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/html/2610.25503v1) · Section 5 and Propositions 1 to 4
- [E2](https://arxiv.org/html/2610.25503v1#S7.T8) · Section 7.2 and Table 8, same-response readout and full protocol on dense synthetic scenes
- [E3](https://arxiv.org/html/2610.25503v1) · Propositions 1, 2 and 3
- [E4](https://arxiv.org/html/2610.25503v1#S7.F3) · Figure 3, panels a to c, and the saved evaluation for dense image 028
- [E5](https://arxiv.org/html/2610.25503v1#S7.SS7) · Section 7.7, 600-target screen evaluation and Figure 1c

## Understanding the Results

### Intuitive Explanation

A packing list and the quantity on its cover can be checked against each other before anyone opens the box. Checking whether the box actually contains those items still requires an inventory.

### Examples and Counterexamples

The saved input shows circles, triangles, squares, stars and pentagons. In the [raw reply](example/reply.json), the first record is `{"type":"pentagon","x":153,"y":57}`. On the requested scale of 0 to 1,000, the horizontal coordinate increases to the right and the vertical coordinate increases downward from the upper left. Suppose a program omits a circle and records a second circle in two rows. The count would still be right. Checking each location against a different labeled object would reveal both errors.

![The synthetic input contains circles, triangles, squares, stars and pentagons.](figures/shapes-028.png)

*The list matched every shape on this image even though the stated totals were wrong. The outlines determine the five classes. The image shows the input as the model received it. The [original prompt, response and saved evaluation](example/README.md) include the coordinate convention and attribution to Shi, Gan and Jiang under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/).*

### Assumptions

For the opening example, the evaluator accepts a match within 20 image pixels of a target of the same class. The reply uses a coordinate scale from 0 to 1000 on each axis. A rotated square remains a square.

### Limitations

The rule for keeping a location affects the final count. A program that requires agreement between replies can discard a real shape that the model reported once.

### Common Misinterpretations

Comparing the written total with the length of the list tests whether the reply is consistent. Matching each entry to a labeled position tests whether the model found every shape.

## Research Evolution

### Publication Timeline

The preprint is public on arXiv and has not been submitted for publication.

- [2026-10-18](https://arxiv.org/abs/2610.25503v1) · The authors posted the first arXiv version.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

The [October 30 revision of the companion paper](https://arxiv.org/abs/2610.09313v3) examines which views preserve the expected number of targets found. Its archived drawings provide a useful comparison with the synthetic counting task. In one drawing the view change recovered the missing symbols and introduced extra locations.

### Independent Validation

Table 8 of the preprint isolates the effect of counting records in a fixed reply. The [image and archived answer](example/README.md) let readers compare the written totals, the listed shapes and the labels. The studies of internal representations examine an earlier step, how the model encodes the objects.

[Sources reviewed on 13 December 2026](evidence.yml)

## Relevance Today

### Enduring Contributions

Keeping the original reply makes it possible to isolate a counting error without another model call.

### What Has Changed

The archived examples now let a developer decide whether another model call would address the failure. When the returned list omits a target that appears in a [drawing](../vlm-small-objects/example/README.md), a closer view can help. When the [shape list](example/README.md) already contains a match for every target and no extras, software can recover the counts from the stored locations.

### Practical Applications

An inventory application can store the raw reply, normalized classes and original coordinates together. Counting the stored list is useful when the user needs to inspect individual items.

### When to Use This Method

Use this check when a reply contains item-level records and the requested quantity can be derived from them.

### When Not to Use This Method

For overlapping crops, reconcile positions in the full image first. Counting every local record directly can double-count objects at crop boundaries.

## Broader Connections

### Connections to Other Fields

A document parser can likewise return line items and an invoice total. Discounts and taxes must be represented before the two can be reconciled.

### Connections to My Other Research

The [small-object study](../vlm-small-objects/README.md) shows a drawing where a more complete search added false locations. Counting that list exactly would still give the wrong quantity. On [image 028](example/README.md), the list itself was correct. Comparing the two examples shows when a change to the input can help and when the software already has the information it needs.

### Modern Interpretations

A visual system can expose an audit trail by keeping the raw locations, the choices made during matching and the records used for the final answer.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Table 8, counts from the same reply](https://arxiv.org/html/2610.25503v1#S7.T8)

### Original Motivation

A wrong count can arise at several stages. The model may miss a shape, the program may discard a valid entry, or the written totals may disagree with the list. The study asks which of these failures can be identified and corrected using the response already available to the user.

### Lessons Learned

A developer can check whether the list agrees with the written totals before inspecting the image. For [image 028](example/README.md), the model listed 173 shapes and reported class counts that added up to 188. Matching each entry to a labeled shape shows why counting the list gives the correct answer.

### What I Would Do Differently Today

A useful test for a screen task would trace each proposed click from the model’s reply to the final selection. If every candidate falls outside the target, the search needs attention. If a candidate lands inside the target and the program selects a point outside it, the selection rule is the place to look.

## Future Directions

### Unresolved Questions

Does list counting still help when several class names denote nearby but distinct objects?

### Testable Hypotheses

On the same replies, compare stated totals with totals decoded using a fixed vocabulary. The prediction is lower absolute error by class for list counting. Equal or higher error would refute it.

### Potential Research Opportunities

Build an evaluation set with paired object locations and final user questions. It would let a designer decide whether to spend the next call on another view or on choosing among existing candidates.

## Resources

### Code

The released project contains the original prompts, replies and saved evaluations. [Open the project.](https://github.com/shijunzhe/vlm-set-reporting/tree/d550dcf8e03652d7c2cd099c5a02dc82007fff25)

### Data

The synthetic scene release includes the images, labels, prompts and replies. The screen benchmark has its own distribution terms.

### Reproduction Instructions

Open [image 028 and the original messages](example/README.md). The system message defines the coordinate scale. The user message requests a list and then totals. Compare the [raw answer](example/reply.json) with the [saved evaluation](example/reported.json). The fields `matched` and `stated_total` give the number of matched records and the sum of the stated counts. Figure 3 links those quantities to the original image. For a comparison across images, follow the rows of Table 8 for the same model and instructions before reading the rows that change the request.

## Citation

### When to Cite

Cite [Figure 3](https://arxiv.org/html/2610.25503v1#S7.F3) for the single response that contained 173 matched records and written totals of 188. Use [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) to distinguish the effect of counting an existing list from the effect of changing the entire procedure. Cite the [600-target evaluation](https://arxiv.org/html/2610.25503v1#S7.SS7) for click selection. Propositions 1 to 3 specify when deleting or moving points improves the matched set.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `shi2026visualsetreporting`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Visual Programming: Compositional Visual Reasoning Without Training](https://arxiv.org/abs/2211.11559) (2023).
- [Unveiling the Visual Counting Bottleneck in Vision-Language Models](https://proceedings.mlr.press/v306/pang26c.html) (2026).
- [The Count Is There, but Misaligned: Understanding and Correcting Counting Failures in VLMs](https://arxiv.org/abs/2607.09544) (2026).
- [Why VLMs Miss Small Objects, and When Zooming In Is Safe](https://arxiv.org/abs/2610.09313) (2026).

## Revision History

This guide was revised on December 14, 2026, using [arXiv 2610.25503v1](https://arxiv.org/html/2610.25503v1). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
