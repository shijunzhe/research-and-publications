# Finding and citing research

The [literature index](../publications/literature.json) pairs a research question with the paper, the version that supports the answer and the location of the evidence. It covers journal articles, conference papers and preprints. The [full catalog](../publications.yml) also includes the research software. Each study has a single citation entry. Its guide links earlier versions to the claims they support.

## Choose the paper that supports the claim

The same visible error can have different causes. A model may miss a symbol during search or count the right locations incorrectly. The comparisons below identify the evidence for each explanation.

| Question for a review | Source to inspect | What to compare |
| --- | --- | --- |
| When can tiling help a vision-language model find small objects? | [Coverage theorem](https://arxiv.org/html/2610.09313v3#S5) and [evaluation](https://arxiv.org/html/2610.09313v3#S6) · [Citation](../publications/vlm-small-objects/README.md#when-to-cite) | Compare the scale and content of each view. Check the theorem’s conditions for preserving expected detections and the evaluation’s input cost. |
| How can visual counting fail after correct localization? | [Figure 3](https://arxiv.org/html/2610.25503v1#S7.F3) and [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) · [Citation](../publications/visual-set-reporting/README.md#when-to-cite) | Figure 3 shows a complete list and a wrong total. Table 8 separates counting the same records from changing the procedure. |
| How does a forecast of battery degradation depend on future use? | [Discussion and Figure 5d](https://www.nature.com/articles/s41467-026-69369-1) · [Citation](../publications/imoe/README.md#when-to-cite) | Match the forecast horizon and operating schedule to the reuse decision. |
| How does nonlinear charging affect fleet scheduling? | [Journal article](https://doi.org/10.1016/j.energy.2023.129094) and [worked schedule](../publications/fleet-charging/README.md#key-findings) · [Citation](../publications/fleet-charging/README.md#when-to-cite) | Figures 13 to 16 in the author manuscript show the charger changing hands at minute 115. Table III relates the charging times to the work each robot completes. |
| How does the choice of counting rule affect document pages? | [Table 9](https://arxiv.org/pdf/2610.25503v1#page=26) · [Citation](../publications/visual-set-reporting/README.md#when-to-cite) | Compare written counts and list counts in the same reply before changing the prompt. |
| What changes when a model verifies proposed symbols? | [Table 11](https://arxiv.org/pdf/2610.09313v3#page=38) · [Citation](../publications/vlm-small-objects/README.md#when-to-cite) | Compare missed symbols and spurious reports per annotated symbol for the same model. |
| Which driving classifier provides the best fuel economy? | [Recognition results and Table 2](../publications/driving-conditions/README.md#key-findings) · [Citation](../publications/driving-conditions/README.md#when-to-cite) | Read the classification and vehicle comparisons separately. The vehicle study weights fuel economy by driving time. |

## Search the collection

The [full text collection](../fulltext/README.md) links each document to its paper guide and source. Use the page text to find a passage and open the matching page in the original file to check the figure, table or equation.

The [method index](../publications/by-method.md) groups papers across fields. The [application index](../publications/by-application.md) groups methods used on related systems. The [year index](../publications/by-year.md) uses the citation year.

The search tool accepts a research question, a title, an author name, an ORCID researcher identifier, a citation key or a digital object identifier (DOI). You can paste a DOI link directly. A preprint and its journal article lead to the same record when the catalog links the two versions. The first command finds studies of counting errors in vision-language models (VLMs). Run these commands from the repository root with Python 3.

```sh
python3 scripts/find_papers.py "VLM counting errors"
python3 scripts/find_papers.py "https://doi.org/10.48550/arXiv.2610.09313"
python3 scripts/find_papers.py --method "mixed-integer linear programming" --status journal --format bibtex
```

The DOI retrieves the record for the small-object study. The last command exports journal articles that use mixed-integer linear programming. For a topic search, all words can appear in any order across the title, author list, tags, guide summary, citation advice and primary evidence. If that search returns no records, the tool also checks common singular and plural forms and removes common words in questions.

## Find a saved example

A question from the [featured research](../README.md#featured-research) leads directly to the corresponding paper. The archive also supports lookup by drawing or image number.

```sh
python3 scripts/find_papers.py "How can a model locate all 173 shapes and report 188?"
python3 scripts/find_papers.py --examples d020
python3 scripts/find_papers.py --examples "image 028"
```

The results for d020 and d029 point to the matching rows of the [drawing records](../publications/vlm-small-objects/example/legendspot.csv). The [saved reply for d029](../publications/vlm-small-objects/example/README.md) shows the original views. The result for image 028 points to the [saved evaluation](../publications/visual-set-reporting/example/reported.json). Each item in `matching_examples` identifies the file and the record to inspect. The citation formats export the corresponding paper.

## Check the evidence for a claim

The `--evidence` option requires all search words to appear within the statement, conditions, version or source location of the same evidence entry. This query locates the comparison on document pages.

```sh
python3 scripts/find_papers.py --evidence "DocLayNet Table 9"
python3 scripts/find_papers.py --evidence "20 pixels 1000"
```

The first query returns `E7` in `matching_evidence`. Look up `E7` in `primary_evidence` for the result and its conditions. In the [visual reporting study](../publications/visual-set-reporting/README.md#when-to-cite), [Table 9](https://arxiv.org/pdf/2610.25503v1#page=26) compares counting rules on document pages. [Table 8](https://arxiv.org/html/2610.25503v1#S7.T8) reports the comparison on synthetic images. The task and the choice of whether to hold the reply fixed determine which result supports a claim.

The second query finds the matching distance of 20 pixels and the coordinate scale from 0 to 1000 in `E1`. Include the unit to match a specific measurement. The search keeps a decimal number together and pairs a table, figure or page with its number. You can also use these references in an ordinary search. A numbered reference restricts the match to one evidence entry.

The `--text` option searches the documents stored in the collection. For example, this query finds pages about recall on LegendSpot, a benchmark for locating symbols in drawings.

```sh
python3 scripts/find_papers.py --text "LegendSpot recall"
```

Each matching work appears once. The `matching_pages` field lists the page numbers and file links. Add `--format bibtex` or `--format csl` to export the matching papers for a reference manager. To search the entire catalog, use the default search and follow the source links for papers hosted elsewhere.

Use `--application "battery reuse"` to restrict the search to that application. Method and application filters also apply when searching individual evidence entries or stored pages.

## Read a record

Each entry in the [literature index](../publications/literature.json) represents a research work. A digital object identifier (DOI) identifies the publication to cite. If an article also has a preprint, its arXiv identifier and version dates appear in the same entry.

| Fields | Reading guidance |
| --- | --- |
| `id`, `citekey`, `doi`, `source` | Match the local record to its citation key and open the primary source. Use the DOI to match records across catalogs. |
| `authors`, `status`, `venue`, `year` | Keep author order and distinguish a journal article, a conference paper and a preprint. The year follows the citation. An earlier online date or an arXiv version can fall in a different year. |
| `research_areas`, `methods`, `research_problems`, `application_domains` | Look for the question and the method separately. A technique can be the proposed method or a benchmark. |
| `question`, `citation_focus`, `guide_summary`, `when_to_cite` | These editorial notes explain which claims to check. The original abstract is linked in each guide. |
| `featured_question`, `archived_examples` | Featured works include their homepage question. The example list identifies each archived file and the drawing or image to look up. |
| `primary_evidence` | Read `statement` together with `scope` for the claim and the conditions under which it holds. Use `kind`, `source`, `version` and `locator` to verify the result in the original work. Each `id` matches the guide’s evidence file. |
| `full_text` | The source, version and page count identify the document. Stored copies include the license, file paths and checksums. A null value directs readers to the publication record in `source`. |
| `files` | Resolve paths from the repository root. The guide, citation guidance, evidence, timeline and citation files belong to the same work. |

## Import citations

The [paper bibliography](../publications/papers.bib) and the [Citation Style Language data in JavaScript Object Notation (CSL-JSON)](../publications/papers.csl.json) contain the same papers and preprints. Each guide also provides individual citation files in both formats. In the citation data, the genre identifies a preprint and the version identifies the text used in the guide. The [complete bibliography](../publications.bib) includes the software citation.

Cite the original paper for research findings and identify the table, theorem or figure in the version used. If a result depends on a particular preprint revision, include that revision with the source location. The [resource guide](README.md#using-the-materials) describes how to credit saved images, responses and commentary.

[Research areas](../research/README.md) · [All publications](../publications/README.md) · [Research home](../README.md)
