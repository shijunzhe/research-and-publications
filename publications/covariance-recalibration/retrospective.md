# Revisiting Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration

## 2026-12-14

[Original record](https://doi.org/10.1016/j.automatica.2026.113295) · [Theorems 1 and 2, uncertainty after correction](https://arxiv.org/html/2407.05717v13) · [Evidence and scope](evidence.yml)

### Original Motivation

A filter uses the uncertainty left after one correction to decide how much to trust the next reading. In a nonlinear system, the measurement can move the estimate to a part of the curve where the uncertainty calculation should change. The paper asks when reusing the earlier calculation makes the filter overconfident.

### Lessons Learned

The accuracy of a correction and the accuracy of the confidence attached to it are separate questions. An estimate can move closer to the true value while the filter understates the error that remains. The next reading may then receive too little weight. The recalculation gives an unbiased result when the prior uncertainty estimate is unbiased, the two pairs of approximations are independent and the measurement statistics satisfy equations (15) and (24).

### What I Would Do Differently Today

For a system that must respond before the next sensor reading, the choice of filter should account for the time available for each update. A comparison at the same noise level could show the error in the estimate, how closely the reported uncertainty tracks the observed errors and the time each correction takes. An engineer could then choose a method that meets the deadline and gives later measurements appropriate weight.

[Return to the guide](README.md#authors-retrospective)
