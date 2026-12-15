# AI Reliability and Model Evaluation

## Which errors survive when the final answer looks correct?

Vision-language models (VLMs) can return the right total while marking the wrong locations. This distinction matters for evaluating artificial intelligence (AI) systems. The studies below separate the quality of an intermediate answer from the quality of the decision it supports.

### When does zooming in recover more symbols but give a worse count?

Compare the locations for drawing d020 with its total. A missed symbol and a false report can cancel in the count.

arXiv preprint · 2026

[Why VLMs Miss Small Objects, and When Zooming In Is Safe](../publications/vlm-small-objects/README.md) · [Results](../publications/vlm-small-objects/README.md#key-findings) · [Evidence](../publications/vlm-small-objects/evidence.yml) · [When to cite](../publications/vlm-small-objects/README.md#when-to-cite) · [BibTeX](../publications/vlm-small-objects/cite.bib)

### How can a model list every shape correctly and still give the wrong count?

Hold the reply fixed to isolate the reporting rule. Then compare complete protocols to measure what a user receives.

arXiv preprint · 2026

[From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](../publications/visual-set-reporting/README.md) · [Results](../publications/visual-set-reporting/README.md#key-findings) · [Evidence](../publications/visual-set-reporting/evidence.yml) · [When to cite](../publications/visual-set-reporting/README.md#when-to-cite) · [BibTeX](../publications/visual-set-reporting/cite.bib)

### What can a bus do differently if it knows how many passengers will board?

Compare the passenger forecast errors in Table 6 with the operating costs in Table 7. How does the decision change when the forecast changes?

Journal article · Journal of Energy Storage · 2022

[A cloud-based energy management strategy for hybrid electric city bus considering real-time passenger load prediction](../publications/passenger-load/README.md) · [Results](../publications/passenger-load/README.md#key-findings) · [Evidence](../publications/passenger-load/evidence.yml) · [When to cite](../publications/passenger-load/README.md#when-to-cite) · [BibTeX](../publications/passenger-load/cite.bib)

### Which mistakes in recognizing driving conditions actually cost fuel?

An earlier classification study offers a related distinction. Recognizing driving conditions and improving fuel economy require separate measurements.

Journal article · IEEE Transactions on Transportation Electrification · 2022

[A Study of Vehicle Driving Condition Recognition Using Supervised Learning Methods](../publications/driving-conditions/README.md) · [Results](../publications/driving-conditions/README.md#key-findings) · [Evidence](../publications/driving-conditions/evidence.yml) · [When to cite](../publications/driving-conditions/README.md#when-to-cite) · [BibTeX](../publications/driving-conditions/cite.bib)

### Can a short test predict how a retired battery will age in its next job?

Follow the same battery forecast across different horizons. The choice of horizon changes which error matters to a buyer.

Journal article · Nature Communications · 2026

[iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](../publications/imoe/README.md) · [Results](../publications/imoe/README.md#key-findings) · [Evidence](../publications/imoe/evidence.yml) · [When to cite](../publications/imoe/README.md#when-to-cite) · [BibTeX](../publications/imoe/cite.bib)

### Why can a filter get closer to the right answer yet become too confident?

A state estimate comes with a measure of its uncertainty. Read the conditions under which a filter can understate that uncertainty even when its point estimate looks plausible.

Journal article · Automatica · 2026

[Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](../publications/covariance-recalibration/README.md) · [Results](../publications/covariance-recalibration/README.md#key-findings) · [Evidence](../publications/covariance-recalibration/evidence.yml) · [When to cite](../publications/covariance-recalibration/README.md#when-to-cite) · [BibTeX](../publications/covariance-recalibration/cite.bib)

[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)
