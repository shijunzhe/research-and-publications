# Revisiting Degradation-Model-Agnostic Energy Throughput Control for EV Range Preservation and Battery Lifetime Extension via Cell-Level Inverters

## 2026-12-15

[Publication record](https://doi.org/10.1109/tte.2026.3725087) · [Source, page 12](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=12) · [Evidence and scope](evidence.yml)

### Original Motivation

Cells in the same battery pack age at different rates. The study asks how much energy each cell should supply when the vehicle can control the cells individually and the driver still needs the available range.

### Lessons Learned

The benefit of moving work between cells depends on how quickly a worn cell ages near the end of its life. I use the comparison in [Table I](https://research.chalmers.se/publication/553736/file/553736_Fulltext.pdf#page=13) to see why. When the simulation omits the acceleration of aging late in life, balancing cell health adds less time to the life of the pack. Protecting a cell matters most when the next period of heavy use would move it into faster wear.

### What I Would Do Differently Today

I would measure how much usable energy remains in each cell at the end of a trip and follow the same cells into the period of faster aging. These records would connect a decision made during charging to both the next trip and the replacement date.

[Return to the guide](README.md#authors-retrospective)
