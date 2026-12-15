# Junzhe Shi, PhD

Junzhe Shi develops theoretical and computational methods to improve the reliability of artificial intelligence (AI) systems. His current research focuses on vision-language models (VLMs), visual reasoning and model evaluation.

His recent work examines why VLMs miss small objects in complex images and how they can locate every object yet report an incorrect count.

Shi is the Chief Technology Officer at [Quotr.ai](https://quotr.ai/), where he and his team build AI systems that interpret construction drawings and estimate project costs.

He earned his PhD at UC Berkeley, where his research focused on systems engineering.

**[Google Scholar](https://scholar.google.com/citations?user=Fh8qFr4AAAAJ&hl=en) · [ORCID](https://orcid.org/0000-0003-2337-231X) · [GitHub](https://github.com/shijunzhe) · [Email](mailto:junzhe@berkeley.edu)**

## Current research interests

* [Vision-Language Models](research/vision-language-models.md) · What should a model see before it searches a large image?
* [Visual Reasoning and Perception](research/visual-reasoning.md) · How does a model turn locations into a count or a screen action?
* [AI Reliability and Model Evaluation](research/model-evaluation.md) · Which errors survive when the final answer looks correct?

Shi and his collaborators also study how much confidence a decision maker can place in a prediction. Their peer-reviewed work examines [how far ahead a battery forecast remains useful](publications/imoe/README.md#key-findings) in *Nature Communications* and [when a filter understates uncertainty](publications/covariance-recalibration/README.md#key-findings) in *Automatica*.

## Featured research

### When does zooming in find more symbols but give a worse count?

On drawing d029, overlapping views recovered both missing symbols and added nine extra marks. The model returned twelve locations for three targets. The [coverage theorem](https://arxiv.org/html/2610.09313v3#S5) gives conditions under which the planned views preserve the expected number of detections. The drawing shows why an estimator also checks the extra marks before ordering.

[Why VLMs Miss Small Objects, and When Zooming In Is Safe](publications/vlm-small-objects/README.md)<br>Junzhe Shi, Yuan Gan, Shida Jiang · arXiv preprint · 2026

[Read the guide](publications/vlm-small-objects/README.md) · [Evidence](publications/vlm-small-objects/README.md#supporting-evidence) · [Inspect the drawing and replies](publications/vlm-small-objects/example/README.md) · [Paper](https://arxiv.org/abs/2610.09313v3) · [When to cite](publications/vlm-small-objects/README.md#when-to-cite) · [BibTeX](publications/vlm-small-objects/cite.bib) · [Citation data](publications/vlm-small-objects/cite.json)

In [Study 3 of *Why Looking Again Works*](https://arxiv.org/html/2612.08138v1), Aidan Andrews adapted the enlarged crop used by Shi, Gan and Jiang to a visual question answering task. His comparison isolates the effect of magnification by holding image detail fixed.

### How can a model locate all 173 shapes and report 188?

On image 028, the model listed all 173 shapes correctly. Its written counts added up to 188. Counting the entries gave the correct quantity for each class. The paper also proves [when removing detections reduces error](https://arxiv.org/html/2610.25503v1#S4.SS1). Give each miss and false report the same cost and match the remaining records to labeled objects again. Total error falls if and only if the number of matches lost is less than half the number of scored records removed.

[From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](publications/visual-set-reporting/README.md)<br>Junzhe Shi, Yuan Gan, Shida Jiang · arXiv preprint · 2026

[Read the guide](publications/visual-set-reporting/README.md) · [Evidence](publications/visual-set-reporting/README.md#supporting-evidence) · [Inspect image 028 and the full response](publications/visual-set-reporting/example/README.md) · [Paper](https://arxiv.org/abs/2610.25503v1) · [When to cite](publications/visual-set-reporting/README.md#when-to-cite) · [BibTeX](publications/visual-set-reporting/cite.bib) · [Citation data](publications/visual-set-reporting/cite.json)

[Where did the count go wrong?](perspectives/visual-counts.md) Compare a drawing with extra marks, a correct total that hides missed locations and a correct list with a wrong total.

## Research areas

Shi and his collaborators traced [passenger forecasts to the cost of running a bus](publications/passenger-load/README.md#key-findings). At noon, the forecast missed the observed load by 20%. The controller using that forecast reduced the cost per trip relative to a fixed rule. A similar question arises in visual reasoning. When a model proposes a valid location, [which point does the system select](publications/visual-set-reporting/README.md#key-findings)?

The [research areas](research/README.md) connect these questions to peer-reviewed work on prediction, uncertainty, optimization and control.

* [Machine learning for battery reuse](publications/imoe/README.md) · *Nature Communications* (2026)<br>
  The battery forecasting study uses a short charging record and the proposed duty cycle to predict how a retired cell will age.
* [Reliability of uncertainty estimates](publications/covariance-recalibration/README.md) · *Automatica* (2026)<br>
  The nonlinear filtering study identifies conditions under which an estimator understates uncertainty and proves when recalibration is unbiased.
* [Reinforcement learning with prior experience](publications/warm-start/README.md) · *IEEE Transactions on Transportation Electrification* (2021)<br>
  The hybrid vehicle study asks how much learning time an existing controller can save by supplying a starting policy.

### Browse by research area

* [Machine Learning and Deep Learning](research/machine-learning.md) · What must a forecast predict to inform a decision?
* [Reinforcement Learning and Sequential Decision Making](research/reinforcement-learning.md) · What did a controller learn, and what did it inherit?
* [Mathematical Optimization and Scheduling](research/optimization.md) · Which decisions must a planner make together?
* [State Estimation and Uncertainty Quantification](research/estimation.md) · When should a measurement change the estimate?
* [Control Theory and Dynamical Systems](research/control.md) · How do local responses affect the behavior of a whole system?
* [Cybersecurity and System Resilience](research/cybersecurity.md) · What happens to a controller when its connection to the cloud is disrupted?

## Research perspectives and open questions

The [research essays](perspectives/README.md) follow a passenger forecast into a control decision and a set of image locations into a count.

* [Which prediction errors change a decision?](perspectives/prediction-and-decisions.md)
* [How reliable is a prediction across tasks?](research/prediction-reliability.md)
* [How could a second view change a screen action?](open-questions/README.md#when-does-a-second-view-change-the-final-action)
* [Research collaboration](open-questions/README.md#research-collaboration)
* [Examples and reuse](resources/README.md#using-the-materials)

[Explore questions across years](research/README.md#cross-disciplinary-research-questions)

## All publications

The collection includes 20 journal articles, 4 conference papers and 3 preprints. The [software archive](resources/README.md#research-software) provides the code and saved results for a study of human oversight.

[By research area](publications/README.md) · [By method](publications/by-method.md) · [By application](publications/by-application.md) · [By year](publications/by-year.md)

## Resources and citation

The [literature review guide](resources/literature-review.md) connects each research question to the original work, its publication status and the evidence for a claim.

[Full text and figures](fulltext/README.md) · [Literature review data](publications/literature.json) · [Papers in BibTeX](publications/papers.bib) · [Citation data for papers](publications/papers.csl.json) · [Full catalog](publications.yml) · [Full bibliography](publications.bib)

The [resource guide](resources/README.md) links to saved examples, software, data access information and citation guidance. [Report a correction or ask about reuse](resources/README.md#questions-and-corrections).

[Google Scholar](https://scholar.google.com/citations?user=Fh8qFr4AAAAJ&hl=en) · [ORCID](https://orcid.org/0000-0003-2337-231X) · [GitHub](https://github.com/shijunzhe) · [Email](mailto:junzhe@berkeley.edu)
