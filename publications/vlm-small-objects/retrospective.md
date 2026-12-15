# Revisiting Why VLMs Miss Small Objects, and When Zooming In Is Safe

## 2026-12-15

[Publication record](https://arxiv.org/abs/2610.09313) · [Source, page 38](https://arxiv.org/pdf/2610.09313v3#page=38) · [Evidence and scope](evidence.yml)

### Original Motivation

A person sending a large drawing to a model has to choose the views before knowing where the symbols are. Cropping can both enlarge the symbol and reduce the area the model must search. Separating those effects makes it possible to choose how much of the drawing to send in each request.

### Lessons Learned

The cost of an error depends on how the estimator can find it. An extra mark gives the estimator a place to inspect. A missing symbol can send the estimator back through the entire drawing. I use [Table 11](https://arxiv.org/pdf/2610.09313v3#page=38) to compare how often each search strategy creates those two kinds of work.

The area searched in each request matters even when the symbols stay the same size. On [14 drawing sheets in Table 9](https://arxiv.org/pdf/2610.09313v3#page=34), GPT-5.6 found a smaller fraction of the targets when it received eight views in a single request. That fraction, called recall, fell from 0.77 with separate requests to 0.47 with the views combined.

### What I Would Do Differently Today

I would let an estimator switch between the full drawing and the overlapping views while keeping the reported locations marked on the original sheet. On [drawing d029](example/README.md), both recovered symbols were beside a curved counter, while all nine extra marks came from another part of the drawing. On [drawing d020](example/legendspot.csv), three misses and three extra locations canceled in the total of 29. Highlighting the changes on the drawing would show the estimator where to look even when the total is correct.

[Return to the guide](README.md#authors-retrospective)
