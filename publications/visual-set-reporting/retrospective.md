# Revisiting From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models

## 2026-12-15

[Publication record](https://arxiv.org/abs/2610.25503) · [Source, page 26](https://arxiv.org/pdf/2610.25503v1#page=26) · [Evidence and scope](evidence.yml)

### Original Motivation

The study asks when a program can recover the right count from a reply the model has already produced. A model may omit a shape, a program may discard a valid entry, or the written totals may disagree with the list. Each case calls for a different check.

### Lessons Learned

When a model gives the wrong answer, I look for the last step at which the correct answer was still available. In the [reply for image 028](example/README.md), every entry matched a different labeled shape of the right class. The model listed 173 shapes and wrote counts that added up to 188. [Figure 3](https://arxiv.org/html/2610.25503v1#S7.F3) shows how counting the entries recovered the right quantity in every class.

For a reader extracting tables from a document, the important count is the number of tables the model found. An extra paragraph can make the total look right while a table is missing. For that task, I use the [comparison by element type in Table 9](https://arxiv.org/html/2610.25503v1#S7.T9) to judge the counting rule.

### What I Would Do Differently Today

For the [screen task](https://arxiv.org/html/2610.25503v1#S7.SS7), I would keep every proposed point and the final click. If the list includes a point inside the button and the system clicks outside it, I would check the selection rule first. If all points miss, I would examine the view of the screen that the model received.

[Return to the guide](README.md#authors-retrospective)
