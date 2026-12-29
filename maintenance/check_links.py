#!/usr/bin/env python3
"""Check that the files each skill points to are really there.

  python3 -I maintenance/check_links.py            check library/ (exit 1 if something is missing)
  python3 -I maintenance/check_links.py DIR        check another folder of skills, for example
                                                   ~/.claude/skills after an install

It looks at Markdown links, ${CLAUDE_SKILL_DIR}/... and ${SEO_DIR}/... paths, scripts named in
inline code or commands, and `agents/x.md` or `skills/x/SKILL.md` named in inline code. It also checks profiles/requires.tsv: a skill that loads files from another skill's
folder must list it there, so the installers bring it along. Paths that are only examples are
listed, with the reason, in maintenance/link-exceptions.tsv.
"""
import os
import re
import sys
from fnmatch import fnmatch
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
SCRIPT = r'[A-Za-z0-9_][A-Za-z0-9_./-]*\.(?:py|sh|ps1|js|cjs|mjs|ts)'


def rows(path):
    with open(path, encoding='utf-8') as f:
        return [x.rstrip('\n').split('\t') for x in f if x.strip() and not x.startswith('#')]


def targets(text):
    """Yield (kind, path) for everything in a Markdown file that names a bundled file."""
    for m in re.finditer(r'\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)', text):
        path = m[1].split('#')[0].split('?')[0]
        if path and not re.match(r'[a-z][a-z0-9+.-]*:|/|~|#', path, re.I) and not re.search(r'[<{*$|]|\.\.\.', path):
            yield 'link', unquote(path)
    for m in re.finditer(r'\$\{CLAUDE_SKILL_DIR\}[/\\]([^\s"\'`)\],;:|<>*{}$]+)', text):
        yield 'dir', m[1].replace('\\', '/').split('#')[0].rstrip('.')
    for m in re.finditer(r'\$\{SEO_DIR\}/([^\s"\'`)\],;:|<>*{}$]+)', text):  # the seo skill's worker briefs
        yield 'seo', m[1].split('#')[0].rstrip('.')
    for m in re.finditer(r'`(agents/[\w-]+\.md|(?:\.\./|skills/)[\w-]+/SKILL\.md)`', text):
        yield 'dir', m[1]
    for m in re.finditer(r'(?:`|python3? |node |bash |uv run |sh )(?:\./)?(scripts/%s)' % SCRIPT, text):
        yield 'script', m[1]


def check(lib):
    names = {d for d in os.listdir(lib) if os.path.isfile(os.path.join(lib, d, 'SKILL.md'))}
    needs, mentions = {}, {}
    for row in rows(os.path.join(ROOT, 'profiles', 'requires.tsv')):
        skill, required, linked = (row + ['', ''])[:3]
        needs[skill] = set(filter(None, required.split(',')))
        mentions[skill] = set(filter(None, linked.split(',')))
    skip = rows(os.path.join(HERE, 'link-exceptions.tsv'))
    used, missing, undeclared, stale = set(), set(), set(), []
    in_repo = os.path.samefile(lib, os.path.join(ROOT, 'library'))
    for skill in sorted(names):
        base = os.path.join(lib, skill)
        for folder, dirs, files in os.walk(base):
            dirs[:] = sorted(d for d in dirs if d not in ('node_modules', '__pycache__'))
            for name in sorted(files):
                if not name.endswith('.md'):
                    continue
                full = os.path.join(folder, name)
                rel = os.path.relpath(full, lib).replace(os.sep, '/')
                text = open(full, encoding='utf-8', errors='replace').read()
                for kind, path in targets(text):
                    hit = next((i for i, r in enumerate(skip) if fnmatch(rel, r[0]) and fnmatch(path, r[1])), None)
                    if hit is not None:
                        used.add(hit)
                        continue
                    # a script may be named from the skill's folder or from the file's own folder
                    starts = [folder] if kind == 'link' else [base] if kind == 'dir' else [os.path.join(lib, 'seo')] if kind == 'seo' \
                        else [base, folder, os.path.dirname(folder)]
                    found = next((p for p in (os.path.normpath(os.path.join(s, path)) for s in starts) if os.path.exists(p)), None)
                    owner = os.path.relpath(found or os.path.normpath(os.path.join(starts[0], path)), lib).split(os.sep)[0]
                    if not found:
                        # after an install, a skill that is only linked for further reading may be absent
                        if in_repo or owner in names or not (owner in mentions.get(skill, ()) or path.endswith('/SKILL.md')):
                            missing.add((rel, path))
                        continue
                    if owner != skill and owner in names and not path.endswith('SKILL.md') and \
                            owner not in needs.get(skill, set()) | mentions.get(skill, set()):
                        undeclared.add((skill, owner, rel))
                if '{baseDir}' in text:
                    missing.add((rel, '{baseDir} (Claude Code does not fill this in; use ${CLAUDE_SKILL_DIR})'))
                if '${CLAUDE_PLUGIN_ROOT}' in text:
                    hit = next((i for i, r in enumerate(skip) if fnmatch(rel, r[0]) and r[1] == '${CLAUDE_PLUGIN_ROOT}'), None)
                    if hit is None:
                        missing.add((rel, '${CLAUDE_PLUGIN_ROOT} (only set for plugins)'))
                    else:
                        used.add(hit)
    if in_repo:
        # skills that are downloaded at install time aren't in library/, so their exceptions are unused here
        stale = [r for i, r in enumerate(skip) if i not in used and ('*' in r[0].split('/')[0] or r[0].split('/')[0] in names)]
        for skill, required in needs.items():
            for name in {skill} | required | mentions[skill]:
                if name not in names:
                    missing.add(('profiles/requires.tsv', name))
    else:
        for skill in names & set(needs):
            for name in needs[skill] - names:
                missing.add((skill, f'needs the {name} skill, which is not installed'))
    for rel, path in sorted(missing):
        print(f'MISSING     {rel}: {path}')
    for skill, owner, rel in sorted(undeclared):
        print(f'UNDECLARED  {skill} uses files of {owner} ({rel}): add it to profiles/requires.tsv')
    for r in stale:
        print(f'UNUSED      exception {r[0]} {r[1]}: remove it')
    print(f'{len(names)} skills checked, {len(missing)} missing, {len(undeclared)} undeclared')
    return 1 if missing or undeclared or stale else 0


if __name__ == '__main__':
    sys.exit(check(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'library'))))
