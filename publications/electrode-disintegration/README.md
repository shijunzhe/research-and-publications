# Disintegration of Meatball Electrodes for LiNi x Mn y Co z O2 Cathode Materials

## Overview

**What breaks inside a cathode particle as a battery cycles?**

R. Xu, L. S. de Vasconcelos, J. Shi, J. Li, K. Zhao

Journal article · Experimental Mechanics · 2018

[Publication record](https://doi.org/10.1007/s11340-017-0292-0) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:u5HHmVD_uO8C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Source PDF](https://www.osti.gov/servlets/purl/1424455)

### Original Abstract

The [original abstract](https://doi.org/10.1007/s11340-017-0292-0) appears in *Experimental Mechanics*.

### Author Summary

An electrode particle can lose contact between its grains as a battery charges and discharges. The researchers returned to marked regions under a microscope and compared the images with the cells’ electrical response. Over 100 cycles in the same voltage window, the slower of the tested rates produced more grain separation and higher resistance. The result connects a visible change inside a particle to a change measurable at the cell terminals.

### Research Questions

Where do contacts separate during cycling? How do charging rate and the voltage window affect that damage?

### Keywords

The study relates grain separation in microscope images to measured impedance and modeled stress in a battery electrode.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Materials and Computational Mechanics](../../research/mechanics.md) |
| Methods | [Microscopy](../by-method.md#microscopy) · [Finite element modeling](../by-method.md#finite-element-modeling) · [Fracture modeling](../by-method.md#fracture-modeling) |
| Research problems | Particle fracture · Loss of electrical contact |
| Applications | [Materials science](../by-application.md#materials-science) · [Battery systems](../by-application.md#battery-systems) |
| Related terms | cathode mechanics · lithium-ion batteries · electrode connectivity |

## Historical Context

### State of the Field

Battery researchers already recognized that repeated swelling and contraction could damage electrodes. An aggregate of many primary particles also contains interfaces that can separate.

### Prior Work

[Ebner and colleagues (2013)](https://doi.org/10.1126/science.1241882) used imaging to follow mechanical and electrochemical changes in an electrode. [McDowell and colleagues (2016)](https://doi.org/10.1016/j.eml.2016.03.004) studied the mechanics of large changes in material volume. Following the same marked regions through cycling makes it possible to identify where contact between neighboring particles is lost.

### Research Gap

Looking at different regions before and after cycling makes it hard to distinguish accumulated damage from variation already present in the sample.

### What Was New at the Time

Tracking marked regions ties an evolving crack pattern to the particle interfaces where damage accumulates.

## Scientific Contributions

![The investigators return to a marked part of the electrode during cycling and inspect whether the same grains still touch.](figures/decision.svg)

*Following the same cathode regions through repeated charging and discharging reveals where neighboring grains lose contact.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Return to marked regions of the nickel, manganese and cobalt oxide cathode and track the contacts between primary particles through cycling.

### Methodology

The researchers made a small crack as a landmark and used a scanning electron microscope to return to the same clusters of grains after cycling. Matching locations makes a gap that opened during cycling easier to distinguish from a gap already present when the electrode was made.

### Key Findings

After 100 cycles between 3 and 4.3 volts, the marked regions showed more separation between grains at 0.5C than at 2C. These rates correspond to currents that would transfer the nominal capacity in two hours and half an hour, respectively. The half cells cycled at 0.5C also had higher fitted resistance to transport through the surface layer and to charge transfer at the interface.

The paper offers a mechanical explanation for the rate comparison. At the slower rate, more lithium can move through the particle during the available voltage window. Grains expand by different amounts as lithium moves through them. The resulting stress can pull their contacts apart. The stress analysis on pages 14 and 15 predicts a peak at an intermediate rate as the amount of lithium and its distribution change together.

### Supporting Evidence

The [evidence record](evidence.yml) identifies the comparison and its conditions. The [archived manuscript](https://www.osti.gov/servlets/purl/1424455) describes the marked regions on page 10 and interprets the resistance measurements on page 13.

- [E1](https://www.osti.gov/servlets/purl/1424455#page=9) · File pages 9 to 10, Description of Figures 3 to 5
- [E2](https://www.osti.gov/servlets/purl/1424455#page=13) · File page 13, Table 3 discussion and interpretation of the microscopy

## Understanding the Results

### Intuitive Explanation

A cluster of grains can retain its outer shape while the contacts inside it gradually disconnect.

### Examples and Counterexamples

The description of Figure 4 on page 10 explains how the researchers matched locations. A blue circle marks a group of grains before cycling. Its red counterpart marks the same location after cycling. The comparison follows the boundaries between those grains. Figure 5 describes the corresponding observation at the faster rate.

### Assumptions

The comparison depends on the material, particle structure and cycling protocol. The fracture analysis depends on the assumed mechanical properties of the interfaces.

### Limitations

Damage can vary across the electrode. The contacts that open in the region under the microscope may be more or less common elsewhere in the cell.

### Common Misinterpretations

The charging-rate comparison tracks structural damage in the tested cathodes. To connect that damage to driving range, measure how much usable energy the cell delivers after cycling.

## Research Evolution

### Publication Timeline

The online article appeared in 2017. The journal issue is dated April 2018.

- [2017-05-12](https://doi.org/10.1007/s11340-017-0292-0) · The publisher released the article online.
- [2018-04](https://doi.org/10.1007/s11340-017-0292-0) · The paper appears in Experimental Mechanics.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Tomaszewska and colleagues (2019)](https://doi.org/10.1016/j.etran.2019.100011) reviewed the effects of fast charging on lithium-ion batteries. Their discussion gives readers a wider context for the mechanical observations made at the particle scale.

### Independent Validation

The authors followed contacts between grains in the same regions of the electrode as the battery cycled. A second microscopy study could mark regions on another electrode with the same chemistry and repeat the observations over the same voltage window. Comparing contact loss with the change in electrical resistance would connect the images to a measurement at the cell terminals.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W2612289457)

## Relevance Today

### Enduring Contributions

The local path of damage is easier to interpret when the observed region retains its identity.

### What Has Changed

The [review of fast charging](https://doi.org/10.1016/j.etran.2019.100011) places mechanical damage alongside other effects of the charging rate. A designer comparing charging schedules needs to pair the electrical response with evidence about which particle contacts remain intact.

### Practical Applications

A materials researcher can use paired images of the same region to investigate whether a change in electrical behavior accompanies loss of contact.

### When to Use This Method

Use repeated microscopy when the research question concerns the formation and growth of individual separations.

### When Not to Use This Method

For a decision about remaining driving range, begin with a cell or pack measurement that directly addresses usable energy.

## Broader Connections

### Connections to Other Fields

Composite materials also depend on whether interfaces continue to transmit load after repeated expansion and contraction.

### Connections to My Other Research

The second-life forecasting study uses electrical signals to predict capacity. Microscopy provides a separate kind of evidence for asking what physical change might underlie a signal. Read the companion guide to [iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](../imoe/README.md).

### Modern Interpretations

A bulk electrical measurement and an image of a crack answer different parts of a failure investigation. Matching them in time helps connect structure with function.

## Author's Retrospective

[Reading notes, 15 December 2026](retrospective.md) · [Manuscript at OSTI](https://www.osti.gov/servlets/purl/1424455)

### Original Motivation

Neighboring grains change size as lithium moves through the electrode. The study asks how the stress between them can separate surfaces that previously carried current and how that damage affects the electrical behavior of the cell.

### Lessons Learned

I would use the mark on the electrode to find the same pair of grains before and after cycling. The [images in Figures 3 to 5](https://www.osti.gov/servlets/purl/1424455#page=9) show whether those grains still touch. A [resistance measurement](https://www.osti.gov/servlets/purl/1424455#page=13) tells me how the electrical response of the whole cell changed over the same period.

### What I Would Do Differently Today

I would photograph each marked region at intermediate cycle counts and measure impedance at those same checkpoints. The timing could tell us whether the earliest visible separations precede a rise in resistance.

## Future Directions

### Unresolved Questions

Which changes in particle contact best anticipate a rise in impedance?

### Testable Hypotheses

Compare repeated observations of regions with different degrees of contact loss under the same protocol. A larger impedance increase with more separation supports the proposed link. No consistent association would challenge it.

### Potential Research Opportunities

Joint imaging and electrical measurements could identify features worth carrying into a cell-level diagnostic.

## Resources

### Code

The [article](https://doi.org/10.1007/s11340-017-0292-0) describes the mechanical calculations that accompany the electrode images. Interpret the modeled stresses alongside the locations traced in the microscopy record.

### Data

The primary evidence consists of repeated observations of marked electrode regions. The paper also reports stress and fracture calculations.

### Reproduction Instructions

Start with the account of the marked regions on page 10. Hold the voltage window and cycle count fixed for the rate comparison. Follow the discussion of Table 3 on page 13 for the electrical measurements. The separate voltage comparison on pages 9 and 12 holds the rate at 0.5C and changes the upper voltage limit.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1007/s11340-017-0292-0) for the repeated observations of grain separation and the [discussion of Table 3](https://www.osti.gov/servlets/purl/1424455#page=13) for the fitted resistances. Specify both charging rates and the voltage window when citing the direction of the effect.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2018electrodedisintegration`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [The mechanics of large-volume-change transformations in high-capacity battery materials](https://doi.org/10.1016/j.eml.2016.03.004) (2016).
- [Visualization and Quantification of Electrochemical and Mechanical Degradation in Li Ion Batteries](https://doi.org/10.1126/science.1241882) (2013).
- [Lithium-ion battery fast charging: A review](https://doi.org/10.1016/j.etran.2019.100011) (2019).
- [iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](https://doi.org/10.1038/s41467-026-69369-1) (2026).

## Revision History

On December 15, 2026, the guide added the paired microscopy observations, the rate comparison and the physical explanation for the measured resistance. It also explains how to match observations across electrode samples.

This guide was revised on December 14, 2026, using [Experimental Mechanics, 2018](https://doi.org/10.1007/s11340-017-0292-0). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
