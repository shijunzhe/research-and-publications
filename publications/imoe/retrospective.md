# Revisiting iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts

## 2026-12-14

[Original record](https://doi.org/10.1038/s41467-026-69369-1) · [Figure 5, forecast horizon](https://www.nature.com/articles/s41467-026-69369-1#Fig5) · [Evidence and scope](evidence.yml)

### Original Motivation

Two cells with similar capacity at retirement can face very different demands in their next use. The study asks how much a short intake test can reveal about future capacity once the intended use is known. This gives a buyer a way to compare assignments before committing a cell to a particular job.

### Lessons Learned

The error that matters to a buyer depends on how long the cell must stay in service. In the [150-cycle comparison](https://www.nature.com/articles/s41467-026-69369-1#Fig5) with the starting charge region selected at random, the mean absolute percentage error was 1.50% and the maximum reached 6.26%. For a job with little spare capacity, the larger errors can change whether a cell appears suitable.

### What I Would Do Differently Today

For a buyer choosing between jobs, it would help to compare forecasts for the same cell under each proposed schedule. Each curve could show the first cycle at which capacity falls below the job’s minimum, or show that the cell stays above it throughout the forecast. This would let the buyer judge how much service each assignment could provide.

[Return to the guide](README.md#authors-retrospective)
