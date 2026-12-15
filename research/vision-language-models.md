# Vision-Language Models

## What should a model see before it searches a large image?

A vision-language model (VLM) can miss a symbol because the image contains too little detail or because the model has too much to search in one call. Start with the drawing, then inspect the list of locations.

### When does zooming in recover more symbols but give a worse count?

Separate the size of a symbol from the number of regions the model must search. Compare separate and packed views at the same symbol size.

arXiv preprint · 2026

[Why VLMs Miss Small Objects, and When Zooming In Is Safe](../publications/vlm-small-objects/README.md) · [Results](../publications/vlm-small-objects/README.md#key-findings) · [Evidence](../publications/vlm-small-objects/evidence.yml) · [When to cite](../publications/vlm-small-objects/README.md#when-to-cite) · [BibTeX](../publications/vlm-small-objects/cite.bib)

### How can a model list every shape correctly and still give the wrong count?

Trace the reported locations into the final list. Compare the number of entries with the count the model wrote.

arXiv preprint · 2026

[From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models](../publications/visual-set-reporting/README.md) · [Results](../publications/visual-set-reporting/README.md#key-findings) · [Evidence](../publications/visual-set-reporting/evidence.yml) · [When to cite](../publications/visual-set-reporting/README.md#when-to-cite) · [BibTeX](../publications/visual-set-reporting/cite.bib)

[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)
