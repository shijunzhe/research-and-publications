# Revisiting iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts

## 2026-12-15

[Publication record](https://doi.org/10.1038/s41467-026-69369-1) · [Source, page 47](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-026-69369-1/MediaObjects/41467_2026_69369_MOESM1_ESM.pdf#page=47) · [Evidence and scope](evidence.yml)

### Original Motivation

Two cells with similar capacity at retirement can face very different demands in their next use. The study asks how much a short intake test can reveal about future capacity once the intended use is known. This gives a buyer a way to compare assignments before committing a cell to a particular job.

### Lessons Learned

I would choose the forecast horizon by asking how long the cell must supply the required capacity. In the [150-cycle comparison](https://www.nature.com/articles/s41467-026-69369-1#Fig5) with the starting charge region selected at random, the mean absolute percentage error was 1.50% and the maximum reached 6.26%. For a job with little spare capacity, the larger errors can change whether a cell appears suitable.

### What I Would Do Differently Today

For a buyer choosing between jobs for a retired cell, I would plot the capacity forecast for that cell under each proposed schedule. On each curve, I would mark the first cycle below the capacity the job requires. If the cell stays above that threshold throughout the forecast, the buyer can see how long the forecast supports that assignment.

[Return to the guide](README.md#authors-retrospective)
