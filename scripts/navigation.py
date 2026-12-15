"""Build the reader-facing pages from the profile, reading paths and bibliography."""
from collections import Counter
from pathlib import Path
import re

import yaml

from discovery import exports, validate

ROOT = Path(__file__).resolve().parents[1]
KIND = {"journal": "Journal article", "conference": "Conference paper", "preprint": "Preprint",
        "software": "Software"}
EXTRA = {"software"}


def load(name):
    return yaml.safe_load((ROOT / name).read_text(encoding="utf8"))


def status(row):
    if row["status"] == "preprint" and row["venue"] == "arXiv":
        return "arXiv preprint"
    return KIND[row["status"]]


def assemble(records):
    index = {p["id"]: p for p in records}
    profile = load("profile.yml")
    topics = load("research-interests.yml")["topics"]
    featured = load("featured.yml")
    main = [p for p in records if p["status"] not in EXTRA]
    extras = [p for p in records if p["status"] in EXTRA]
    validate(records, topics)
    for topic in topics:
        if "primary" in topic:
            raise ValueError("Set primary_research_area in paper.yml for " + topic["id"])
        assigned = [r["id"] for r in main if r["primary_research_area"] == topic["id"]]
        priority = [k for k, _ in topic["steps"] if k in assigned]
        topic["primary"] = list(dict.fromkeys(priority + assigned))
    assignments = Counter(k for t in topics for k in t["primary"])
    if assignments != Counter(p["id"] for p in main):
        raise ValueError("Give every paper exactly one primary topic. Check " + str(assignments))
    if len(set(t["id"] for t in topics)) != len(topics) or not any(t["group"] == "Current research" for t in topics):
        raise ValueError("Check topic identifiers and current research")
    if not featured or len({f["id"] for f in featured}) != len(featured):
        raise ValueError("Check featured selections")
    for t in topics:
        if not re.fullmatch("[a-z0-9-]+", t["id"]) or not t["steps"]:
            raise ValueError("Check the reading path for " + t["title"])
        for key, detail in t["steps"]:
            if key not in index or not detail.strip():
                raise ValueError("Missing reading step for " + key)
    for f in featured:
        if f["id"] not in assignments:
            raise ValueError("Unknown featured paper " + f["id"])
        for field in ("example", "figure"):
            if f.get(field) and not (ROOT / "publications" / f["id"] / f[field]).is_file():
                raise ValueError("Missing featured file " + f[field])
    return profile, topics, featured, index, main, extras


def entry(p):
    note = f'{p["id"]}/README.md'
    date = str(p["year"])
    if p.get("online_date") and str(p["online_date"])[:4] != date:
        date += " issue, online " + p["online_date"]
    return (f'* [{p["title"]}]({note}) · {status(p)} · {date}<br>\n'
            f'  {p["note"]["question"]} [Source]({p["links"]["paper"]}) · '
            f'[Citation guidance]({note}#when-to-cite) · [BibTeX]({p["id"]}/cite.bib) · [Citation data]({p["id"]}/cite.json)')


