# Revisiting Relax, Estimate, and Track: a Simple Battery State-of-charge and State-of-health Estimation Method

## 2026-12-14

[Original record](https://arxiv.org/abs/2408.01127v3) · [Section 5, measured battery errors](https://arxiv.org/html/2408.01127v3#S5) · [Evidence and scope](evidence.yml)

### Original Motivation

Tracking current over time requires a starting estimate of charge. A charger that can interrupt the current for a few minutes has another source of information. The study asks whether the voltage during that pause can supply a starting estimate that also accounts for the cell’s health.

### Lessons Learned

The value of a charging pause depends on what happens after current resumes. The pause supplies a new estimate, and the subsequent current measurements determine how the system carries it forward. A charger designer needs to know how long the estimate remains useful to decide when another pause is worthwhile.

### What I Would Do Differently Today

For a charger with a fixed allowance for interruptions, a comparison could divide the same total rest time across different schedules. Recording the charge error just after each pause and just before the next would show the trade between obtaining a precise starting value and refreshing it more often.

[Return to the guide](README.md#authors-retrospective)
