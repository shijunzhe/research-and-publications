# Junzhe Shi, PhD

I develop methods to improve the reliability of artificial intelligence (AI) systems. My current research focuses on vision-language models (VLMs), visual reasoning and model evaluation.

My recent work examines why vision-language models miss small objects in complex images and how they can report an incorrect count even when they locate every object. I develop theoretical and computational methods to address these failures.

I am the Chief Technology Officer at [Quotr.ai](https://quotr.ai/), where we build AI systems that interpret construction drawings and estimate project costs.

I earned my Ph.D. at UC Berkeley, where I focused on systems engineering.

**[Google Scholar](https://scholar.google.com/citations?user=Fh8qFr4AAAAJ&hl=en) · [ORCID](https://orcid.org/0000-0003-2337-231X) · [GitHub](https://github.com/shijunzhe)**

## Current research interests

* [Vision-Language Models](research/vision-language-models.md) · What should a model see before it searches a large image?
* [Visual Reasoning and Perception](research/visual-reasoning.md) · How does a model turn locations into a count or a screen action?
* [AI Reliability and Model Evaluation](research/model-evaluation.md) · Which errors survive when the final answer looks correct?

## Featured research

### When does zooming in find more symbols but give a worse count?

On a drawing with three targets, splitting the sheet into overlapping views recovered both missing symbols. The combined list contained twelve locations. The nine extra marks came from a region with similar circles. The paper gives conditions for protecting the expected number of targets found. The saved drawing shows why a count also depends on false reports.

[Why VLMs Miss Small Objects, and When Zooming In Is Safe](publications/vlm-small-objects/README.md)<br>Junzhe Shi, Yuan Gan, Shida Jiang · Preprint · 2026

[Read the guide](publications/vlm-small-objects/README.md) · [Evidence](publications/vlm-small-objects/README.md#supporting-evidence) · [Inspect the drawing and replies](publications/vlm-small-objects/example/README.md) · [Paper](https://arxiv.org/abs/2610.09313v3) · [When to cite](publications/vlm-small-objects/README.md#when-to-cite) · [BibTeX](publications/vlm-small-objects/cite.bib)

### How can a model locate all 173 shapes and report 188?

In a saved response, every shape had a matching location. The model’s written counts by class still added up to 188. Counting the existing records recovered the correct total without another model call. The preprint separates the effect of reading the same reply differently from the effect of changing the instructions.

[From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](publications/visual-set-reporting/README.md)<br>Junzhe Shi, Yuan Gan, Shida Jiang · Preprint, not submitted for publication · 2026

[Read the guide](publications/visual-set-reporting/README.md) · [Evidence](publications/visual-set-reporting/README.md#supporting-evidence) · [Inspect image 028 and the full response](publications/visual-set-reporting/example/README.md) · [Paper](https://arxiv.org/abs/2610.25503v1) · [When to cite](publications/visual-set-reporting/README.md#when-to-cite) · [BibTeX](publications/visual-set-reporting/cite.bib)

[Where did the count go wrong?](perspectives/visual-counts.md) Compare a drawing with extra marks, a correct total that hides missed locations and a correct list with a wrong total.

## Research topics

What evidence makes a prediction reliable enough to act on? My earlier work with colleagues examines how accuracy changes with the [forecast horizon in battery reuse](publications/imoe/README.md#key-findings) and when a [filter understates uncertainty](publications/covariance-recalibration/README.md#key-findings).

The [reading paths](research/README.md) connect these questions to peer-reviewed work on prediction, uncertainty and learning.

* [Machine learning for battery reuse](publications/imoe/README.md) · *Nature Communications* (2026)<br>
  The battery forecasting study uses a short charging record and the proposed duty cycle to predict how a retired cell will age.
* [Reliability of uncertainty estimates](publications/covariance-recalibration/README.md) · *Automatica* (2026)<br>
  The nonlinear filtering study identifies conditions under which an estimator understates uncertainty and proves when recalibration is unbiased.
* [Reinforcement learning with prior experience](publications/warm-start/README.md) · *IEEE Transactions on Transportation Electrification* (2021)<br>
  The hybrid vehicle study asks how much learning time an existing controller can save by supplying a starting policy.

[Machine Learning and Prediction](research/machine-learning.md) · [Reinforcement Learning](research/reinforcement-learning.md) · [Estimation and Uncertainty](research/estimation.md)

[Energy Systems](research/energy.md) · [Transportation and Control](research/transportation.md)

## Research perspectives and open questions

The [research essays](perspectives/README.md) connect measurements to the decisions they inform.

* [Which prediction errors change a decision?](perspectives/prediction-and-decisions.md)
* [How could a second view change a screen action?](open-questions/README.md#when-does-a-second-view-change-the-final-action)
* [Research collaboration](open-questions/README.md#research-collaboration)
* [Examples and reuse](resources/README.md#using-the-materials)

## All publications

The collection includes 20 journal articles, 4 conference papers and 3 preprints. Software and working papers appear separately in [supplementary records](resources/README.md#supplementary-records).

[By topic](publications/README.md) · [By year](publications/by-year.md) · [BibTeX](publications.bib) · [Structured catalog](publications.yml)

## Resources and academic profiles

The [resource guide](resources/README.md) links to saved examples, software, data access information and citation guidance. [Report a correction or ask about reuse](resources/README.md#questions-and-corrections).

[Google Scholar](https://scholar.google.com/citations?user=Fh8qFr4AAAAJ&hl=en) · [ORCID](https://orcid.org/0000-0003-2337-231X) · [GitHub](https://github.com/shijunzhe)
