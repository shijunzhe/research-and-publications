# Disintegration of Meatball Electrodes for LiNi x Mn y Co z O2 Cathode Materials

## Overview

**What breaks inside a cathode particle as a battery cycles?**

R. Xu, L. S. de Vasconcelos, J. Shi, J. Li, K. Zhao

Journal article · Experimental Mechanics · 2018

[Publication record](https://doi.org/10.1007/s11340-017-0292-0) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:u5HHmVD_uO8C)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [original abstract](https://doi.org/10.1007/s11340-017-0292-0) appears in *Experimental Mechanics*. The linked abstract is the source for the reported comparison.

### Author Summary

A particle in a battery’s positive electrode can lose electrical contact within its own structure. By following the same regions under a microscope during repeated charging and discharging, the study identified gaps opening between the smaller grains that make up the particle. Losing those contacts can interrupt the paths that carry current and raise the cell’s impedance, a measure of how much it opposes a varying current.

### Research Questions

Where do contacts separate during cycling? How do charging rate and the voltage window affect that damage?

### Keywords

Search terms include cathode mechanics, particle fracture, lithium-ion batteries and electrode connectivity.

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

![Marked cathode regions. Follow contacts during cycling. Identify separation between grains.](figures/decision.svg)

*Following the same cathode regions through repeated charging and discharging reveals where neighboring grains lose contact.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Return to marked regions of the nickel, manganese and cobalt oxide cathode and track the contacts between primary particles through cycling.

### Methodology

The microscopy follows regions over time. A finite element model divides a larger particle into small regions to estimate lithium concentration and stress. A fracture model lets interfaces progressively lose their ability to carry load.

### Key Findings

The authors identify separation of primary particles as a major source of damage and connect lost conducting paths to increased impedance, the opposition to varying current. Under the tested conditions, slower charging produced more structural damage, with comparatively weak sensitivity to the cycling voltage window.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1007/s11340-017-0292-0) · Abstract, marked regions and particle modeling
- [E2](https://doi.org/10.1007/s11340-017-0292-0) · Abstract, interface separation, charging rate and voltage window

## Understanding the Results

### Intuitive Explanation

A cluster of grains can retain its outer shape while the contacts inside it gradually disconnect.

### Examples and Counterexamples

As a schematic example, a marked region imaged before cycling and again afterward reveals which contacts have opened. Images of two unrelated particles could show different crack densities even before cycling begins. The [publisher’s article](https://doi.org/10.1007/s11340-017-0292-0) is the source for the microscopy. The diagram here explains the sequence of observations.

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

The original images follow particle contacts during cycling. To compare that sequence with images from another electrode, match the chemistry and cycling window and follow the same region of each sample over time.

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

[Reading notes, 14 December 2026](retrospective.md) · [Journal abstract, changes in particle contact](https://doi.org/10.1007/s11340-017-0292-0)

### Original Motivation

Neighboring grains change size as lithium moves through the electrode. The study asks how the stress between them can separate surfaces that previously carried current and how that damage affects the electrical behavior of the cell.

### Lessons Learned

Following the same contact over time makes a newly opened gap distinguishable from one that was already there. The images establish where the grains separated. The model of stress inside the particle helps explain why that contact was vulnerable.

### What I Would Do Differently Today

Pairing images of the same region with electrical measurements at the same stages of cycling would connect the visible gaps to the cell’s behavior. The timing would show whether a change in the cell’s response coincides with the first visible separation or with more extensive loss of contact.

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

Use the marked regions to distinguish direct observations from computed stress fields. Compare charging rates within the same material and keep the voltage-window comparison separate.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1007/s11340-017-0292-0) for observed separation of primary cathode particles under cycling. The abstract describes separation between primary particles under the tested charging conditions. Cite the observations for the damage pattern and the model for its mechanical interpretation.

For microscopy evidence, identify the marked region and the charging conditions in the [journal paper](https://doi.org/10.1007/s11340-017-0292-0). For an interpretation of stress, use the accompanying mechanical analysis.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `xu2018electrodedisintegration`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [The mechanics of large-volume-change transformations in high-capacity battery materials](https://doi.org/10.1016/j.eml.2016.03.004) (2016).
- [Visualization and Quantification of Electrochemical and Mechanical Degradation in Li Ion Batteries](https://doi.org/10.1126/science.1241882) (2013).
- [Lithium-ion battery fast charging: A review](https://doi.org/10.1016/j.etran.2019.100011) (2019).
- [iMOE: prediction of second-life battery degradation trajectory using interpretable mixture of experts](https://doi.org/10.1038/s41467-026-69369-1) (2026).

## Revision History

This guide was revised on December 14, 2026, using [Experimental Mechanics, 2018](https://doi.org/10.1007/s11340-017-0292-0). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
