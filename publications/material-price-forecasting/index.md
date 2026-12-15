# Granular Framework for Construction Material Price Forecasting: Econometric and Machine-Learning Approaches

## Overview

**Which price should an estimator forecast when a bid specifies a particular construction material?**

Boge Lyu, Qianye Yin, Iris Denise Tommelein, Hanyang Liu, Karnamohit Ranka, Karthik Yeluripati, Junzhe Shi

Journal article · Journal of Construction Engineering and Management · Published online 2 November 2026 · January 2027 issue

[Publication record](https://doi.org/10.1061/jcemd4.coeng-18794) · [Google Scholar](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=Fh8qFr4AAAAJ&citation_for_view=Fh8qFr4AAAAJ:aqlVkmm33-oC)

[Summary](#author-summary) · [Results](#key-findings) · [Example](#examples-and-counterexamples) · [Evidence](#supporting-evidence) · [Resources](#resources) · [When to cite](#when-to-cite) · [BibTeX](cite.bib) · [Citation data](cite.json) · [Article PDF](../../fulltext/material-price-forecasting/article.pdf) · [Page text](../../fulltext/material-price-forecasting/article.jsonl)

### Original Abstract

The [journal abstract](https://doi.org/10.1061/jcemd4.coeng-18794) gives the Division 06 results. The [journal article on arXiv](https://arxiv.org/pdf/2512.09360v2#page=1) includes the original abstract and the online publication date.

### Author Summary

A broad construction price index can hide a price increase in the wood product a contractor needs. The study compares forecasts for individual material categories identified by six-digit codes in construction estimates. A neural network adapted to the price series gave the lowest errors. For each category, the authors averaged the absolute percentage errors over time. The median of those averages was 1.60% across categories in [Wood, Plastics and Composites](https://arxiv.org/pdf/2512.09360v2#page=13).

### Research Questions

Do commodity and economic indicators help at the level of a material section? Does the ranking of methods persist when the inputs change?

### Keywords

The study compares quarterly forecasts of construction material prices by specification and traces each prediction through the next data update.

| Search by | Terms for this work |
| --- | --- |
| Research areas | [Machine Learning and Deep Learning](../../research/machine-learning.md) |
| Methods | [Time series forecasting](../by-method.md#time-series-forecasting) · [Long short-term memory networks](../by-method.md#long-short-term-memory-networks) · [Econometric modeling](../by-method.md#econometric-modeling) |
| Research problems | Material price forecasting · Forecast comparison |
| Applications | [Construction and cost estimation](../by-application.md#construction-and-cost-estimation) |
| Related terms | construction cost estimation · MasterFormat |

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

![The forecaster combines past prices for a material category with indicators available on the bid date to predict that category’s price.](figures/decision.svg)

*The forecast for a material category combines its price history with economic indicators available when the bid is prepared.* The green markers show the starting point, decision and outcome from top to bottom.

### Core Ideas

Use the Construction Specifications Institute’s MasterFormat section as the link between the price series and the estimate. That link makes a forecast error traceable to a purchasing decision.

### Methodology

The authors compare five forecasting methods with material histories alone and with additional commodity and macroeconomic indicators. A long short-term memory network learns which past changes to retain. The statistical comparison includes a model that predicts changes from earlier values and earlier forecast errors.

Figure 10 shows the order of operations for each forecast quarter. The model predicts a section’s price index from information available up to that point. Once the actual index arrives, it joins the history used to update the model for the next quarter. This sequence keeps the answer for the current quarter out of its own forecast.

### Key Findings

The authors report the lowest errors in their comparison for the fine-tuned long short-term memory network. In Division 06 (Wood, Plastics and Composites), they measured each material category separately. The median of the category-level mean absolute percentage errors was 1.60%, and the average was 2.36%. For root mean squared error, which gives more weight to large misses, the median was 4.19 price index points and the average was 7.47.

Each category contributes one percentage error to the comparison in [Table 2](https://arxiv.org/pdf/2512.09360v2#page=13). The authors first average the absolute differences between forecasts and observations as a percentage of the observed index across forecast dates. The median describes the middle of the resulting distribution across categories. The mean gives each category equal weight.

Changing the inputs and tuning the same forecasting model lowered the typical error. Across Division 06 sections, the median of the section errors was 7.88% for the base model and 1.60% for the fine-tuned model that incorporated market indicators.

The mean is more sensitive than the median to sections with unusually large errors. Table 2 reports both summaries of the section errors for Division 06.

| Forecast specification | Median across sections | Mean across sections |
| --- | --- | --- |
| Long short-term memory network, base | 7.88% | 9.56% |
| Long short-term memory network, fine-tuned | 1.60% | 2.36% |
| Transformer, fine-tuned | 6.29% | 7.71% |

### Supporting Evidence

The [evidence record](evidence.yml) lists the source version and the conditions for each claim.

- [E1](https://arxiv.org/pdf/2512.09360v2#page=13) · File page 13, Figure 10 and the model specifications in Table 2
- [E2](https://arxiv.org/pdf/2512.09360v2#page=13) · Page 13, Table 2, Division 06, fine-tuned long short-term memory row, median and mean columns

Page numbers below refer to the [source file](https://arxiv.org/pdf/2512.09360v2) (Journal article on arXiv v2).

- [E3](https://arxiv.org/pdf/2512.09360v2#page=13) · File page 13, Figure 10 and the forecast evaluation sequence
- [E4](https://arxiv.org/pdf/2512.09360v2#page=13) · File page 13, Table 2, Division 06

## Understanding the Results

### Intuitive Explanation

A supplier quote belongs to a product, while a budget often groups many products. A change in lumber can matter greatly to a framing package even if the entire budget barely moves.

### Examples and Counterexamples

An estimator pricing section 060523 can follow that series in Figure 11(a). The chart places the predicted and observed price indexes on the same quarterly timeline. Forecasts run from the first quarter of 2023 through the second quarter of 2025. A purchasing decision for a particular quarter depends on the gap between the curves at that date, while the median in Table 2 describes the whole material group.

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

The authors used observed price indices to evaluate forecasts for wood, plastics and composites in Table 2. Wu and colleagues studied simulated sand and gravel prices. A contractor comparing the methods for a bid could give both models the same price history, limit the economic indicators to those available on the bid date and check each forecast against the next published prices.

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

[Reading notes, 15 December 2026](retrospective.md) · [Journal article on arXiv v2](https://arxiv.org/pdf/2512.09360v2)

### Original Motivation

A bid fixes a price before the contractor buys many of the materials. The study asks how to match a forecast to the specification in the estimate and which economic indicators available at bid time help predict the price of that category.

### Lessons Learned

The [median error for wood, plastics and composites in Table 2](https://arxiv.org/pdf/2512.09360v2#page=13) helps me choose a forecasting method across a portfolio of materials. For a bid, I would start with the section that accounts for the most spending and inspect its forecast at the intended purchase date. A small miss on that item can matter more to the budget than a large one on a minor item.

### What I Would Do Differently Today

I would evaluate forecasts at the dates when a buyer can still lock in a price. Combining the quoted quantity, purchase date and available price would let an estimator compare methods by the resulting budget error.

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

Start with the material code in [Figure 11](https://arxiv.org/pdf/2512.09360v2#page=15). Follow the sequence in Figure 10 from prediction to observation to update. Use Table 2 to compare the base and fine-tuned versions of the same model. Figure 12 places individual sections alongside the group summaries.

## Citation

### When to Cite

Cite the [journal article](https://doi.org/10.1061/jcemd4.coeng-18794) for section-level price forecasting. Use [Table 2](https://arxiv.org/pdf/2512.09360v2#page=13) for the median of 1.60% across categories in Division 06 and Figure 11 for forecasts of particular sections. The citation year is 2027. The article appeared online in November 2026.

For a question about the evaluation design, [Figure 10](https://arxiv.org/pdf/2512.09360v2#page=13) gives the order in which forecasts and observations enter the model.

### BibTeX

The [BibTeX entry](cite.bib) uses the key `lyu2027materialpriceforecasting`. The [collection bibliography](../../publications.bib) includes this record.

### References

The [reference file](references.bib) includes the works discussed in this guide.

- [Modeling Inflation Transmission among Different Construction Materials](https://doi.org/10.1061/jcemd4.coeng-13893) (2024).
- [Improving time series forecasting using LSTM and attention models](https://doi.org/10.1007/s12652-020-02761-x) (2021).
- [Comparative Evaluation of Statistical, Machine-Learning, and Deep-Learning Models for Construction Sand and Gravel Price Forecasting: A Synthetic-Data, Simulation-Based Benchmark](https://doi.org/10.1002/eng2.70976) (2026).
- [Electric fleet charging management considering battery degradation and nonlinear charging profile](https://doi.org/10.1016/j.energy.2023.129094) (2023).

## Revision History

On December 15, 2026, the guide added the quarterly forecast sequence and the comparison between model specifications. It also explains how to compare price forecasts at the date of a bid.

This guide was revised on December 14, 2026, using [Journal abstract, Journal of Construction Engineering and Management (2027)](https://doi.org/10.1061/jcemd4.coeng-18794). The [research timeline](history.yml) records the dates of the underlying work.

[Browse by topic](../README.md) · [Browse by year](../by-year.md) · [Research home](../../README.md)
