# Revisiting Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.automatica.2026.113295) · [Source, page 12](https://arxiv.org/pdf/2407.05717v13#page=12) · [Evidence and scope](evidence.yml)

### Original Motivation

A filter uses the uncertainty left after one correction to decide how much to trust the next reading. In a nonlinear system, the measurement can move the estimate to a part of the curve where the uncertainty calculation should change. The paper asks when reusing the earlier calculation makes the filter overconfident.

### Lessons Learned

An estimate can move closer to the true value while the filter understates the error that remains. The next sensor reading can then receive too little weight. I judge a correction by both the error it leaves and how accurately the filter describes that error.

[Theorem 2](https://arxiv.org/html/2407.05717v13#Thmthm2) gives the conditions for an unbiased estimate of the remaining uncertainty. Covariance describes the size of the estimation errors and how they vary together. The covariance estimate entering the correction must be unbiased. The pair of approximations made before the correction must be independent of the pair made after it. The measurement statistics must satisfy [equation (15)](https://arxiv.org/pdf/2407.05717v13#page=5) and [equation (24)](https://arxiv.org/pdf/2407.05717v13#page=6).

### What I Would Do Differently Today

For a system that must respond before the next sensor reading, I would compare filters under the same noise conditions. Recording the time of each update alongside the actual errors and the uncertainty estimates would show which filters meet the deadline and how much confidence to place in each correction.

[Return to the guide](README.md#authors-retrospective)
