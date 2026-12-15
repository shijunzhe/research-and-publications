"""Search generated literature records and export matching citations using Python 3."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote

BASE = Path(__file__).resolve().parents[1] / 'publications'
FIELDS = ('id', 'citekey', 'title', 'authors', 'venue', 'year', 'online_date', 'doi', 'arxiv', 'source',
          'research_areas', 'methods', 'research_problems', 'application_domains', 'keywords',
          'search_aliases', 'question', 'featured_question', 'citation_focus', 'guide_summary', 'when_to_cite')
CLAIM_FIELDS = ('statement', 'scope', 'locator', 'version')
# Keep the vocabulary small so that units, surnames and identifiers retain their spelling.
PLURALS = {word + 's': word for word in (
    'error', 'image', 'object', 'symbol', 'count', 'record', 'model', 'location', 'answer',
    'prediction', 'vehicle', 'forecast', 'sensor', 'cell', 'result', 'drawing', 'filter',
    'target', 'document', 'response', 'decision', 'classifier', 'estimate', 'method', 'task')}
PLURALS.update({'batteries': 'battery', 'misses': 'miss', 'classes': 'class'})
QUESTION_WORDS = 'how why when where what do does can is are the a an in on at of to for with'.split()


# The offline reader imports these expressions from the same source.
# A qualifier binds to the adjacent number. A bare number also finds a value with a unit.
NUMBER = r'\d+(?:\.\d+)*'
TOKEN = r'[^\W_]+(?:\.\d+)*'
QUALIFIERS = (
    r'\b(?:table|figure|page|section|equation|proposition|theorem|image)\s+\(?' + NUMBER + r'[a-z]?\b',
    r'\b(?:gpt|gemini|claude(?:\s+sonnet)?)\s*[- ]\s*' + NUMBER + r'\b',
    r'\b' + NUMBER + r'\s*(?:%|(?:percentage points?|px|km|kw|kwh|wh|mw|mph|minutes?|hours?|seconds?|cycles?|ms|kg|mm|cm|hz|mah|ah)\b)',
    r'(?<!\w)[+\-−]' + NUMBER + r'%?',
)
LOCATOR = r'\b(?:table|figure|page|section|equation|proposition|theorem)\s+\(?\d'
NORMALIZE = ((r'\bimage\s+pixels?\b', 'pixels'), (r'\bpercent\b', '%'),
             (r'\bpixels?\b', 'px'), (r'−', '-'), (r'(?<=\d)\s*%', ' %'),
             (r'(?<=\d)(?=px\b|km\b|kw\b|kwh\b|wh\b|mw\b|mph\b|ms\b|kg\b|mm\b|cm\b|hz\b|mah\b|ah\b)', ' '))


def words(text):
    text = text.casefold()
    for pattern, replacement in NORMALIZE:
        text = re.sub(pattern, replacement, text)
    terms = set(re.findall(TOKEN, text))
    for pattern in QUALIFIERS:
        for phrase in re.findall(pattern, text):
            terms.add('@' + re.sub(r'[\s(]', '', phrase))
    return terms


def values(x):
    if isinstance(x, dict):
        return values(list(x.values()))
    if isinstance(x, list):
        return ' '.join(map(values, x))
    return str(x)


def identifiers(row):
    """Accept only identifiers and revisions actually listed for this work."""
    old = row.get('arxiv') or {}
    keys = {row['doi'], row['citekey'], row['title'], row['id'], row['question']}
    if row.get('featured_question'):
        keys.add(row['featured_question'])
    keys.update(a['orcid'] for a in row['authors'] if a.get('orcid'))
    if old:
        keys.update([old['doi'], old['id']])
        keys.update(old['id'] + v for v in old['versions'])
    return {k.casefold() for k in keys}


def query_key(text):
    value = unquote(text).strip().casefold()
    if value.startswith(('https://', 'http://')):
        value = re.split('[?#]', value, maxsplit=1)[0]
    value = re.sub(r'^https?://(?:(?:dx\.)?doi\.org/|orcid\.org/|arxiv\.org/(?:abs|pdf|html)/)', '', value)
    value = re.sub(r'^(?:doi|arxiv|orcid):\s*', '', value)
    return value.rstrip('/').removesuffix('.pdf')


def claim_text(entry):
    return ' | '.join(entry[k] for k in CLAIM_FIELDS)


def searchable(row):
    return ' | '.join([values(row.get(k, '')) for k in FIELDS] +
                      [claim_text(c) for c in row['primary_evidence']] +
                      [ex['kind'] + ' ' + ex['id'] for ex in row['archived_examples']])


def simplified(terms):
    return {PLURALS.get(w, w) for w in terms if w not in QUESTION_WORDS}


def page_hits(row, terms):
    info = row.get('full_text') or {}
    if not info.get('text'):
        return
    path = BASE.parent / 'fulltext' / row['id'] / 'article.jsonl'
    if (path.resolve() != path or not path.is_relative_to(BASE.parent / 'fulltext')
            or info['text'] != path.relative_to(BASE.parent).as_posix()):
        raise ValueError('Check article path')
    with path.open(encoding='utf8') as pages:
        for line in pages:
            item = json.loads(line)
            text = item['text'].replace('\u00ad', '')
            joined = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '', text)
            if terms <= (words(joined) | words(text)):
                yield {'page': item['page'], 'pdf': info['pdf'] + '#page=' + str(item['page'])}


def search(query, status=None, method=None, application=None, full_text=False, evidence=False, examples=False):
    decoded = unquote(query)
    terms = words(decoded)
    locator = re.search(LOCATOR, decoded.casefold())
    key = query_key(query)
    reduced = simplified(terms)
    exact, matches, alternatives = [], [], []
    for row in json.loads((BASE/'literature.json').read_text(encoding='utf8')):
        if status and row['status'] != status:
            continue
        if method and not any(words(method) <= words(m) for m in row['methods']):
            continue
        if application and not any(words(application) <= words(m) for m in row['application_domains']):
            continue
        if full_text:
            pages = list(page_hits(row, terms))
            if pages:
                matches.append(dict(row, matching_pages=pages))
        elif examples:
            selected = [e for e in row['archived_examples'] if terms <= words(e['kind'] + ' ' + e['id'])]
            if selected:
                matches.append(dict(row, matching_examples=selected))
        elif evidence or (locator and key not in identifiers(row)):
            hits = [c['id'] for c in row['primary_evidence'] if terms <= words(claim_text(c))]
            if hits:
                matches.append(dict(row, matching_evidence=hits))
        elif key in identifiers(row):
            exact.append(row)
        else:
            selected = [e for e in row['archived_examples'] if e['id'] in terms]
            if selected:
                row = dict(row, matching_examples=selected)
            text = words(searchable(row))
            if terms <= text:
                matches.append(row)
            elif reduced and reduced <= simplified(text):
                alternatives.append(row)
    yield from (exact or matches or alternatives)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('query', nargs='*', help='Search by title, identifier, author or research question')
    ap.add_argument('--status', choices=['journal', 'conference', 'preprint'])
    ap.add_argument('--method', help='Require these words in one method tag')
    ap.add_argument('--application', help='Require these words in one application tag')
    ap.add_argument('--format', choices=['json', 'bibtex', 'csl'], default='json')
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument('--evidence', action='store_true', help='Match all words in a single primary evidence entry')
    mode.add_argument('--examples', action='store_true', help='Find an archived drawing or image by its identifier')
    mode.add_argument('--text', action='store_true', help='Search the text of one page at a time')
    args = ap.parse_args()
    if args.examples and not words(' '.join(args.query)):
        ap.error('Enter an archived example identifier or type')
    if args.text and not words(' '.join(args.query)):
        ap.error('Enter words to find on the same page')
    if args.evidence and not words(' '.join(args.query)):
        ap.error('Enter words to find in the same primary evidence entry')
    matches = list(search(' '.join(args.query), args.status, args.method, args.application, args.text, args.evidence, args.examples))
    keys = {r['citekey'] for r in matches}
    if args.format == 'bibtex':
        entries = (BASE/'papers.bib').read_text(encoding='utf8').strip().split('\n\n')
        print('\n\n'.join(e for e in entries if e.split('{', 1)[1].split(',', 1)[0] in keys))
    else:
        if args.format == 'csl':
            entries = json.loads((BASE/'papers.csl.json').read_text(encoding='utf8'))
            matches = [r for r in entries if r['id'] in keys]
        print(json.dumps(matches, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