def pages(records, citation):
    profile, topics, featured, index, papers, extras = assemble(records)
    out = exports(papers, extras, topics, citation, featured)
    def put(name, blocks):
        out[ROOT / name] = "\n\n".join(blocks).strip() + "\n"

    counts = Counter(p["status"] for p in papers)
    inventory = (f'The collection includes {counts["journal"]} journal articles, '
                 f'{counts["conference"]} conference papers and {counts["preprint"]} preprints. '
                 'The [software archive](../resources/README.md#research-software) provides the code and saved results for a study of human oversight.')
    topic_keys = {t["id"] for t in topics}
    for path in (ROOT / "research").glob("*.md"):
        if path.name != "README.md" and path.stem not in topic_keys:
            raise ValueError("Review an unlisted reading path: " + path.name)
    links = " · ".join(f'[{k}]({v})' for k, v in profile["profiles"].items())
    home = [f'# {profile["name"]}, {profile["degree"]}', profile["summary"], profile["focus"],
            profile["affiliation"], profile["education"], f'**{links}**', '## Current research interests']
    orientation = load("research-interests.yml")["orientation"]
    research = ["# Research topics", orientation["research"],
                "[All papers by area](../publications/README.md) · [Methods](../publications/by-method.md) · "
                "[Applications](../publications/by-application.md) · [Literature reviews](../resources/literature-review.md)"]
    intro = orientation["catalog"]
    browse = ("[By research area](README.md) · [By method](by-method.md) · [By application](by-application.md) · "
              "[By year](by-year.md) · [Research topics](../research/README.md) · [Research home](../README.md)")
    cite_links = ("[Full text and figures](../fulltext/README.md) · [Citation guide](../resources/literature-review.md) · [Literature review data](literature.json) · "
                  "[Papers in BibTeX](papers.bib) · [Citation data for papers](papers.csl.json)")
    by_topic = ["# Publications by research area", intro, inventory, browse, cite_links]
    by_year = ["# Publications by year", intro, inventory,
               "Each paper appears once under its citation year. The publication timeline in each guide separates the first public version, online publication and journal issue.",
               browse, cite_links]
    current = [t for t in topics if t["group"] == "Current research"]
    home.append("\n".join(f'* [{t["title"]}](research/{t["id"]}.md) · {t["question"]}' for t in current))
    home.extend([orientation["foundation"], "## Featured research"])
    for item in featured:
        p = index[item["id"]]
        folder = 'publications/' + p["id"] + '/'
        anchors = [f'[Read the guide]({folder}README.md)', f'[Evidence]({folder}README.md#supporting-evidence)']
        if item.get("example"):
            anchors.append(f'[{item["label"]}]({folder}{item["example"]})')
        anchors += [f'[Paper]({p["links"]["preprint"] if p["status"] == "preprint" else p["links"]["paper"]})',
                    f'[When to cite]({folder}README.md#when-to-cite)', f'[BibTeX]({folder}cite.bib)',
                    f'[Citation data]({folder}cite.json)']
        authors = ", ".join(a["given"] + " " + a["family"] for a in p["authors"])
        home += ['### ' + item["question"], item["takeaway"] + ' ' + item["evidence"],
                 f'[{p["title"]}]({folder}README.md)<br>{authors} · {status(p)} · {p["year"]}', " · ".join(anchors)]
        if item.get("follow_up"):
            home.append(item["follow_up"])
    home += [orientation["comparison"], "## Research areas", orientation["continuity"], orientation["methods"]]
    methods = []
    for paper in profile.get("background", []):
        p = index[paper["id"]]
        methods.append(f'* [{paper["label"]}]({p["note"]["path"]}) · *{p["venue"]}* ({p["year"]})<br>\n'
                       f'  {paper["text"]}')
    if methods:
        home.append("\n".join(methods))
    home.append('### Browse by research area')
    for group in dict.fromkeys(t["group"] for t in topics):
        rows = [t for t in topics if t["group"] == group]
        research += ["## " + group, "\n".join(f'* [{t["title"]}]({t["id"]}.md) · {t["question"]}' for t in rows)]
        if group == "Research areas":
            home.append("\n".join(f'* [{t["title"]}](research/{t["id"]}.md) · {t["question"]}' for t in rows if t.get("show_on_home", True)))
    research.append('[Browse all applications](../publications/by-application.md)')
    research.append('[Publications by research area](../publications/README.md) · [Research home](../README.md)')
    for topic in topics:
        route = [f'# {topic["title"]}', '## ' + topic["question"], topic["introduction"]]
        for key, reason in topic["steps"]:
            p = index[key]
            folder = "../publications/" + key + "/"
            date = str(p['year'])
            if p.get('online_date') and date != str(p['online_date'])[:4]:
                date += ' issue, online ' + str(p['online_date'])[:4]
            route += ['### ' + p["note"]["question"], reason,
                      f'{status(p)} · {date}' if p["status"] == "preprint" else f'{status(p)} · {p["venue"]} · {date}',
                      f'[{p["title"]}]({folder}README.md) · [Results]({folder}README.md#key-findings) · '
                      f'[Evidence]({folder}evidence.yml) · [When to cite]({folder}README.md#when-to-cite) · [BibTeX]({folder}cite.bib)']
        if topic["group"] == "Research areas":
            related = [p for p in papers if topic["id"] in p["research_areas"]
                       and p["id"] not in {k for k, _ in topic["steps"]}]
            if related:
                route.extend(["## Related papers", "\n".join(
                    f'* [{p["title"]}](../{p["note"]["path"]}) ({p["year"]})' for p in related)])
        route += ['[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)']
        put("research/" + topic["id"] + ".md", route)
        if topic["primary"]:
            by_topic += ["## " + topic["title"], f'[Follow this reading path](../research/{topic["id"]}.md)',
                         "\n".join(entry(index[k]) for k in topic["primary"])]
    for year in sorted({p['year'] for p in papers}, reverse=True):
        by_year += ["## " + str(year), "\n".join(entry(p) for p in papers if p['year'] == year)]
    for listing in (by_topic, by_year):
        listing += ["## Research software", "\n".join(map(entry, extras)),
                    "[Resources](../resources/README.md) · [Research home](../README.md)"]
    related = "\n".join(f"* [{question}]({url})" for question, url in orientation["paths"])
    home += ["## Research perspectives and open questions", orientation["essays"], related,
             "[Explore questions across years](research/README.md#cross-disciplinary-research-questions)",
             "## All publications", inventory.replace("../resources/", "resources/"),
             "[By research area](publications/README.md) · [By method](publications/by-method.md) · "
             "[By application](publications/by-application.md) · [By year](publications/by-year.md)",
             "## Resources and citation",
             "The [literature review guide](resources/literature-review.md) connects each research question to the original work, its publication status and the evidence for a claim.",
             "[Full text and figures](fulltext/README.md) · [Literature review data](publications/literature.json) · [Papers in BibTeX](publications/papers.bib) · "
             "[Citation data for papers](publications/papers.csl.json) · [Full catalog](publications.yml) · [Full bibliography](publications.bib)",
             "The [resource guide](resources/README.md) links to saved examples, software, data access information and citation guidance. [Report a correction or ask about reuse](resources/README.md#questions-and-corrections).",
             links]
    put("README.md", home)
    put("research/README.md", research)
    put("publications/README.md", by_topic)
    put("publications/by-year.md", by_year)
    return out
