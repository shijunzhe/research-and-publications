"""Verify article files against version-specific catalog records. No network access."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CC = 'https://creativecommons.org/licenses/by/4.0/'


def verify(records, get_doi):
    expected = {ROOT / 'fulltext/README.md'}
    for paper in records:
        info = paper.get('full_text')
        if not info:
            continue
        key = paper['id']
        if not info.get('version') or not info['source'].startswith('https://') or info['pages'] < 1:
            raise ValueError(f'Check source and version for {key}')
        if 'pdf' not in info:
            if any(k in info for k in ('text', 'sha256', 'text_sha256')):
                raise ValueError(f'Incomplete file pair for {key}')
            continue
        if (info.get('license') != CC or not info.get('license_source') or
                not re.fullmatch('[a-z0-9-]+', key)):
            raise ValueError(f'Check reuse terms for {key}')
        for field, suffix, digest in [('pdf', 'pdf', 'sha256'), ('text', 'jsonl', 'text_sha256')]:
            path = ROOT / f'fulltext/{key}/article.{suffix}'
            if (info[field] != path.relative_to(ROOT).as_posix() or path.is_symlink()
                    or path.resolve() != path or hashlib.sha256(path.read_bytes()).hexdigest() != info[digest]):
                raise ValueError(f'Check {field} for {key}')
            expected.add(path)
        with (ROOT / info['pdf']).open('rb') as f:
            if f.read(5) != b'%PDF-':
                raise ValueError(f'Invalid article file for {key}')
        pages = (ROOT / info['text']).read_text(encoding='utf8').splitlines()
        if len(pages) != info['pages']:
            raise ValueError(f'Check page count for {key}')
        for n, line in enumerate(pages, 1):
            page = json.loads(line)
            if not isinstance(page.pop('text'), str) or page != {
                    'id': key, 'doi': get_doi(paper), 'document': 'article', 'page': n}:
                raise ValueError(f'Check page {n} of {key}')
    stray = {p for p in (ROOT / 'fulltext').rglob('*')
             if p.is_symlink() or (p.is_file() and p.name != '.DS_Store' and p not in expected)}
    if stray:
        raise ValueError(f'Unlisted full text files: {sorted(stray)}')


def links(info):
    if not info:
        return ''
    if 'pdf' in info:
        return f" · [Article PDF](../../{info['pdf']}) · [Page text](../../{info['text']})"
    return f" · [Source PDF]({info['source']})"


def index(records, get_doi):
    content = ['# Full text and original figures',
        'Open a paper to see its figures, equations, tables and references in context. Each guide links to the citation for the work. The version column identifies the document you are reading.',
        '## Papers in this collection',
        'Each Portable Document Format (PDF) file preserves the source document. The page text files use JSON Lines, a format with one record per line. Each record gives the paper identifier, digital object identifier (DOI), document type, page number and extracted text. Page numbers start at the first page of the file. Follow the page number back to the PDF to read mathematical symbols, table columns and labels inside figures.',
        'The article files below retain their original credits and carry the [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/). The page text comes from automated extraction with ligatures expanded. Individual credit lines identify any separately licensed material.']
    for r in records:
        f = r.get('full_text', {})
        if 'pdf' not in f:
            continue
        names = ', '.join(' '.join([a['given'], a['family']]) for a in r['authors'])
        url = '../publications/' + r['id'] + '/'
        content.extend(['### ' + r['title'], names + ' (' + str(r['year']) + '). ' + r['venue'] + '.',
                        f"[{f['version']}]({f['source']}) · [DOI](https://doi.org/{get_doi(r)}) · [License notice]({f['license_source']})",
                        f"[Article PDF, {f['pages']} pages](../{f['pdf']}) · [Page text](../{f['text']}) · [Paper guide]({url}README.md) · [BibTeX]({url}cite.bib)"])
        if f.get('supplement'):
            content.append(f"[Supplementary information]({f['supplement']})")
    rows = ['| Paper and citation guide | Version and source |', '| --- | --- |']
    for r in records:
        f = r.get('full_text', {})
        if not f or 'pdf' in f:
            continue
        source = f"[{f['version']}, {f['pages']} pages]({f['source']})"
        rows.append(f"| [{r['title']}](../publications/{r['id']}/README.md) | {source} |")
    content.extend(['## Full text at the source',
        'The version links open the papers at the repositories that host them. The [publication index](../publications/README.md) lists all papers and their citation guides.',
        '\n'.join(rows),
        '[Search the collection](../resources/literature-review.md#search-the-collection) · [Literature index](../publications/literature.json) · [Research home](../README.md)'])
    return '\n\n'.join(content) + '\n'
