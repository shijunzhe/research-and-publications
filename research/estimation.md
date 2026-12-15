# Estimation and Uncertainty

## When should a measurement change the estimate?

Voltage may tell us little about a battery’s charge, and a filter may also underestimate its uncertainty. These effects call for different checks.

### When a battery voltage barely changes, how much should it influence the charge estimate?

Locate intervals where voltage barely changes as charge changes. The slope determines how informative a reading can be.

[An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](../publications/fisher-information-lfp/README.md) · [Results](../publications/fisher-information-lfp/README.md#key-findings) · [Evidence](../publications/fisher-information-lfp/evidence.yml) · [When to cite](../publications/fisher-information-lfp/README.md#when-to-cite)

### When an older cell gives an unexpected voltage, should a filter revise charge or health?

Follow a voltage discrepancy into estimates of charge and health as the cell ages.

[Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](../publications/joint-battery-estimation/README.md) · [Results](../publications/joint-battery-estimation/README.md#key-findings) · [Evidence](../publications/joint-battery-estimation/evidence.yml) · [When to cite](../publications/joint-battery-estimation/README.md#when-to-cite)

### Why can a filter get closer to the right answer yet become too confident?

Inspect the theorem conditions before using an uncertainty estimate to decide the weight of the next observation.

[Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](../publications/covariance-recalibration/README.md) · [Results](../publications/covariance-recalibration/README.md#key-findings) · [Evidence](../publications/covariance-recalibration/evidence.yml) · [When to cite](../publications/covariance-recalibration/README.md#when-to-cite)

[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)
