"""Render paper tags, citation exports and source pointers from the local catalog."""
from collections import defaultdict
from pathlib import Path
import csv
import json
import re

import yaml

import fulltext

ROOT = Path(__file__).resolve().parents[1]
FACETS = {
    'methods': ('Methods', 'by-method.md'),
    'application_domains': ('Application domains', 'by-application.md'),
}
CSL_TYPES = {'journal': 'article-journal', 'conference': 'paper-conference',
             'preprint': 'article', 'software': 'software'}
# Restrict pointers to the sources of the paper itself. Related studies and
# guide-specific analyses remain accessible via the complete evidence file.
PRIMARY_KINDS = {'documented method', 'reported result', 'reported simulation', 'theory',
                 'paper result', 'model interpretation', 'mathematical result', 'saved response'}


def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n'


def slug(text):
    return re.sub('[^a-z0-9 -]', '', text.lower()).replace(' ', '-')


def validate(records, topics):
    main = {t['id'] for t in topics if t['group'] == 'Research areas'}
    allowed = main | {t['id'] for t in topics if t['group'] == 'Current research'}
    seen = {}
    for r in records:
        key = r['id']
        for field in ('research_areas', 'methods', 'research_problems', 'application_domains', 'topics'):
            values = r[field]
            if (not isinstance(values, list) or not values or
                    not all(isinstance(v, str) and v.strip() == v and v for v in values) or
                    len(values) != len({v.casefold() for v in values})):
                raise ValueError(f'Check labels for {key} in {field}')
        if (r['primary_research_area'] not in main or r['research_areas'][0] != r['primary_research_area']
                or set(r['research_areas']) - allowed or not r['note']['citation_focus'].strip()):
            raise ValueError('Check area assignments and citation focus for ' + key)
        for field in FACETS:
            for value in r[field]:
                if not re.fullmatch('[A-Za-z0-9]+(?:[ -][A-Za-z0-9]+)*', value):
                    raise ValueError('Use a readable tag with a stable anchor: ' + value)
                if seen.setdefault((field, slug(value)), value) != value:
                    raise ValueError('Conflicting tag names: ' + value)
        doi = preferred_doi(r)
        if not re.fullmatch(r'10\.\d{4,9}/\S+', doi):
            raise ValueError('Missing DOI for ' + key)
        if seen.setdefault(('DOI', doi.lower()), key) != key:
            raise ValueError('Duplicate publication DOI: ' + doi)
        if r.get('arxiv') and seen.setdefault(('arXiv', r['arxiv']), key) != key:
            raise ValueError('Merge versions for arXiv ' + r['arxiv'])


def preferred_doi(r):
    return r['arxiv_doi'] if r['status'] == 'preprint' else r['doi']


def csl(r):
    item = {
        'id': r['citekey'], 'citation-key': r['citekey'], 'type': CSL_TYPES[r['status']],
        'title': r['title'], 'author': [{k: a[k] for k in ('given', 'family')} for a in r['authors']],
        'issued': {'date-parts': [[r['year']]]}, 'DOI': preferred_doi(r), 'URL': r['links']['paper'],
        'keyword': ', '.join(dict.fromkeys(s.lower() for field in
                        ('topics','methods','research_problems','application_domains') for s in r[field])),
    }
    if r['status'] in ('journal', 'conference'):
        item['container-title'] = r['venue']
        for source, target in (('volume','volume'), ('issue','issue'), ('page','page'),
                               ('article-number','page'), ('publication_stage','note')):
            if r.get(source):
                item[target] = r[source]
    elif r['status'] == 'software':
        item.update(publisher=r['venue'], version=r['version'])
    else:
        item.update(genre='Preprint', publisher=r['venue'])
        if r.get('arxiv'):
            item.update(archive='arXiv', archive_location=r['arxiv'], version=r['note']['paper_version'])
    return item


def facet_links(r, field, link=True):
    return ' · '.join(f'[{name}](../{FACETS[field][1]}#{slug(name)})' if link else name
                      for name in r[field])


