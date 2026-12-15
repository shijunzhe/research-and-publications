# Revisiting From Seeing to Reporting: A Theory of Reliable Visual Set Generation in Vision-Language Models

## 2026-12-14

[Original record](https://arxiv.org/abs/2610.25503v1) · [Table 8, counts from the same reply](https://arxiv.org/html/2610.25503v1#S7.T8) · [Evidence and scope](evidence.yml)

### Original Motivation

A wrong count can arise at several stages. The model may miss a shape, the program may discard a valid entry, or the written totals may disagree with the list. The study asks which of these failures can be identified and corrected using the response already available to the user.

### Lessons Learned

A developer can check whether the list agrees with the written totals before inspecting the image. For [image 028](example/README.md), the model listed 173 shapes and reported class counts that added up to 188. Matching each entry to a labeled shape shows why counting the list gives the correct answer.

### What I Would Do Differently Today

A useful test for a screen task would trace each proposed click from the model’s reply to the final selection. If every candidate falls outside the target, the search needs attention. If a candidate lands inside the target and the program selects a point outside it, the selection rule is the place to look.

[Return to the guide](README.md#authors-retrospective)
