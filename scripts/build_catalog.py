"""Generate navigation, reader indexes and citations from publications/*/paper.yml with PyYAML.

Use --check to compare the local files without writing them.
"""
from argparse import ArgumentParser
from pathlib import Path
import re
import yaml

from navigation import pages

ROOT = Path(__file__).resolve().parents[1]
TYPES = {
    "journal": "article", "conference": "inproceedings",
    "preprint": "misc",
    "software": "misc",
}


def tex(value):
    return str(value).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def citation(record):
    status = record["status"]
    if status not in TYPES:
        raise ValueError(f"Unknown publication type for {record['id']}")
    names = " and ".join(f"{a['family']}, {a['given']}" for a in record["authors"])
    title = re.sub(r"\bVLMs\b", "{VLMs}", record["title"])
    if status != "preprint" or "{VLMs}" not in title:
        title = "{" + title.replace("LiNi x Mn y Co z O2", r"LiNi$_x$Mn$_y$Co$_z$O$_2$") + "}"
    fields = {"title": tex(title).replace(r"\_", "_"), "author": tex(names), "year": record["year"]}
    if status == "preprint":
        fields.update(eprint=record["arxiv"], archivePrefix="arXiv",
                      primaryClass=record["primary_class"], doi=record["arxiv_doi"])
    else:
        place = {"journal": "journal", "conference": "booktitle"}
        fields[place.get(status, "howpublished")] = tex(record["venue"])
        for key, target in (("volume", "volume"), ("issue", "number"), ("page", "pages"),
                            ("article-number", "pages"), ("publication_stage", "note"),
                            ("version", "version"), ("doi", "doi")):
            if record.get(key):
                val = record[key]
                if key in {"page", "issue"}:
                    val = re.sub(r"(?<=\d)-(?=\d)", "--", val)
                fields[target] = val
    fields["url"] = record["links"]["paper"]
    body = ",\n".join(f"  {key:13} = {{{value}}}" for key, value in fields.items())
    return f"@{TYPES[status]}{{{record['citekey']},\n{body}\n}}\n"


def outputs():
    records, keys, files = [], set(), {}
    for source in sorted(ROOT.glob("publications/*/paper.yml")):
        row = yaml.safe_load(source.read_text(encoding="utf-8"))
        if row["id"] != source.parent.name or row["citekey"] in keys:
            raise ValueError(f"Check identifier or duplicate citekey in {source}")
        if not (ROOT / row["note"]["path"]).is_file():
            raise ValueError(f"Missing note for {row['id']}")
        keys.add(row["citekey"])
        records.append(row)
        files[source.with_name("cite.bib")] = citation(row)
    if not records:
        raise ValueError("No paper records found")
    records.sort(key=lambda r: (-r["year"], r["id"]))
    files[ROOT / "publications.bib"] = "\n".join(map(citation, records))
    files[ROOT / "publications.yml"] = (
        "# Generated from publications/*/paper.yml by scripts/build_catalog.py\n"
        + yaml.safe_dump(records, allow_unicode=True, sort_keys=False, width=100)
    )
    files.update(pages(records, citation))
    return files


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for path, content in outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        elif not path.exists() or path.read_text(encoding="utf-8") != content:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Regenerate " + ", ".join(stale))
