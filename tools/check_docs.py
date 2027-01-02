"""Check maintained documentation; report frozen historical references separately.

Run from any directory. Python standard library only. HTTP links are collected,
not fetched: network availability and release-asset identity are separate checks.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import html
import hashlib
import json
import posixpath
import re
import subprocess
import unicodedata


def maintained(name):
    lower = name.lower()
    if '/originals/' in lower or lower.startswith((
        'archive/', 'research/archive/', 'docs/project-history/',
        'third_party_notices/', 'zuna/run_', 'zuna/engineering/',
    )):
        return False
    if any(part in lower for part in (
        '/releases/', '/alpha-', '/package/', '/third_party_notices/',
        '/notices/', '/firmware/', '/licenses/', '/upstream/', '/third_party/',
    )):
        return False
    if lower.startswith(('research/studies/optoping-rung0/',
                         'research/studies/reports/', 'research/studies/contact-pilot/')):
        return name.count('/') == 3 and (name.endswith('/README.md') or
                                        name.endswith('/PROVENANCE_CORRECTION_2026_12_06.md'))
    return True


def lines_outside_fences(text):
    fence = None
    length = 0
    for number, line in enumerate(text.splitlines(), 1):
        match = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if match:
            marker = match[1]
            if fence is None:
                fence, length = marker[0], len(marker)
            elif marker[0] == fence and len(marker) >= length:
                fence = None
            continue
        if fence is None:
            yield number, line


def slug(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', html.unescape(text))
    text = re.sub(r'<[^>]+>', '', text)
    return ''.join(c for c in text.lower()
                   if c in ' -_' or unicodedata.category(c)[0] in 'LMN').replace(' ', '-')


def links(text):
    patterns = [
        r'(?:!?\[[^\n]*?\])\(\s*(<[^>]+>|(?:\\.|[^()\s]|\([^()]*\))+)(?:\s+["\'][^)]*["\'])?\s*\)',
        r'(?:href|src)\s*=\s*["\']([^"\']+)["\']',
        r'^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)',
        r'<(https?://[^<>\s]+)>',
    ]
    for number, line in lines_outside_fences(text):
        for pattern in patterns:
            for match in re.finditer(pattern, line, re.I):
                yield number, html.unescape(match[1].strip('<>')).strip()


def audit(root):
    output = subprocess.check_output([
        'git', '-C', str(root), 'ls-files', '--cached', '--others', '--exclude-standard', '-z'
    ])
    names = sorted(set(output.decode('utf-8').strip('\0').split('\0')) - {''})
    files = {n: root/n for n in names if (root/n).is_file()}
    directories = {'.'}
    for name in files:
        parent = posixpath.dirname(name)
        while parent:
            directories.add(parent)
            parent = posixpath.dirname(parent)

    @lru_cache(None)
    def anchors(name):
        text = files[name].read_text(encoding='utf-8-sig', errors='replace')
        found = set(re.findall(r'(?:id|name)=["\']([^"\']+)', text, re.I))
        seen = Counter()
        previous = None
        for _, line in lines_outside_fences(text):
            match = re.match(r'^\s{0,3}#{1,6}\s+(.+?)\s*#*$', line)
            heading = match[1] if match else None
            if heading is None and previous and re.match(r'^\s{0,3}(?:=+|-+)\s*$', line):
                heading = previous.strip()
            if heading is not None:
                key = slug(heading)
                suffix = seen[key]
                while (key if not suffix else f'{key}-{suffix}') in found:
                    suffix += 1
                found.add(key if not suffix else f'{key}-{suffix}')
                seen[key] = suffix + 1
            previous = line
        return found

    counts = Counter()
    errors, historical, external = [], [], {}
    for name, file in files.items():
        if file.suffix.lower() not in ('.md', '.html'):
            continue
        group = 'maintained' if maintained(name) else 'historical'
        counts[group + '_documents'] += 1
        for number, url in links(file.read_text(encoding='utf-8-sig', errors='replace')):
            try:
                parts = urlsplit(url)
            except ValueError:
                errors.append({'source': name, 'line': number, 'url': url, 'type': 'invalid_url'})
                continue
            if parts.scheme or url.startswith('//'):
                if group == 'maintained' and parts.scheme in ('http', 'https'):
                    external.setdefault(url, []).append(name)
                continue
            counts[group + '_relative_links'] += 1
            path = unquote(parts.path).replace('\\ ', ' ')
            target = (posixpath.normpath(path.lstrip('/') if path.startswith('/') else
                      posixpath.join(posixpath.dirname(name), path))) if path else name
            issue = None
            if target not in files and target not in directories:
                issue = 'missing_target'
            elif parts.fragment and target.lower().endswith(('.md', '.html')):
                counts[group + '_heading_links'] += 1
                if unquote(parts.fragment) not in anchors(target):
                    issue = 'missing_heading'
            if issue:
                record = {'source': name, 'line': number, 'url': url, 'target': target, 'type': issue}
                (errors if group == 'maintained' else historical).append(record)

    blocked_prefixes = (
        'research/theory/v3/', 'research/studies/model-checks/',
        'research/studies/evidence-review-2026-11-08/',
        'aul_extension/', 'praycg_aul_private/',
    )
    for name in files:
        if name.lower().startswith(blocked_prefixes) or any(
                part.lower() in {'praycg_aul_private', 'aul_extension'} for part in Path(name).parts):
            errors.append({'source': name, 'type': 'excluded_path'})

    catalog = json.loads((root/'docs/release-history/current-releases.json').read_text(encoding='utf-8'))
    for name, required in catalog['required_text'].items():
        text = (root/name).read_text(encoding='utf-8')
        for value in required:
            if value not in text:
                errors.append({'source': name, 'type': 'release_reference', 'expected': value})
    papers = json.loads((root / 'research/publications/CATALOG.json').read_text(encoding='utf8'))
    index = (root / 'research/publications/README.md').read_text(encoding='utf8')
    coverage = (root / 'research/reproducibility/README.md').read_text(encoding='utf8')
    if len(set(p['family'] for p in papers['papers'])) != len(papers['papers']):
        errors.append({'type': 'duplicate_paper'})
    if set(p['tag'] for p in papers['papers']) != set(catalog['research_tags']):
        errors.append({'type': 'paper_edition_mismatch'})
    for p in papers['papers']:
        if (p['pdf']['browser_download_url'] not in coverage or not p['materials'].strip()
                or p['release'] not in index or not p['source'].strip()):
            errors.append({'type': 'paper_coverage', 'source': p['family']})
        for asset in [p['pdf'], *p['supplements']]:
            if asset['browser_download_url'] not in index or not re.fullmatch(r'sha256:[0-9a-f]{64}', asset['digest']):
                errors.append({'type': 'paper_reference', 'source': asset['name']})
    if 'reading_edition' in papers:
        edition = papers['reading_edition']
        if edition['tag'] not in catalog['research_tags'] or edition['bundle']['browser_download_url'] not in index:
            errors.append({'type': 'reading_edition'})
        for p in papers.get('theory_and_commentary', []):
            if (p['pdf']['browser_download_url'] not in index or p['tag'] != edition['tag']
                    or not re.fullmatch(r'sha256:[0-9a-f]{64}', p['pdf']['digest'])):
                errors.append({'type': 'theory_reference', 'source': p['pdf']['name']})
    collection = (root / 'CITATION.cff').read_text(encoding='utf8')
    if catalog['latest_tag'] not in collection or catalog['software_repository'] not in (root / 'README.md').read_text(encoding='utf8'):
        errors.append({'type': 'research_identity_or_software_link'})
    cff = (root / catalog['historical_workbench_citation']).read_text(encoding='utf8')
    version = catalog['workbench_tag'].split('_A')[-1]
    if (catalog['workbench_tag'] not in cff or 'version: "' + version + '"' not in cff
            or 'date-released: ' + catalog['released'] not in cff):
        errors.append({'type': 'software_citation'})
    for name in ('workbench/README.md', 'workbench/docs/installation.md',
                 'workbench/docs/workflow.md', 'workbench/docs/benchmarks.md'):
        body = (root / name).read_text(encoding='utf8')
        if 'Protocol Atlas' not in body or re.search(r'(?i)(open|choose|click) (?:the )?\*{0,2}neuroscience benchmarks', body):
            errors.append({'type': 'atlas_navigation', 'source': name})
    data = json.loads((root / 'data/CATALOG.json').read_text(encoding='utf8'))
    entries = set()
    if data['schema'] != 'PRAYCG_DATA_CATALOG_1.0' or len(data['studies']) > 500:
        errors.append({'type': 'data_catalog'})
    for d in data['studies']:
        path = d['path']
        key = (d['id'], d['version'])
        if key in entries or not re.fullmatch(r'[A-Za-z0-9_-]+/STUDY\.json', path):
            errors.append({'type': 'data_identity'})
            continue
        entries.add(key)
        blob = (root / 'data' / path).read_bytes()
        record = json.loads(blob)
        if hashlib.sha256(blob).hexdigest() != d['sha256'] or any(record[k] != d[k] for k in ('id', 'version', 'status')):
            errors.append({'type': 'data_record', 'source': path})
    return {'counts': dict(counts), 'errors': errors,
            'historical_reference_issues': historical, 'external_urls': external}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--report', type=Path, help='Optional JSON report outside preserved source documents')
    args = parser.parse_args()
    result = audit(args.root.resolve())
    if args.report:
        args.report.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'counts': result['counts'], 'errors': len(result['errors']),
                      'historical_reference_issues': len(result['historical_reference_issues']),
                      'external_urls_not_fetched': len(result['external_urls'])}, indent=2))
    for error in result['errors']:
        print(json.dumps(error))
    return bool(result['errors'])


if __name__ == '__main__':
    raise SystemExit(main())
