# Revisiting Why VLMs Miss Small Objects, and When Zooming In Is Safe

## 2026-12-14

[Original record](https://arxiv.org/abs/2610.09313v3) · [Figure 1b, fixed target size](https://arxiv.org/html/2610.09313v3#S4) · [Evidence and scope](evidence.yml)

### Original Motivation

A person sending a large drawing to a model has to choose the views before knowing where the symbols are. Cropping can both enlarge the symbol and reduce the area the model must search. Separating those effects makes it possible to choose how much of the drawing to send in each request.

### Lessons Learned

Keeping symbol size fixed revealed the cost of asking the model to search more of a drawing at once. On 14 drawing sheets, recall for GPT-5.6 fell from 0.77 with separate requests to 0.47 when eight views were packed into each request. A caller can reduce the area searched per request while keeping the symbols at the same size.

### What I Would Do Differently Today

For a quantity estimate, a review screen could highlight the locations gained or lost when the view changed. On [drawing d029](example/README.md), both recovered symbols were beside a curved counter, while all nine extra marks came from another part of the drawing. On [drawing d020](example/legendspot.csv), three misses and three extra locations canceled in the total of 29. Highlighting the changed locations would give an estimator a reason to inspect a region even when the total looks right.

[Return to the guide](README.md#authors-retrospective)
