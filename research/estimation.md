# State Estimation and Uncertainty Quantification

## When should a measurement change the estimate?

A voltage reading can reveal little about a battery’s charge. A filter can also underestimate its own uncertainty. These effects call for different checks.

### When a battery voltage barely changes, how much should it influence the charge estimate?

Locate intervals where voltage barely changes as charge changes. The slope determines how informative a reading can be.

Journal article · Energy and AI · 2026

[An adaptive estimation approach based on fisher information to overcome the flat voltage plateau challenges of SOC estimation in LFP batteries](../publications/fisher-information-lfp/README.md) · [Results](../publications/fisher-information-lfp/README.md#key-findings) · [Evidence](../publications/fisher-information-lfp/evidence.yml) · [When to cite](../publications/fisher-information-lfp/README.md#when-to-cite) · [BibTeX](../publications/fisher-information-lfp/cite.bib)

### When an older cell gives an unexpected voltage, should a filter revise charge or health?

Follow a voltage discrepancy into estimates of charge and health as the cell ages.

Conference paper · 2024 American Control Conference (ACC) · 2024

[Weaknesses and Improvements of the Extended Kalman Filter for Battery State-of-Charge and State-of-Health Estimation](../publications/joint-battery-estimation/README.md) · [Results](../publications/joint-battery-estimation/README.md#key-findings) · [Evidence](../publications/joint-battery-estimation/evidence.yml) · [When to cite](../publications/joint-battery-estimation/README.md#when-to-cite) · [BibTeX](../publications/joint-battery-estimation/cite.bib)

### Why can a filter get closer to the right answer yet become too confident?

Inspect the theorem conditions before using an uncertainty estimate to decide the weight of the next observation.

Journal article · Automatica · 2026

[Mitigating overconfidence in nonlinear Kalman filters via covariance recalibration](../publications/covariance-recalibration/README.md) · [Results](../publications/covariance-recalibration/README.md#key-findings) · [Evidence](../publications/covariance-recalibration/evidence.yml) · [When to cite](../publications/covariance-recalibration/README.md#when-to-cite) · [BibTeX](../publications/covariance-recalibration/cite.bib)

### How can a charge estimator cope with a current sensor that is consistently wrong?

Check how the estimator handles a persistent bias in measured current.

Conference paper · IFAC-PapersOnLine · 2023

[Robust Estimation of State of Charge in Lithium Iron Phosphate Cells Enabled by Online Parameter Estimation and Deep Neural Networks](../publications/online-lfp-estimation/README.md) · [Results](../publications/online-lfp-estimation/README.md#key-findings) · [Evidence](../publications/online-lfp-estimation/evidence.yml) · [When to cite](../publications/online-lfp-estimation/README.md#when-to-cite) · [BibTeX](../publications/online-lfp-estimation/cite.bib)

### What can a short pause during charging reveal about battery health?

Examine how a pause in charging gives a fresh estimate of charge and health.

arXiv preprint · 2024

[Relax, Estimate, and Track: a Simple Battery State-of-charge and State-of-health Estimation Method](../publications/relax-estimate-track/README.md) · [Results](../publications/relax-estimate-track/README.md#key-findings) · [Evidence](../publications/relax-estimate-track/evidence.yml) · [When to cite](../publications/relax-estimate-track/README.md#when-to-cite) · [BibTeX](../publications/relax-estimate-track/cite.bib)

### Why does the charging countdown become unreliable near the end of a session?

Compare the estimation methods used before and after the charger reaches its voltage limit.

Journal article · Journal of Energy Storage · 2022

[Electric vehicle battery remaining charging time estimation considering charging accuracy and charging profile prediction](../publications/charging-time/README.md) · [Results](../publications/charging-time/README.md#key-findings) · [Evidence](../publications/charging-time/evidence.yml) · [When to cite](../publications/charging-time/README.md#when-to-cite) · [BibTeX](../publications/charging-time/cite.bib)

## Related papers

* [Immediate remaining capacity estimation of heterogeneous second-life lithium-ion batteries via deep generative transfer learning](../publications/second-life-capacity/README.md) (2025)

[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)
