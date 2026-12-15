# Granular Framework for Construction Material Price Forecasting: Econometric and Machine-Learning Approaches

## Overview

**Which price should an estimator forecast when a bid specifies a particular construction material?**

Boge Lyu, Qianye Yin, Iris Denise Tommelein, Hanyang Liu, Karnamohit Ranka, Karthik Yeluripati, Junzhe Shi

Journal article · Journal of Construction Engineering and Management · Published online 2 November 2026 · January 2027 issue

[Publication record](https://doi.org/10.1061/jcemd4.coeng-18794) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:aqlVkmm33-oC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib)

### Original Abstract

The [journal abstract](https://doi.org/10.1061/jcemd4.coeng-18794) gives the Division 06 results. The [second preprint version](https://arxiv.org/abs/2512.09360v2) provides an additional route to the study.

### Author Summary

A broad construction price index can hide a price increase in the wood product a contractor needs. The study compares forecasts for individual material categories identified by six-digit codes in construction estimates. A neural network adapted to the price series gave the lowest errors. For each category, the authors averaged the absolute percentage errors over time. The median of those averages was 1.60% across categories in [Wood, Plastics and Composites](https://arxiv.org/pdf/2512.09360v2#page=13).

### Research Questions

Do commodity and economic indicators help at the level of a material section? Does the ranking of methods persist when the inputs change?

### Keywords

Search terms include construction cost estimation, material price forecasting, MasterFormat and time series.

## Historical Context

### State of the Field

Construction economists were already studying how inflation passes between materials. A contractor preparing a detailed estimate must also identify the series that belongs to each specification.

### Prior Work

[Abdul Nabi and colleagues (2024)](https://doi.org/10.1061/jcemd4.coeng-13893) studied how inflation passes between construction materials. [Abbasimehr and Paki (2021)](https://doi.org/10.1007/s12652-020-02761-x) compared ways of using a sequence of past observations to forecast a time series. A buyer needs both perspectives. A market signal matters only if it improves the forecast for the section in the bid.

### Research Gap

A forecast can track an aggregate index closely while missing a jump in the material that dominates the next purchase.

### What Was New at the Time

The forecast is tied to a specification section, so an estimator can trace a model comparison to a purchase.

## Scientific Contributions

![Section price history. Add indicators available at bid time. Forecast that material section.](figures/decision.svg)

*The forecast for a material category combines its price history with economic indicators available when the bid is prepared.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Use the Construction Specifications Institute’s MasterFormat section as the link between the price series and the estimate. That link makes a forecast error traceable to a purchasing decision.

### Methodology

The authors compare five forecasting methods with material histories alone and with additional commodity and macroeconomic indicators. A long short-term memory network learns which past changes to retain. The statistical comparison includes a model that predicts changes from earlier values and earlier forecast errors.

### Key Findings

The authors report the lowest errors in their comparison for the fine-tuned long short-term memory network. In Division 06 (Wood, Plastics and Composites), they measured each material category separately. The median of the category-level mean absolute percentage errors was 1.60%, and the average was 2.36%. For root mean squared error, which gives more weight to large misses, the median was 4.19 price index points and the average was 7.47.

Each category contributes one percentage error to the comparison in [Table 2](https://arxiv.org/pdf/2512.09360v2#page=13). The authors first average the absolute differences between forecasts and observations as a percentage of the observed index across forecast dates. The median describes the middle of the resulting distribution across categories. The mean gives each category equal weight.

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://doi.org/10.1061/jcemd4.coeng-18794) · Abstract, price series and forecasting designs
- [E2](https://arxiv.org/pdf/2512.09360v2#page=13) · Page 13, Table 2, Division 06, fine-tuned long short-term memory row, median and mean columns

## Understanding the Results

### Intuitive Explanation

A supplier quote belongs to a product, while a budget often groups many products. A change in lumber can matter greatly to a framing package even if the entire budget barely moves.

### Examples and Counterexamples

Consider a wood specification with a monthly price history. The output is a forecast for that section. Substituting a division-wide forecast assigns the same movement to products that may have different supply chains.

### Assumptions

The section mapping must remain consistent over time. An explanatory series must have been available on the date of the estimate.

### Limitations

A supplier’s delivery charge or a project discount can change a contractor’s purchase price even when the published index stays flat.

### Common Misinterpretations

The forecast error measures the gap between the predicted and observed index. To estimate its effect on a bid, check the purchase date, the quantity and how the supplier sets the price.

## Research Evolution

### Publication Timeline

The study first appeared as a preprint in December 2025. The journal published it online on 2 November 2026 and assigned it to the January 2027 issue.

- [2025-12-10](https://arxiv.org/abs/2512.09360v1) · The authors posted the first arXiv version.
- [2026-11-02](https://ascelibrary.org/doi/pdf/10.1061/JCEMD4.COENG-18794#page=1) · The publisher released the journal article online.
- [2026-11-04](https://arxiv.org/abs/2512.09360v2) · The arXiv title for v2 is “A Granular Framework for Construction Material Price Forecasting: Econometric and Machine-Learning Approaches”.
- [2027-01](https://doi.org/10.1061/jcemd4.coeng-18794) · The journal assigns the article to its January 2027 issue.

The [version history](history.yml) lists the source for each date.

### Subsequent Developments

[Wu and colleagues (2026)](https://doi.org/10.1002/eng2.70976) compared price predictions for sand and gravel using simulated data. Their materials and data source give readers a separate setting in which to examine forecasting methods.

### Independent Validation

Table 2 reports forecasts for observed price indices in Division 06. Wu and colleagues used simulated prices for sand and gravel. To compare methods on a bid, give each method the same price history and the indicators available on the forecast date.

[Sources reviewed on 13 December 2026](evidence.yml) · [Sample of 5 citing records indexed by OpenAlex](https://api.openalex.org/works?filter=cites:W4417290348)

## Relevance Today

### Enduring Contributions

A forecast has a date of availability as well as a date it describes.

### What Has Changed

A [benchmark for sand and gravel prices](https://doi.org/10.1002/eng2.70976) now offers a comparison on synthetic data. A bidder using observed prices can carry over the idea of a common forecast horizon while keeping results for simulated and observed series separate.

### Practical Applications

An estimator can compare a section’s own history with an extended forecast before locking in a procurement allowance.

### When to Use This Method

Use a section forecast when the purchasing scope and the price series describe the same material.

### When Not to Use This Method

When a bespoke item has no comparable history, obtain supplier quotations and record their validity periods.

## Broader Connections

### Connections to Other Fields

Retail demand forecasting also needs a stable link between an item code and a time series. Product substitutions can break that link.

### Connections to My Other Research

Fleet scheduling puts a changing price into an operational decision. A material forecast becomes similarly useful once the purchase date and quantity are attached. Read the companion guide to [Electric fleet charging management considering battery degradation and nonlinear charging profile](../fleet-charging/README.md).

### Modern Interpretations

A cost model can attach a forecast to its specification code and preserve the bid date so that later revisions to price histories remain visible.

## Author's Retrospective

[Reading notes, 14 December 2026](retrospective.md) · [Table 2, material categories](https://arxiv.org/pdf/2512.09360v2#page=13)

### Original Motivation

A bid fixes a price before the contractor buys many of the materials. The study asks how to match a forecast to the specification in the estimate and which economic indicators available at bid time help predict the price of that category.

### Lessons Learned

The category that matters most to a bid may be far from the middle of the error distribution. For Wood, Plastics and Composites, the mean across categories was 2.36%, compared with the median of 1.60%. An estimator can use the distribution to identify where to look next, then examine the forecast for the materials that account for the largest share of the bid.

### What I Would Do Differently Today

For a contractor deciding when to seek a supplier quote, a useful comparison would pair the forecast available on the bid date with the purchase price for the same specification. Weighting each difference by the quantity in the estimate would show which forecasts had the greatest effect on the budget.

## Future Directions

### Unresolved Questions

Do extra indicators help the sections with the greatest budget exposure?

### Testable Hypotheses

Compare identical forecast dates with and without the extra indicators. The prediction is lower quantity-weighted absolute cost error. A tie or increase would reject it.

### Potential Research Opportunities

A procurement calendar could connect forecast horizons to the dates on which suppliers will hold a price.

## Resources

### Code

The [publisher’s data availability statement](https://ascelibrary.org/doi/full/10.1061/JCEMD4.COENG-18794) describes how academic researchers can request selected scripts for noncommercial research. A request should identify the material section and forecasting comparison of interest.

### Data

The inputs include section-level prices, commodity indexes and macroeconomic time series. The Division 06 example defines the material group. Derived data may be available on reasonable request for noncommercial academic research. The [availability statement](https://ascelibrary.org/doi/full/10.1061/JCEMD4.COENG-18794) excludes proprietary inputs.

### Reproduction Instructions

Open [Table 2](https://arxiv.org/pdf/2512.09360v2#page=13) and find the fine-tuned row for the long short-term memory network. Select a measure first, then read it across the median and mean columns. Figure 11 shows individual material sections. Figure 12 places each section alongside the group summaries. For another forecast horizon, compare categories using the same information date.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1061/jcemd4.coeng-18794) for section-level price forecasting. Use [Table 2](https://arxiv.org/pdf/2512.09360v2#page=13) for the median of 1.60% across categories in Division 06 and Figure 11 for forecasts of particular sections. The citation year is 2027. The article appeared online in November 2026.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `lyu2027materialpriceforecasting`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Modeling Inflation Transmission among Different Construction Materials](https://doi.org/10.1061/jcemd4.coeng-13893) (2024).
- [Improving time series forecasting using LSTM and attention models](https://doi.org/10.1007/s12652-020-02761-x) (2021).
- [Comparative Evaluation of Statistical, Machine-Learning, and Deep-Learning Models for Construction Sand and Gravel Price Forecasting: A Synthetic-Data, Simulation-Based Benchmark](https://doi.org/10.1002/eng2.70976) (2026).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

This guide was revised on December 14, 2026, using [Journal abstract, Journal of Construction Engineering and Management (2027)](https://doi.org/10.1061/jcemd4.coeng-18794). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