def guide_text(r, body, names, main):
    """Only the keyword section and citation navigation are generated."""
    visible_areas = list(r['research_areas'])
    if r['primary_research_area'] == 'vision-and-language':
        visible_areas = [key for key in visible_areas if key not in {'vision-language-models','visual-reasoning'}]
    def area_link(k):
        label = re.sub(r'\bAI\b', 'Artificial Intelligence (AI)', names[k])
        return f'[{label}](../../research/{k}.md)'
    area_links = ' · '.join(map(area_link, visible_areas))
    lines = [r['note']['citation_focus'], '', '| Search by | Terms for this work |', '| --- | --- |',
             '| Research areas | ' + area_links + ' |',
             '| Methods | ' + facet_links(r, 'methods', main) + ' |',
             '| Research problems | ' + ' · '.join(r['research_problems']) + ' |',
             '| Applications | ' + facet_links(r, 'application_domains', main) + ' |']
    displayed = ' '.join(names[k] for k in r['research_areas']) + ' ' + ' '.join(
        tag for field in ('methods','research_problems','application_domains') for tag in r[field])
    extra = [k for k in r['topics'] if k.casefold() not in displayed.casefold()]
    if extra:
        lines.append('| Related terms | ' + ' · '.join(extra) + ' |')
    before, rest = body.split('### Keywords\n')
    _, after = rest.split('\n## Historical Context\n')
    before = re.sub(r'\[BibTeX\]\(cite.bib\)(?: · \[Citation data\]\(cite.json\))?',
                    '[BibTeX](cite.bib) · [Citation data](cite.json)', before, count=1)
    marker = '[Citation data](cite.json)'
    before = re.sub(re.escape(marker) + r'(?: · \[(?:Article PDF|Page text|Source PDF)\]\([^)]+\))*',
                    lambda _: marker + fulltext.links(r.get('full_text')), before, count=1)
    if marker not in before:
        raise ValueError('Check citation links in ' + r['id'])
    if '## Historical Context' in after:
        raise ValueError('Duplicate heading in ' + r['id'])
    return before + '### Keywords\n\n' + '\n'.join(lines) + '\n\n## Historical Context\n' + after


def facet_page(records, field, title, introduction):
    groups = defaultdict(list)
    for r in records:
        for name in r[field]:
            groups[name].append(r)
    tags = sorted(groups, key=str.casefold)
    nav = ' · '.join(f'[{t}](#{slug(t)})' for t in tags)
    blocks = ['# ' + title, introduction, nav]
    for tag in tags:
        rows = []
        for r in groups[tag]:
            f = r['id'] + '/'
            rows.append(f'* [{r["title"]}]({f}README.md) ({r["year"]}) · '
                        f'[Method]({f}README.md#methodology) · [When to cite]({f}README.md#when-to-cite) · '
                        f'[BibTeX]({f}cite.bib)')
        blocks.extend(['## ' + tag, '\n'.join(rows)])
    blocks += ['[By research area](README.md) · [By method](by-method.md) · '
               '[By application](by-application.md) · [By year](by-year.md) · '
               '[Literature reviews](../resources/literature-review.md) · [Research home](../README.md)']
    return '\n\n'.join(blocks) + '\n'


