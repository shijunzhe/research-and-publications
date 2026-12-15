# Research resources

The examples preserve the image, instructions and original response together. Start with a saved answer to see what a vision-language model received, what it returned and which part of that output a comparison uses.

## Inspect a visual answer

| Question | Input and response | Source and citation |
| --- | --- | --- |
| Where did the extra locations come from? | [Drawing d029 and each view](../publications/vlm-small-objects/example/README.md) · [Recorded requests and replies](../publications/vlm-small-objects/example/requests.json) | [Research release](https://github.com/shijunzhe/vlm-small-objects/tree/342a187a8651db87e9a3b73b5f57aa35dbd9a0b6) · [Cite the search study](../publications/vlm-small-objects/README.md#when-to-cite) |
| Did the list agree with the reported count? | [Image 028 and the instructions](../publications/visual-set-reporting/example/README.md) · [Raw reply](../publications/visual-set-reporting/example/reply.json) · [Saved evaluation](../publications/visual-set-reporting/example/reported.json) | [Research release](https://github.com/shijunzhe/vlm-set-reporting/tree/d550dcf8e03652d7c2cd099c5a02dc82007fff25) · [Cite the reporting study](../publications/visual-set-reporting/README.md#when-to-cite) |

The [drawing comparison](../publications/vlm-small-objects/example/legendspot.csv) contains results from saved answers. The [synthetic shape example](../publications/visual-set-reporting/example/README.md) includes image attribution and the terms for reuse. Screen images and third-party datasets have their own distribution terms.

## Follow a method into its implementation

* The [battery forecasting archive](https://doi.org/10.5281/zenodo.18061208) accompanies the [study of second-life capacity trajectories](../publications/imoe/README.md#resources). Choose a forecast horizon before comparing the error measures.
* The [nonlinear filter implementation](https://github.com/Shida-Jiang/A-new-framework-for-nonlinear-Kalman-filters) accompanies the [covariance study](../publications/covariance-recalibration/README.md#resources). Appendix B connects the filter variants to their conventional counterparts.
* The [battery estimation implementation](https://github.com/Shida-Jiang/EKF_UKF_SOCSOH_estimation) accompanies the [joint charge and health study](../publications/joint-battery-estimation/README.md#resources). The guide identifies the simulated cell and measurement assumptions relevant to the comparison.
* The [battery relaxation preprint](https://arxiv.org/html/2408.01127v3) links the authors’ code and data. The [guide](../publications/relax-estimate-track/README.md#resources) connects the charging pause to the estimates and subsequent tracking.

## Choose a citation

Use a paper’s **When to Cite** section to identify the claim, the version and the corresponding location in the source. The [year index](../publications/by-year.md) uses the citation year. Each guide preserves the dates of earlier versions separately.

The [bibliography](../publications.bib) provides BibTeX entries for reference managers. The [structured catalog](../publications.yml) records titles, ordered author lists, status, keywords and source links. Select entries marked `journal`, `conference` or `preprint` for the research papers.

## Using the materials

The drawing and counting examples have different reuse terms. Follow the source linked with each file when preparing a slide, a dataset or a demonstration.

| Material | Source and terms | What to keep with the example |
| --- | --- | --- |
| Engineering drawing d029, its crops and saved model answers | [LegendSpot data notice](../publications/vlm-small-objects/example/LICENSE-DATA) and [Creative Commons Attribution NonCommercial 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | Credit Junzhe Shi, Yuan Gan and Shida Jiang. Identify reconstructed crops and added marks. The noncommercial condition applies to reuse of the covered material. |
| Synthetic image 028 and the archived messages | [Image and response sources](../publications/visual-set-reporting/example/README.md#source-and-permissions) and [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) | Credit Junzhe Shi, Yuan Gan and Shida Jiang, retain the license link and describe changes. |
| Software, third-party benchmarks and published figures | Each guide identifies the source project, article or data provider. | Follow the terms supplied with that release. Check the original provider’s terms before redistributing a benchmark. |

For a research finding, cite the paper and the relevant figure, table or theorem. For a comparison developed in a guide, link to the dated guide and identify the underlying source. Contact the author about reusing original commentary or illustrations beyond the terms shown with the material.

## Questions and corrections

Use the contact link for Junzhe Shi in the submission history of the [small-object preprint](https://arxiv.org/abs/2610.09313v3) for a question about this collection. For a citation update, include the guide, the relevant passage and the public source. For a [research collaboration](../open-questions/README.md#research-collaboration), describe the decision a better result would change. Public examples or de-identified descriptions are sufficient.

## Supplementary records

The [software archive on human oversight](../publications/oracle-interval/README.md) documents simulated outcomes and the conditions for each comparison. The [early cell-level inverter working paper](../publications/inverter-working-paper/README.md) documents the original research question. Use the [journal study](../publications/cell-throughput-control/README.md#when-to-cite) for the controller’s reported lifetime gains.

[Browse by topic](../publications/README.md) · [Research home](../README.md)
