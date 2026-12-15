# Revisiting Health-aware energy management for multiple stack hydrogen fuel cell and battery hybrid systems

## 2026-12-15

[Publication record](https://doi.org/10.1016/j.apenergy.2025.126257) · [Source, page 12](https://arxiv.org/pdf/2310.13208v2#page=12) · [Evidence and scope](evidence.yml)

### Original Motivation

Meeting a power request can be cheap in hydrogen and expensive in equipment wear. The study asks how the freedom to operate each stack separately affects that trade when a battery can also supply or absorb power.

### Lessons Learned

At low power demand, the first decision is how many fuel cell stacks to run. Even an idling stack contributes to wear. [Figures 17 and 18](https://arxiv.org/pdf/2310.13208v2#page=11) show which stacks carried the load, and [Table 6](https://arxiv.org/pdf/2310.13208v2#page=12) shows that the largest cost reduction came from cutting idling. I would choose the active stacks before dividing the requested power among them.

### What I Would Do Differently Today

I would follow the same stacks over repeated duty cycles. Tracking cumulative operating hours and wear for each unit would show when rotating the active stacks justifies the extra switching cost.

[Return to the guide](README.md#authors-retrospective)
