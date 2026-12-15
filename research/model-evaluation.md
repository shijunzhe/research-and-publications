# AI Reliability and Model Evaluation

## Which errors survive when the final answer looks correct?

An artificial intelligence (AI) system can return the right total while marking the wrong locations. The studies below separate the quality of an intermediate answer from the quality of the decision it supports.

### When does zooming in recover more symbols but give a worse count?

Compare the locations for drawing d020 with its total. A missed symbol and a false report can cancel in the count.

[Why VLMs Miss Small Objects, and When Zooming In Is Safe](../publications/vlm-small-objects/README.md) · [Results](../publications/vlm-small-objects/README.md#key-findings) · [Evidence](../publications/vlm-small-objects/evidence.yml) · [When to cite](../publications/vlm-small-objects/README.md#when-to-cite)

### How can a model list every shape correctly and still give the wrong count?

Hold the reply fixed to isolate the reporting rule. Then compare complete protocols to measure what a user receives.

[From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](../publications/visual-set-reporting/README.md) · [Results](../publications/visual-set-reporting/README.md#key-findings) · [Evidence](../publications/visual-set-reporting/evidence.yml) · [When to cite](../publications/visual-set-reporting/README.md#when-to-cite)

### Which mistakes in recognizing driving conditions actually cost fuel?

An earlier classification study offers a related distinction. Recognizing driving conditions and improving fuel economy require separate measurements.

[A Study of Vehicle Driving Condition Recognition Using Supervised Learning Methods](../publications/driving-conditions/README.md) · [Results](../publications/driving-conditions/README.md#key-findings) · [Evidence](../publications/driving-conditions/evidence.yml) · [When to cite](../publications/driving-conditions/README.md#when-to-cite)

### Can a short test at retirement tell us how a battery will age in its next job?

Follow the same battery forecast across different horizons. The choice of horizon changes which error matters to a buyer.

[iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](../publications/imoe/README.md) · [Results](../publications/imoe/README.md#key-findings) · [Evidence](../publications/imoe/evidence.yml) · [When to cite](../publications/imoe/README.md#when-to-cite)

### Why can a filter get closer to the right answer yet become too confident?

A state estimate comes with a measure of its uncertainty. Read the conditions under which a filter can understate that uncertainty even when its point estimate looks plausible.

[Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](../publications/covariance-recalibration/README.md) · [Results](../publications/covariance-recalibration/README.md#key-findings) · [Evidence](../publications/covariance-recalibration/evidence.yml) · [When to cite](../publications/covariance-recalibration/README.md#when-to-cite)

[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)
