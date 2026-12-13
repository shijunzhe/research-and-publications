"""Build publication indexes from publications/*/paper.yml (Python 3 + PyYAML).

Run python3 scripts/build_catalog.py after editing a record. Add --check to
report drift without writing. The first entry is a preprint. Add a renderer
for a new publication type before indexing it.
"""
from argparse import ArgumentParser
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]


def citation(record):
    if record["status"] != "preprint" or not record.get("arxiv"):
        raise ValueError(f"Unsupported reference type for {record['id']}")
    names = " and ".join(f"{a['family']}, {a['given']}" for a in record["authors"])
    title = re.sub(r"\bVLMs\b", "{VLMs}", record["title"])
    fields = {
        "title": title, "author": names, "year": record["year"],
        "eprint": record["arxiv"], "archivePrefix": "arXiv",
        "primaryClass": record["primary_class"], "doi": record["arxiv_doi"],
        "url": record["links"]["paper"],
    }
    body = ",\n".join(f"  {key:13} = {{{value}}}" for key, value in fields.items())
    return f"@misc{{{record['citekey']},\n{body}\n}}\n"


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
        else:
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Regenerate " + ", ".join(stale))
