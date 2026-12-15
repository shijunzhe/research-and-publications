# Revisiting Relax, Estimate, and Track: a Simple Battery State-of-charge and State-of-health Estimation Method

## 2026-12-15

[Publication record](https://arxiv.org/abs/2408.01127) · [Source, page 27](https://arxiv.org/pdf/2408.01127v3#page=27) · [Evidence and scope](evidence.yml)

### Original Motivation

Tracking current over time requires a starting estimate of charge. A charger that can interrupt the current for a few minutes has another source of information. The study asks whether the voltage during that pause can supply a starting estimate that also accounts for the cell’s health.

### Lessons Learned

The value of a charging pause depends on what happens after current resumes. The [voltage measured during a pause](https://arxiv.org/html/2408.01127v3) supplies a new estimate. Subsequent current measurements let the charger track how much charge the cell has gained since that estimate. I would use the time it takes the tracking error to reach a chosen tolerance to decide when another pause is worth the interruption.

### What I Would Do Differently Today

For a charger with a fixed allowance for interruptions, I would compare schedules that divide the same total rest time into pauses of different lengths. Measuring charge error just after each pause and just before the next would show how the benefit of a more precise starting value compares with the benefit of refreshing it more often.

[Return to the guide](README.md#authors-retrospective)
