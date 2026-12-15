"""Build the reader-facing pages from the profile, reading paths and bibliography."""
from collections import Counter
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[1]
KIND = {"journal": "Journal article", "conference": "Conference paper", "preprint": "Preprint",
        "software": "Software", "working-paper": "Working paper"}
EXTRA = {"software", "working-paper"}


def load(name):
    return yaml.safe_load((ROOT / name).read_text(encoding="utf8"))


def status(row):
    if row.get("submission_status") == "not submitted":
        return "Preprint, not submitted for publication"
    return KIND[row["status"]]


def assemble(records):
    index = {p["id"]: p for p in records}
    profile = load("profile.yml")
    topics = load("research-interests.yml")["topics"]
    featured = load("featured.yml")
    main = [p for p in records if p["status"] not in EXTRA]
    extras = [p for p in records if p["status"] in EXTRA]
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
            f'[Citation guidance]({note}#when-to-cite) · [BibTeX]({p["id"]}/cite.bib)')


def pages(records):
    profile, topics, featured, index, papers, extras = assemble(records)
    out = {}
    def put(name, blocks):
        out[ROOT / name] = "\n\n".join(blocks).strip() + "\n"

    counts = Counter(p["status"] for p in papers)
    inventory = (f'The collection includes {counts["journal"]} journal articles, '
                 f'{counts["conference"]} conference papers and {counts["preprint"]} preprints. '
                 'Software and working papers appear separately in [supplementary records](../resources/README.md#supplementary-records).')
    topic_keys = {t["id"] for t in topics}
    for path in (ROOT / "research").glob("*.md"):
        if path.name != "README.md" and path.stem not in topic_keys:
            raise ValueError("Review an unlisted reading path: " + path.name)
    links = " · ".join(f'[{k}]({v})' for k, v in profile["profiles"].items())
    home = [f'# {profile["name"]}, {profile["degree"]}', profile["summary"], profile["focus"],
            profile["affiliation"], profile["education"], f'**{links}**', '## Current research interests']
    orientation = load("research-interests.yml")["orientation"]
    research = ["# Research topics", orientation["research"]]
    intro = orientation["catalog"]
    by_topic = ["# Publications by topic", intro, inventory,
                "[Browse by year](by-year.md) · [Research topics](../research/README.md) · [Bibliography](../publications.bib) · [Research home](../README.md)"]
    by_year = ["# Publications by year", intro, inventory,
               "Each paper appears once under its citation year. The publication timeline in each guide separates the first public version, online publication and journal issue.",
               "[Browse by topic](README.md) · [Research home](../README.md)"]
    current = [t for t in topics if t["group"] == "Current research"]
    home.append("\n".join(f'* [{t["title"]}](research/{t["id"]}.md) · {t["question"]}' for t in current))
    home.append("## Featured research")
    for item in featured:
        p = index[item["id"]]
        folder = 'publications/' + p["id"] + '/'
        anchors = [f'[Read the guide]({folder}README.md)', f'[Evidence]({folder}README.md#supporting-evidence)']
        if item.get("example"):
            anchors.append(f'[{item["label"]}]({folder}{item["example"]})')
        anchors += [f'[Paper]({p["links"]["preprint"] if p["status"] == "preprint" else p["links"]["paper"]})',
                    f'[When to cite]({folder}README.md#when-to-cite)', f'[BibTeX]({folder}cite.bib)']
        authors = ", ".join(a["given"] + " " + a["family"] for a in p["authors"])
        home += ['### ' + item["question"], item["takeaway"] + ' ' + item["evidence"],
                 f'[{p["title"]}]({folder}README.md)<br>{authors} · {status(p)} · {p["year"]}', " · ".join(anchors)]
    home += [orientation["comparison"], "## Research topics", orientation["continuity"], orientation["methods"]]
    methods = []
    for paper in profile.get("background", []):
        p = index[paper["id"]]
        methods.append(f'* [{paper["label"]}]({p["note"]["path"]}) · *{p["venue"]}* ({p["year"]})<br>\n'
                       f'  {paper["text"]}')
    if methods:
        home.append("\n".join(methods))
    for group in dict.fromkeys(t["group"] for t in topics):
        rows = [t for t in topics if t["group"] == group]
        research += ["## " + group, "\n".join(f'* [{t["title"]}]({t["id"]}.md) · {t["question"]}' for t in rows)]
        if group != "Current research":
            home.append(" · ".join(f'[{t["title"]}](research/{t["id"]}.md)' for t in rows))
    research.append('[Publications by topic](../publications/README.md) · [Research home](../README.md)')
    for topic in topics:
        route = [f'# {topic["title"]}', '## ' + topic["question"], topic["introduction"]]
        for key, reason in topic["steps"]:
            p = index[key]
            folder = "../publications/" + key + "/"
            route += ['### ' + p["note"]["question"], reason,
                      f'[{p["title"]}]({folder}README.md) · [Results]({folder}README.md#key-findings) · '
                      f'[Evidence]({folder}evidence.yml) · [When to cite]({folder}README.md#when-to-cite)']
        route += ['[All topics](README.md) · [Publications](../publications/README.md) · [Research home](../README.md)']
        put("research/" + topic["id"] + ".md", route)
        if topic["primary"]:
            by_topic += ["## " + topic["title"], f'[Follow this reading path](../research/{topic["id"]}.md)',
                         "\n".join(entry(index[k]) for k in topic["primary"])]
    for year in sorted({p['year'] for p in papers}, reverse=True):
        by_year += ["## " + str(year), "\n".join(entry(p) for p in papers if p['year'] == year)]
    for listing in (by_topic, by_year):
        listing += ["## Supplementary records", "\n".join(map(entry, extras)),
                    "[Resources](../resources/README.md) · [Research home](../README.md)"]
    related = "\n".join(f"* [{question}]({url})" for question, url in orientation["paths"])
    home += ["## Research perspectives and open questions", orientation["essays"], related,
             "## All publications", inventory.replace("../resources/", "resources/"),
             "[By topic](publications/README.md) · [By year](publications/by-year.md) · [BibTeX](publications.bib) · [Structured catalog](publications.yml)",
             "## Resources and academic profiles",
             "The [resource guide](resources/README.md) links to saved examples, software, data access information and citation guidance. [Report a correction or ask about reuse](resources/README.md#questions-and-corrections).",
             links]
    put("README.md", home)
    put("research/README.md", research)
    put("publications/README.md", by_topic)
    put("publications/by-year.md", by_year)
    return out
