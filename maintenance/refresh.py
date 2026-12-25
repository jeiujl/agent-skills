#!/usr/bin/env python3
"""Bring the lists up to date with library/. Run it after repair.py or any hand edit.

  python3 -I maintenance/refresh.py

It sets "needs" (from maintenance/needs.tsv) and "scripts" (from the files) in catalog.json,
then updates the rows and counts in CATALOG.md, the counts in NOTICE.md and README.md, and the
script counts in docs/security-review.md. index.tsv says which skills there are; adding a skill
is still a row in index.tsv and an entry in catalog.json. Descriptions are never changed here.
"""
import collections
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SCRIPT = re.compile(r'\.(sh|bash|zsh|py|js|mjs|cjs|ts|ps1|bat|cmd|rb|go)$', re.I)
problems = []


def read(name):
    with open(os.path.join(ROOT, name), encoding='utf-8', newline='') as f:
        return f.read()


def write(name, text):
    if read(name) != text:
        with open(os.path.join(ROOT, name), 'w', encoding='utf-8', newline='') as f:
            f.write(text)
        print('updated', name)


def swap(text, pattern, new, where):
    out, n = re.subn(pattern, new, text)
    if n == 0:
        problems.append(f'{where}: nothing matches {pattern}')
    return out


def script_count(name):
    def is_script(path):
        if '.' in os.path.basename(path):
            return bool(SCRIPT.search(path))
        with open(path, 'rb') as f:
            return f.read(2) == b'#!'  # a script without an extension
    return sum(is_script(os.path.join(folder, f)) for folder, _, files in os.walk(os.path.join(ROOT, 'library', name)) for f in files)


def catalog_row(x):
    star = '★ ' if x['core'] else ''
    source = f"[{x['source']}](https://github.com/{x['source']})" if '/' in x['source'] and ' ' not in x['source'] else x['source']
    if x['kind'] == 'remote':
        source += ' · from source'
    return f"| {star}`{x['name']}` | {x['desc']} | {source} | {x['needs']} |"


def main():
    index = [x.split('\t') for x in read('index.tsv').splitlines()[1:]]
    catalog = json.loads(read('catalog.json'))
    core = {x.strip() for x in read('profiles/core.txt').splitlines() if x.strip() and not x.startswith('#')}
    needs = dict(x.split('\t') for x in read('maintenance/needs.tsv').splitlines() if x and not x.startswith('#'))
    if sorted(x[0] for x in index) != sorted(x['name'] for x in catalog):
        problems.append('index.tsv and catalog.json do not list the same skills')
    rows = {x[0]: x for x in index}
    for name in needs:
        if name not in rows:
            problems.append(f'needs.tsv: no skill called {name}')
    for x in catalog:
        row = rows.get(x['name'])
        if row and [x['kind'], x['category'], x['source'], x['commit'], x['path']] != row[1:6]:
            problems.append(f"{x['name']}: index.tsv and catalog.json differ")
        if x['name'] in needs:
            x['needs'] = needs[x['name']] if x['kind'] == 'library' else 'git (installed from source)'
        x['scripts'] = x['kind'] == 'library' and script_count(x['name']) > 0
        if x['core'] != (x['name'] in core):
            problems.append(f"{x['name']}: core in catalog.json and profiles/core.txt differ")
    write('catalog.json', json.dumps(catalog, indent=1, ensure_ascii=False) + ('\n' if read('catalog.json').endswith('\n') else ''))

    library = sum(x['kind'] == 'library' for x in catalog)
    remote = len(catalog) - library
    text = read('CATALOG.md')
    for x in catalog:
        found = re.search(rf"(?m)^\| (?:★ )?`{re.escape(x['name'])}` \|.*$", text)
        if not found:
            problems.append(f"CATALOG.md: no row for {x['name']}")
        else:
            text = text[:found.start()] + catalog_row(x) + text[found.end():]
    for category, n in collections.Counter(x['category'] for x in catalog).items():
        text = swap(text, rf'(?m)^(## .*\(`{category}`, )\d+\)', rf'\g<1>{n})', 'CATALOG.md')
    text = swap(text, r'\d+ skills in `library/`, plus \d+ installed from their source repo\. \*\*\d+\*\*',
                f'{library} skills in `library/`, plus {remote} installed from their source repo. **{len(core)}**', 'CATALOG.md')
    write('CATALOG.md', text)

    text = read('README.md')
    text = swap(text, r'\*\*\d+ agent skills\*\*', f'**{len(catalog)} agent skills**', 'README.md')
    text = swap(text, r'\*\*\d+\*\* skills are copied in `library/`\. \*\*\d+\*\* more', f'**{library}** skills are copied in `library/`. **{remote}** more', 'README.md')
    text = swap(text, r'\*\*\d+\*\* of the best are the \*\*core set\*\*', f'**{len(core)}** of the best are the **core set**', 'README.md')
    text = swap(text, r'## Why only \d+ skills', f'## Why only {len(core)} skills', 'README.md')
    text = swap(text, r'so all \d+ skills', f'so all {len(catalog)} skills', 'README.md')
    projects = {x['source'] for x in catalog if re.fullmatch(r'[\w.-]+/[\w.-]+', x['source'])}
    text = swap(text, r'come from \d+ open-source projects', f'come from {len(projects)} open-source projects', 'README.md')
    write('README.md', text)

    text = read('NOTICE.md')
    per_source = collections.Counter(x['source'] for x in catalog if x['kind'] == 'library')
    for source, n in per_source.items():
        row = re.search(rf'(?m)^\| \[{re.escape(source)}\]\([^)]*\) \| [^|]+ \| (\d+)( \([^)]*\))? \|$', text)
        if row:
            text = text[:row.start(1)] + str(n) + text[row.end(1):]
        elif '/' in source and source not in text:
            problems.append(f'NOTICE.md does not mention {source}')
    write('NOTICE.md', text)

    text = read('docs/security-review.md')
    for x in catalog:
        n = script_count(x['name']) if x['kind'] == 'library' else 0
        row = re.search(rf"(?m)^\| `{re.escape(x['name'])}` \| \d+ \| ([^|\n]*) \| [^|\n]* \|$", text)
        if row and n:
            text = text[:row.start()] + f"| `{x['name']}` | {n} | {row[1]} | {x['needs']} |" + text[row.end():]
        elif n:
            problems.append(f"docs/security-review.md: no row for {x['name']} ({n} scripts)")
        elif row:
            problems.append(f"docs/security-review.md: {x['name']} has no scripts any more")
    write('docs/security-review.md', text)

    for p in problems:
        print('PROBLEM', p)
    print(f'{len(catalog)} skills: {library} in library/, {remote} from their source, {len(core)} core')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