def review_entry(r, names, body, folder):
    """One record per research work. Resolve all repository paths from the root."""
    note = r['note']
    path = note['path']
    cite = body.split('### When to Cite\n')[1].split('\n### BibTeX')[0].strip()
    evidence = yaml.safe_load((folder / 'evidence.yml').read_text())['claims']
    pointers = [{k: c[k] for k in ('id','kind','statement','source','version','locator','scope')}
                for c in evidence if c['kind'] in PRIMARY_KINDS]
    if (not pointers or len({c['id'] for c in pointers}) != len(pointers)
            or any(not v.strip() for c in pointers for v in c.values())):
        raise ValueError('Check the evidence for ' + r['id'])
    result = {k: r[k] for k in ('id','citekey','title','authors','status','submission_status',
              'venue','year','publication_stage','online_date','volume','issue','page','article-number')
              if k in r}
    result.update(doi=preferred_doi(r), source=r['links']['paper'])
    result['full_text'] = r.get('full_text')
    for event in yaml.safe_load((folder/'history.yml').read_text())['events']:
        if event['type'] == 'online':
            result['online_date'] = str(event['date'])
        if event['type'] in {'issue', 'scheduled-issue'}:
            result['issue_date' if r['status']=='journal' else 'proceedings_date'] = str(event['date'])
    if r.get('arxiv'):
        result['arxiv'] = {'id': r['arxiv'], 'doi': r['arxiv_doi'],
                           'versions': r['versions'], 'url': r['links']['preprint']}
    result.update(primary_research_area=names[r['primary_research_area']],
                  research_areas=[names[k] for k in r['research_areas']],
                  methods=r['methods'], research_problems=r['research_problems'],
                  application_domains=r['application_domains'], keywords=r['topics'],
                  search_aliases=r.get('search_aliases', []), question=note['question'],
                  citation_focus=note['citation_focus'], guide_summary=note['summary'],
                  when_to_cite=re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', cite),
                  primary_evidence=pointers,
                  files={'guide':path, 'citation_guidance':path+'#when-to-cite',
                         **{k:'publications/'+r['id']+'/'+v for k,v in (
                             ('evidence','evidence.yml'), ('history','history.yml'),
                             ('bibtex','cite.bib'), ('csl_json','cite.json'))}})
    return result


def examples(record, folder):
    """Index saved inputs by their recorded identifiers, separately from paper claims."""
    config = record.get('example_archive')
    if not config:
        return []
    source = folder / config['file']
    if (not source.is_file() or not source.resolve().is_relative_to((folder / 'example').resolve())
            or source.resolve() != source):
        raise ValueError('Check example archive for ' + record['id'])
    if 'column' in config:
        with source.open(encoding='utf8', newline='') as file:
            ids = [r[config['column']] for r in csv.DictReader(file)]
    else:
        ids = [config['id']]
    if not ids or len(set(ids)) != len(ids) or not all(re.fullmatch('[a-z0-9]+', i) for i in ids):
        raise ValueError('Check example identifiers for ' + record['id'])
    return [dict(id=i, kind=config['kind'], source=source.relative_to(ROOT).as_posix(),
                 locator=config['column'] + '=' + i if 'column' in config else config['kind'] + ' ' + i)
            for i in ids]


def exports(papers, extras, topics, citation, featured):
    files = {}
    names = {t['id']:t['title'] for t in topics}
    fulltext.verify(papers, preferred_doi)
    files[ROOT/'fulltext/README.md'] = fulltext.index(papers, preferred_doi)
    review = []
    questions = {item["id"]: item["question"] for item in featured}
    for r in papers + extras:
        folder = ROOT / 'publications' / r['id']
        md = folder / 'index.md'
        body = md.read_text(encoding='utf-8')
        if body != (folder/'README.md').read_text(encoding='utf-8'):
            raise ValueError('Reconcile the guide and README before rebuilding ' + r['id'])
        updated = guide_text(r, body, names, r in papers)
        files[md] = files[folder/'README.md'] = updated
        files[folder/'cite.json'] = encode([csl(r)])
        if r in papers:
            entry = review_entry(r, names, updated, folder)
            if r['id'] in questions:
                entry['featured_question'] = questions[r['id']]
            entry['archived_examples'] = examples(r, folder)
            review.append(entry)
    base = ROOT / 'publications'
    files[base/'literature.json'] = encode(review)
    files[base/'papers.csl.json'] = encode(list(map(csl, papers)))
    files[base/'papers.bib'] = '\n'.join(map(citation, papers))
    files[base/'by-method.md'] = facet_page(papers, 'methods', 'Publications by method',
        'A paper can use several methods. The method link explains the role of each technique, including its use as a benchmark.')
    files[base/'by-application.md'] = facet_page(papers, 'application_domains', 'Publications by application domain',
        'Choose an application to find studies of the same system using different methods. Each paper appears under every relevant application.')
    return files
