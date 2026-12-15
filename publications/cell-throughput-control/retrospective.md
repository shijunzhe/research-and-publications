# Revisiting Degradation-Model-Agnostic Energy Throughput Control for EV Range Preservation and Battery Lifetime Extension via Cell-Level Inverters

## 2026-12-14

[Journal abstract, reference simulations](https://doi.org/10.1109/tte.2026.3725087) · [Evidence and scope](evidence.yml)

### Original Motivation

Cells in the same battery pack age at different rates. The study asks how much energy each cell should supply when the vehicle can control the cells individually and the driver still needs the available range.

### Lessons Learned

The cell that limits today’s trip may differ from the cell that will wear out first. Remaining charge determines how much a cell can supply now. Its health helps determine how much of the repeated work it should carry. A controller can use both estimates to distribute the load across the pack.

### What I Would Do Differently Today

When the health estimates are uncertain, the most consequential error may be a reversal in which cell appears healthier. Comparing the load assigned before and after such a reversal would show when better estimates would actually change how the pack is used.

[Return to the guide](README.md#authors-retrospective)
