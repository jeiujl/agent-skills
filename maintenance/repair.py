#!/usr/bin/env python3
"""Put back the shared files that build.py leaves behind, and fix the paths to them.

build.py copies one folder per skill. Some upstream projects keep tools that several
skills share one level higher (the plugin's own scripts/, references/, schemas/ ...),
so those skills arrived without the files they tell the agent to run. This script:

  * copies those files into one "host" skill per project, or into each skill when small
  * rewrites the paths in the instructions to where the files are now
  * leaves out maintainer-only tooling (release scripts, tests, demo media)
  * corrects mistakes in the files themselves (maintenance/patches/, one patch per file)

  python3 -I maintenance/repair.py SOURCES [LIBRARY]

SOURCES holds the checkouts (owner_repo, as fetch.sh names them) at the commits listed in
index.tsv; it stops if one is at another commit. LIBRARY defaults to ../library. It can be run
again at any time: a change that is already in place is left alone, and text or a patch that
no longer fits is reported at the end (exit 1), so an upstream rewrite can't slip through.

Skills that load files from another skill's folder are listed in profiles/requires.tsv, which
both installers read, so the host is always installed with them.
"""
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = LIB = ''
problems = []
touched = set()


# ---------------------------------------------------------------- helpers
def lib(*p):
    return os.path.join(LIB, *p)


def src(repo, *p):
    return os.path.join(SRC, repo, *p)


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and read(path) == text:
        return
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    touched.add(os.path.relpath(path, LIB))


def copy(a, b):
    """Copy one file, keeping its executable bit."""
    if not os.path.isfile(a):
        problems.append(f'missing in source: {a}')
        return
    os.makedirs(os.path.dirname(b), exist_ok=True)
    if os.path.exists(b) and open(a, 'rb').read() == open(b, 'rb').read():
        return
    shutil.copyfile(a, b)
    shutil.copymode(a, b)
    touched.add(os.path.relpath(b, LIB))


def copy_tree(a, b, keep=None, skip=None):
    if not os.path.isdir(a):
        problems.append(f'missing in source: {a}')
        return
    for root, dirs, files in os.walk(a):
        dirs[:] = sorted(d for d in dirs if d not in ('__pycache__', 'node_modules', '.git'))
        for name in sorted(files):
            rel = os.path.relpath(os.path.join(root, name), a).replace(os.sep, '/')
            if skip and re.search(skip, rel):
                continue
            if keep and not re.search(keep, rel):
                continue
            copy(os.path.join(root, name), os.path.join(b, rel))


def override(repo, theirs, digest, ours, target):
    """Install our own version of a file. If the original changed since ours was written, say so."""
    path = src(repo, *theirs.split('/'))
    if not os.path.isfile(path):
        problems.append(f'missing in source: {path}')
    elif hashlib.sha256(open(path, 'rb').read()).hexdigest() != digest:
        problems.append(f'{repo}/{theirs} changed: bring maintenance/overrides/{ours} up to date, then update its hash')
    write(lib(target), read(os.path.join(HERE, 'overrides', ours)))


def sub(path, *pairs):
    """Replace old text with new text. Each old text must be there, or already replaced."""
    full = lib(path)
    if not os.path.isfile(full):
        problems.append(f'{path}: file not found')
        return
    text = read(full)
    for old, new in pairs:
        if new and new in text and (old not in text or old in new):
            hidden = text.replace(new, '\0')
            text = hidden.replace(old, new).replace('\0', new) if old in hidden else text
        elif old in text:
            text = text.replace(old, new)
        elif new == '' or new not in text:
            problems.append(f'{path}: expected text not found: {old[:90]!r}')
    write(full, text)


def resub(path, pattern, new, done, flags=0):
    """Regex replace. `done` is a pattern that proves the change is already in place."""
    full = lib(path)
    text = read(full)
    out, n = re.subn(pattern, new, text, flags=flags)
    if n == 0 and not re.search(done, text, flags):
        problems.append(f'{path}: pattern not found: {pattern[:90]!r}')
    write(full, out)


def note(path, after, text):
    """Add a paragraph once, directly after a line that is already there."""
    full = lib(path)
    body = read(full)
    if text.strip() in body:
        return
    if after not in body:
        problems.append(f'{path}: no anchor for the note: {after[:80]!r}')
        return
    write(full, body.replace(after, after + '\n\n' + text.strip(), 1))


def heading_note(name, text):
    """Add a note under a skill's first heading (or right after its frontmatter)."""
    path = lib(name, 'SKILL.md')
    body = read(path)
    if text.strip() in body:
        return
    end = body.index('\n---', 3) + 4
    m = re.search(r'^# .+$', body[end:], re.M)
    at = end + (m.end() if m else 0)
    write(path, body[:at] + '\n\n' + text.strip() + body[at:])


def md_files(folder):
    for root, _, files in os.walk(lib(folder)):
        for name in sorted(files):
            if name.endswith('.md'):
                yield os.path.relpath(os.path.join(root, name), LIB).replace(os.sep, '/')


def index():
    with open(os.path.join(HERE, '..', 'index.tsv'), encoding='utf-8') as f:
        return [line.rstrip('\n').split('\t') for line in f][1:]


def skills_from(source):
    return sorted(row[0] for row in index() if row[3] == source and os.path.isdir(lib(row[0])))


def commit_of(skill):
    return next(row[4] for row in index() if row[0] == skill)


SKILL_DIR = '${CLAUDE_SKILL_DIR}'
DIR_NOTE = ('This skill\'s folder is `${CLAUDE_SKILL_DIR}`. If you see a variable there and not a path, your agent doesn\'t '
            'fill it in: use the full path of the folder this SKILL.md is in. Do the same for `CLAUDE_SKILL_DIR` in the '
            'reference files, where it is never filled in.')


# ---------------------------------------------------------------- claude-seo
SEO = 'AgriciDaniel_claude-seo'
SEO_TOOLS = (' The shared SEO tools are in the `seo` skill, which is installed next to this one. Before their first use, '
             'tell the user and run `"%s/scripts/claude-seo" setup` once: it installs Python packages into a folder of '
             'its own (Python 3.11 to 3.14).')
SEO_KEYS = (' The setup script asks for an account key, so the user runs it in their own terminal. Never ask for a key in chat.')
SEO_EXT = {  # extension folder -> the skill it sets up
    'ahrefs': 'seo-ahrefs', 'banana': 'seo-image-gen', 'bing-webmaster': 'seo-bing',
    'dataforseo': 'seo-dataforseo', 'firecrawl': 'seo-firecrawl', 'matomo': 'seo-matomo',
    'profound': 'seo-profound', 'seranking': 'seo-seranking', 'unlighthouse': 'seo-unlighthouse',
}


def claude_seo():
    # tools
    copy_tree(src(SEO, 'scripts'), lib('seo', 'scripts'),
              skip=r'(^|/)(release_sign|verify_release|consistency_check|portability_check)\.py$|\.sh$|(^|/)test')
    copy(src(SEO, 'schema', 'templates.json'), lib('seo', 'schema', 'templates.json'))
    copy(src(SEO, 'data', 'google-updates.json'), lib('seo', 'data', 'google-updates.json'))
    copy(src(SEO, 'requirements.txt'), lib('seo', 'requirements.txt'))
    manifest = json.loads(read(src(SEO, '.claude-plugin', 'plugin.json')))
    write(lib('seo', 'runtime-plugin.json'),
          json.dumps({'name': manifest['name'], 'version': manifest['version']}, indent=2) + '\n')

    # The installers replace a skill's folder on every update. Keep the Python environment
    # outside it, where the plugin version keeps it too.
    sub('seo/scripts/runtime.py',
        ('    return (root / ".claude-plugin" / "plugin.json").is_file() and not (root / ".git").exists()',
         '    # agent-skills: runtime-plugin.json marks the copy in this library, whose folder is\n'
         '    # replaced on every update, so its environment has to live outside it too.\n'
         '    return ((root / ".claude-plugin" / "plugin.json").is_file() or (root / "runtime-plugin.json").is_file()) '
         'and not (root / ".git").exists()'),
        ('        "portability_check.py", "consistency_check.py",\n', ''))
    # FLOW prompts live in the seo-flow skill next to this one, not in a plugin's skills/ folder.
    sub('seo/scripts/sync_flow.py',
        ('LOCK_REL = pathlib.Path("skills") / "seo-flow"', 'LOCK_REL = pathlib.Path("seo-flow")'),
        ('    return pathlib.Path(script_dir).parent\n',
         '    return pathlib.Path(script_dir).parent.parent  # the folder that holds seo/ and seo-flow/\n'),
        ('    refs = root / "skills" / "seo-flow" / "references"', '    refs = root / "seo-flow" / "references"'))
    sub('seo-flow/references/flow-prompts.lock', ('  skills/seo-flow/', '  seo-flow/'))
    sub('seo/scripts/render_page.py', ('documented in SECURITY.md.', "documented in claude-seo's SECURITY.md."))
    sub('seo/scripts/url_safety.py', ('\nin SECURITY.md.', "\nin claude-seo's SECURITY.md."))

    # worker briefs
    briefs = {f: src(SEO, 'agents', f) for f in sorted(os.listdir(src(SEO, 'agents'))) if f.endswith('.md')}
    briefs['seo-matomo.md'] = src(SEO, 'extensions', 'matomo', 'agents', 'seo-matomo.md')
    for name, path in briefs.items():
        text = read(path)
        text = text.replace('${CLAUDE_PLUGIN_ROOT}/skills/seo/', '${SEO_DIR}/')
        text = text.replace('${CLAUDE_PLUGIN_ROOT}/skills/seo-audit/', '${SEO_DIR}/../claude-seo-seo-audit/')
        text = text.replace('${CLAUDE_PLUGIN_ROOT}/skills/', '${SEO_DIR}/../')
        text = text.replace('${CLAUDE_PLUGIN_ROOT}/', '${SEO_DIR}/')
        text = text.replace('the `seo-audit` skill', 'the `claude-seo-seo-audit` skill')
        end = text.index('\n---', 3) + 4
        text = (text[:end] + '\n\n`${SEO_DIR}` below is the folder of the `seo` skill. The agent that starts you gives you '
                'its full path; put that path in every command and file name. If a file of a neighbouring skill '
                '(`${SEO_DIR}/../...`) is missing, that skill isn\'t installed: go on without it and say so.' + text[end:])
        write(lib('seo', 'agents', name), text)

    # add-on setup scripts: they enter a key and connect an MCP server
    for ext, skill in SEO_EXT.items():
        base = src(SEO, 'extensions', ext)
        for rel in ('install.sh', 'install.ps1'):  # not dataforseo/field-config.json: it switched off the server's own filter
            if os.path.isfile(os.path.join(base, rel)):
                write(lib('seo', 'extensions', ext, rel), seo_installer(read(os.path.join(base, rel)), ext, skill, rel))
                shutil.copymode(os.path.join(base, rel), lib('seo', 'extensions', ext, rel))
        for name in sorted(os.listdir(os.path.join(base, 'docs'))):
            text = read(os.path.join(base, 'docs', name))
            head, _, rest = text.partition('\n')
            text = (head + '\n\n> **In this library** the `' + skill + '` skill is already installed, so its setup script only '
                    'asks for your key and connects the service. Run it yourself, in your own terminal:\n'
                    '> `bash ~/.claude/skills/seo/extensions/' + ext + '/install.sh`'
                    + ('' if ext == 'banana' else ' (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File '
                       '"$HOME\\.claude\\skills\\seo\\extensions\\' + ext + '\\install.ps1"`)')
                    + '. There is no uninstall script here: remove the server with `claude mcp remove`, and the skill with '
                    'this library\'s installer.\n' + rest)
            text = text.replace('"${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo"', '"$HOME/.claude/skills/seo/scripts/claude-seo"')
            write(lib('seo', 'extensions', ext, 'docs', name), text)
    if os.path.isdir(src(SEO, 'extensions', 'banana', 'scripts')):
        copy_tree(src(SEO, 'extensions', 'banana', 'scripts'), lib('seo', 'extensions', 'banana', 'scripts'), keep=r'\.py$')

    # instructions
    for skill in skills_from('AgriciDaniel/claude-seo'):
        here = SKILL_DIR if skill == 'seo' else SKILL_DIR + '/../seo'
        for path in md_files(skill):
            if path.startswith(('seo/agents/', 'seo/extensions/')):
                continue
            text = read(lib(path))
            text = text.replace('${CLAUDE_PLUGIN_ROOT}/scripts/', here + '/scripts/')
            text = re.sub(r'\$\{CLAUDE_PLUGIN_ROOT\}/skills/([a-z-]+)',
                          lambda m: here if m[1] == 'seo' else SKILL_DIR + '/../'
                          + ('claude-seo-seo-audit' if m[1] == 'seo-audit' else m[1]), text)
            text = re.sub(r"(?<![\w/.-])(?<!the seo skill's )(?:\./)?(extensions/(?:%s)/)" % '|'.join(SEO_EXT), here + r'/\1', text)
            text = re.sub(r'(?<![\w/.-])schema/templates\.json', here + '/schema/templates.json', text)
            if path == skill + '/SKILL.md':  # the frontmatter is shown as it is, so name the place in words
                end = text.index('\n---', 3)
                text = text[:end].replace(here + '/extensions/', "the seo skill's extensions/") + text[end:]
            # `seo-audit` in this library is another project's skill; theirs is claude-seo-seo-audit
            text = re.sub(r'(?<![\w/-])seo-audit(?=\*\*|`| skill| \(full audit\))', 'claude-seo-seo-audit', text)
            write(lib(path), text)
        text = read(lib(skill, 'SKILL.md'))
        if skill != 'seo' and SKILL_DIR in ''.join(read(lib(p)) for p in md_files(skill)):
            heading_note(skill, DIR_NOTE + (SEO_TOOLS % here if '/seo/scripts/' in text else '')
                         + (SEO_KEYS if '/seo/extensions/' in text else ''))

    resub('seo/SKILL.md', r'\*\*Runtime:\*\* Run bundled Python tools through\n.*?with a bare Python interpreter\.',
          lambda m: ('**Runtime:** ' + DIR_NOTE + '\n\n'
                     'Run the bundled Python tools only through\n'
                     '`"${CLAUDE_SKILL_DIR}/scripts/claude-seo" run <script.py>`, never with a bare Python\n'
                     'interpreter. The other `seo-*` skills use the same launcher. In PowerShell without Git\n'
                     'Bash, run `py -3 "${CLAUDE_SKILL_DIR}/scripts/runtime.py" run <script.py>`.\n'
                     'First use: `"${CLAUDE_SKILL_DIR}/scripts/claude-seo" setup` installs the Python packages\n'
                     '(Python 3.11 to 3.14) into a folder of its own, outside this skill. Tell the user before\n'
                     'you run it. `doctor` shows what is ready.'),
          r"\*\*Runtime:\*\* This skill's folder is", re.S)
    brief = ('**If those agents aren\'t installed** (they aren\'t by default): start one general-purpose agent per name and '
             'give it the full text of the matching brief, `%s/agents/<name>.md`, with `${SEO_DIR}` replaced by the full '
             'path of the `seo` skill\'s folder. Without subagents, work through the briefs one after another yourself.')
    note('seo/SKILL.md', '## Orchestration Logic', brief % SKILL_DIR)
    note('claude-seo-seo-audit/SKILL.md', '## Process', brief % (SKILL_DIR + '/../seo'))
    resub('seo/SKILL.md', r'The following ship in `extensions/` rather than `skills/` and require a separate\n'
          r'installer to activate \(see each extension\'s `install\.sh`/`install\.ps1`\):',
          'These skills need an account or an extra tool. Each has a setup script in\n'
          '`${CLAUDE_SKILL_DIR}/extensions/<name>/` (`install.sh`, and `install.ps1` for Windows) that asks for the\n'
          'key and connects the service. The user runs it in their own terminal: never ask for a key in chat.\n'
          'Only `banana` (images) has no `install.ps1`: on Windows the user runs\n'
          '`py -3 "${CLAUDE_SKILL_DIR}/extensions/banana/scripts/setup_mcp.py"`.',
          r'These skills need an account or an extra tool')
    sub('seo-image-gen/SKILL.md', ('(`agents/seo-image-gen.md`)', '(`${CLAUDE_SKILL_DIR}/../seo/agents/seo-image-gen.md`)'))
    sub('seo-cluster/SKILL.md', ('**Scripts:** Located at the plugin root `scripts/` directory.',
                                 '**Scripts:** in the `seo` skill: `${CLAUDE_SKILL_DIR}/../seo/scripts/`.'))


def seo_installer(text, ext, skill, rel):
    """The skill is already installed from this library, so the script must not copy the
    upstream SKILL.md (with paths that don't work here) or agent files over it."""
    add = f'./install.sh --add {skill}'
    if rel.endswith('.sh'):
        text = re.sub(r'^#!/usr/bin/env bash\n', '#!/usr/bin/env bash\n# agent-skills: changed so it only sets up the key and '
                      'the connection. The skill itself comes from the library.\n', text, count=1)
        text, n = re.subn(r'^( *)cp "\$\{SOURCE_DIR\}/skills/[^"]+/SKILL\.md" "([^"]+)"$',
                          lambda m: f'{m[1]}[ -f "{m[2]}" ] || {{ echo "✗ Add the {skill} skill first (in the agent-skills '
                                    f'folder): {add}"; exit 1; }}', text, flags=re.M)
        if n != 1:
            problems.append(f'extensions/{ext}/{rel}: {n} skill copy steps, expected 1')
        text = re.sub(r'^ *(cp "\$\{SOURCE_DIR\}/(agents|scripts|references)/.*|mkdir -p "\$\{AGENTS?_DIR\}"|'
                      r'mkdir -p "\$\{SKILL_DIR\}/scripts" .*|echo "[^"]*(Installing[^"]*agent|Installed agent|Installing scripts '
                      r'and references)[^"]*")\n', '', text, flags=re.M)
        text = re.sub(r'if \[ -f "\$\{SCRIPT_DIR\}/skills/[^"]+" \]; then\n( *)SOURCE_DIR="\$\{SCRIPT_DIR\}"\n.*?\n *fi\n',
                      'SOURCE_DIR="${SCRIPT_DIR}"\n', text, count=1, flags=re.S)
        text = re.sub(r'^ *echo "To uninstall:.*\n', '', text, flags=re.M)
        text = text.replace('Installing seo-image-gen skill', 'Checking the seo-image-gen skill')
        text = re.sub(r'echo "(→|->) Installing (DataForSEO|Firecrawl) skill', r'echo "\1 Checking the \2 skill', text)
        text = text.replace('✓ Installed skill:', '✓ Found skill:')
        text = re.sub(r'curl -fsSL https://raw\.githubusercontent\.com/AgriciDaniel/claude-seo/main/install\.sh \| bash',
                      './install.sh --add seo  (in the agent-skills folder)', text)
    else:
        win = f'.\\\\install.ps1 -Add {skill}'.replace('\\\\', '\\')
        text = f'# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.\n' + text \
            if not text.lstrip().lower().startswith(('<#', '#requires', 'param')) else text
        text, n = re.subn(r'^Copy-Item (?:-Force )?(?:-Path )?\(?(?:Join-Path \$SourceDir )?"[^"]*skills[/\\][^"]+SKILL\.md"\)?'
                          r'(?:[^\n]*`\n)*[^\n]*$',
                          lambda m: ps_check(m[0], skill, win), text, flags=re.M)
        if n != 1:
            problems.append(f'extensions/{ext}/{rel}: {n} skill copy steps, expected 1')
        text = re.sub(r'^Copy-Item[^\n]*agents[/\\][^\n]*\n', '', text, flags=re.M)
        text = re.sub(r'^New-Item[^\n]*\$AgentDir[^\n]*\n', '', text, flags=re.M)
    return text


def ps_check(copy_line, skill, win):
    m = re.search(r'"\$SkillDir\\SKILL\.md"|\(Join-Path \$SkillTarget "SKILL\.md"\)', copy_line)
    if not m:
        problems.append(f'install.ps1 for {skill}: no target in {copy_line[:100]!r}')
        return copy_line
    return f'if (-not (Test-Path {m[0]})) {{ throw "Add the {skill} skill first (in the agent-skills folder): {win}" }}'


# ---------------------------------------------------------------- claude-ads
ADS = 'AgriciDaniel_claude-ads'
ADS_HOST = SKILL_DIR + '/../claude-ads-ads'
ADS_WORKERS = (' The named workers (`audit-google`, `research-worker` and so on) are agents, installed with `./install.sh --agents '
               'core,ads` in the agent-skills folder (Windows: `.\\install.ps1 -Agents core,ads`). Without them, start a '
               'general-purpose agent per slice, or do the slices one after another yourself.')


def claude_ads():
    host = 'claude-ads-ads'
    keep = ('analyze_landing', 'capture_screenshot', 'fetch_page', 'generate_image', 'generate_report', 'url_utils',
            'review_evidence')
    for name in keep:
        if os.path.isfile(src(ADS, 'scripts', name + '.py')):
            copy(src(ADS, 'scripts', name + '.py'), lib(host, 'scripts', name + '.py'))
        else:
            problems.append(f'claude-ads: no scripts/{name}.py')
    copy_tree(src(ADS, 'claude_ads_core'), lib(host, 'scripts', 'claude_ads_core'), skip=r'(^|/)tests?/')
    listing = [x.strip() for x in read(src(ADS, 'control-plane', 'runtime-resources.txt')).splitlines()]
    for rel in ['control-plane/runtime-resources.txt'] + [x for x in listing if x and not x.startswith('#')]:
        rel = rel if rel.startswith('control-plane/') else 'control-plane/' + rel
        copy(src(ADS, *rel.split('/')), lib(host, *rel.split('/')))
    for name in ('requirements.txt', 'THIRD_PARTY_NOTICES.md'):
        copy(src(ADS, name), lib(host, name))

    away = (' (resolve it from the plugin root, the directory that holds `ads/` and `skills/`, '
            'or from the skills directory in a standalone install)')
    for name in skills_from('AgriciDaniel/claude-ads'):
        if name == host:
            continue
        path = f'{name}/SKILL.md'
        text = read(lib(path))
        text = text.replace(away, '')
        text = re.sub(r'`ads/references/', '`' + ADS_HOST + '/references/', text)
        text = text.replace('Read the main `ads` ', 'Read `' + ADS_HOST + '/SKILL.md`, the main ')
        text = text.replace('(`scripts/fetch_page.py`)', '(`python3 "' + ADS_HOST + '/scripts/fetch_page.py" <url>`, needs `pip install requests`)')
        text = text.replace('`skills/ads-meta/SKILL.md`', '`' + ADS_HOST.replace('claude-ads-ads', 'ads-meta') + '/SKILL.md`')
        text = text.replace('dispatch a fresh-context release verifier', 'have a fresh agent check the release')
        for left in re.findall(r'main `ads`|`(?:ads|skills)/[a-z-]+/[^`]*`|\(`scripts/fetch_page[^)]*\)', text):
            problems.append(f'{path}: a path that was not rewritten: {left}')
        write(lib(path), text)
        heading_note(name, DIR_NOTE + ' Shared references and tools are in the `claude-ads-ads` skill, installed next to this '
                     'one; run the Python tools as `PYTHONPATH="' + ADS_HOST + '/scripts" python3 -m claude_ads_core <command>`.'
                     + (ADS_WORKERS if name == 'ads-audit' else ''))
    heading_note(host, DIR_NOTE + ' The `claude_ads_core` Python tools are in its `scripts/` folder: run them as '
                 '`PYTHONPATH="${CLAUDE_SKILL_DIR}/scripts" python3 -m claude_ads_core <command>` (PowerShell: '
                 '`$env:PYTHONPATH="${CLAUDE_SKILL_DIR}\\scripts"; py -3 -m claude_ads_core <command>`). '
                 'Most need nothing extra; the PDF tool needs `pip install -r "${CLAUDE_SKILL_DIR}/requirements.txt"` '
                 'and, on Windows, also the Pango library (see WeasyPrint\'s installation page); without it, make the HTML '
                 'report and print it to PDF from the browser. '
                 'Image generation also needs the provider\'s package (`openai`, `google-genai` or `replicate`) and your key. '
                 'The browser tools (landing-page analysis, screenshots) also need `playwright install chromium` and a signed '
                 'egress attestation; `fetch_page.py` needs neither.' + ADS_WORKERS)
    sub('claude-ads-ads/SKILL.md',
        ('- `claude_ads_core/schemas/v1/`: strict', '- `scripts/claude_ads_core/schemas/v1/`: strict'),
        ('Use `agents/research-worker.md` for', 'Use the `research-worker` agent for'),
        ('Use `agents/skill-reviewer.md` for a fresh-context review of', 'Use a fresh agent for a review of'))
    sub('claude-ads-ads/references/status-contract.md',
        ('python -m claude_ads_core status --root . --as-of YYYY-MM-DD\npython -m claude_ads_core next --root . --as-of YYYY-MM-DD',
         'export PYTHONPATH="${CLAUDE_SKILL_DIR}/scripts"\n'
         'python3 -m claude_ads_core status --root "${CLAUDE_SKILL_DIR}" --as-of YYYY-MM-DD\n'
         'python3 -m claude_ads_core next --root "${CLAUDE_SKILL_DIR}" --as-of YYYY-MM-DD'))
    sub('claude-ads-ads/references/image-providers.md',
        ('python scripts/generate_image.py "approved', 'python3 "${CLAUDE_SKILL_DIR}/scripts/generate_image.py" "approved'))


# ---------------------------------------------------------------- Trail of Bits
TOB = 'trailofbits_skills'


def trail_of_bits():
    ci = src(TOB, 'plugins', 'code-improver')
    for rel in ('workflows/improve.js', 'scripts/collect_metrics.py', 'agents/fixer.md'):
        copy(os.path.join(ci, rel), lib('code-improver', *rel.split('/')))
    # A plugin agent type only exists when the plugin is installed. Hand the agent its brief instead.
    sub('code-improver/workflows/improve.js',
        ("`Fix round ${round} of an automated improvement loop over the target at \\`${TARGET}\\`.\n",
         "`${FIXER_BRIEF}Fix round ${round} of an automated improvement loop over the target at \\`${TARGET}\\`.\n"),
        (", phase: 'Fix', agentType: 'code-improver:fixer' }", ", phase: 'Fix' }"),
        ("const RESOLVE_METRICS = A.pluginRoot\n",
         "// agent-skills: installed as a skill there is no `code-improver:fixer` agent type, so the\n"
         "// fix agent reads the same brief from this folder.\n"
         "const FIXER_BRIEF = A.pluginRoot\n"
         "  ? `Read \\`${A.pluginRoot}/agents/fixer.md\\` first: it is your role and contract for this task.\\n\\n`\n"
         "  : ''\n\n"
         "const RESOLVE_METRICS = A.pluginRoot\n"))
    find = ("1. `Bash: ls -d -- \"${CLAUDE_PLUGIN_ROOT}/workflows/improve.js\"`\n"
            "2. `Bash: ls -d -- \"${CODEX_PLUGIN_ROOT}/workflows/improve.js\"` (if that variable is set instead)\n"
            "3. `Bash: find ~/.claude ~/.codex . -maxdepth 7 -path '*/code-improver/workflows/improve.js' -print -quit 2>/dev/null`")
    better = ("1. `Bash: (cd -- \"${CLAUDE_SKILL_DIR}/../code-improver\" && ls -d -- \"$PWD/workflows/improve.js\")` "
              "(`${CLAUDE_SKILL_DIR}` is the folder this SKILL.md is in)\n"
              "2. `Bash: ls -d -- \"${CLAUDE_PLUGIN_ROOT}/workflows/improve.js\"`\n"
              "3. `Bash: find ~/.claude ~/.agents ~/.codex . -maxdepth 7 -path '*/code-improver/workflows/improve.js' -print -quit 2>/dev/null`")
    for name in ('code-improver', 'pr-improver', 'skill-improver'):
        sub(f'{name}/SKILL.md', (find, better))

    # patching-bugs keeps the plugin's own layout: the shared files, and the sub-skills it
    # hands to fresh agents under skills/, so their ../../ paths are right as they are.
    pb = src(TOB, 'plugins', 'patching-bugs')
    copy(os.path.join(pb, 'references', 'records.md'), lib('patching-bugs', 'references', 'records.md'))
    for folder in ('schemas', 'scripts', 'assets'):
        copy_tree(os.path.join(pb, folder), lib('patching-bugs', folder))
    for name in ('implement-patch', 'prove-patch'):
        copy_tree(os.path.join(pb, 'skills', name), lib('patching-bugs', 'skills', name))
    rh = src(TOB, 'plugins', 'regression-hunt')
    for folder in ('skills', 'scripts', 'references', 'docs'):
        copy_tree(os.path.join(rh, folder), lib('patching-bugs', 'regression-hunt', folder), skip=r'agents/openai\.yaml$')
    for path, up in (('patching-bugs/SKILL.md', ''), ('reproduce-bug/SKILL.md', '../patching-bugs/'),
                     ('validate-bug/SKILL.md', '../patching-bugs/')):
        text = read(lib(path))
        write(lib(path), re.sub(r'\]\(\.\./\.\./(references|schemas|scripts)/', r'](%s\1/' % up, text))
    heading_note('patching-bugs', 'The skills this one hands work to come with it. When you dispatch one to a fresh agent, tell '
                 'it to read and follow that file, by full path (`${CLAUDE_SKILL_DIR}` is the folder this SKILL.md is in):\n\n'
                 '- `implement-patch`: `${CLAUDE_SKILL_DIR}/skills/implement-patch/SKILL.md`\n'
                 '- `prove-patch`: `${CLAUDE_SKILL_DIR}/skills/prove-patch/SKILL.md`\n'
                 '- `regression-hunt`: `${CLAUDE_SKILL_DIR}/regression-hunt/skills/regression-hunt/SKILL.md`, which counts as '
                 'installed when that file is there\n'
                 '- `reproduce-bug` and `validate-bug`: installed next to this skill\n\n'
                 'The scripts need `uv`, or Python 3.13 or newer (`python3 <script>` instead of `uv run --no-project <script>`).\n\n'
                 '`regression-hunt` runs on Mac, Linux or WSL, and can only register Codex sub-agents. In Claude Code, or on '
                 'Windows, record that as the blocker and set the regression coverage to INCOMPLETE. Don\'t write `codex.*` '
                 'launch records for other agents.')

    copy(src(TOB, 'plugins', 'testing-handbook-skills', 'scripts', 'validate-skills.py'),
         lib('testing-handbook-generator', 'scripts', 'validate-skills.py'))
    heading_note('testing-handbook-generator', '`scripts/validate-skills.py` is in this skill\'s folder. Run it with '
                 '`--skills-dir <folder>`, the folder that holds the skills you generated. `plugins/testing-handbook-skills/` '
                 'below means the Trail of Bits skills repository; without it, write to a folder the user picks.')


# ---------------------------------------------------------------- addyosmani
def addyosmani():
    repo = 'addyosmani_agent-skills'
    for name in skills_from('addyosmani/agent-skills'):
        for path in list(md_files(name)):
            for ref in set(re.findall(r'(?:\.\./){2,3}references/([a-z-]+\.md)', read(lib(path)))):
                copy(src(repo, 'references', ref), lib(name, 'references', ref))
        for path in list(md_files(name)):
            text = read(lib(path))
            inside = '/references/' in path
            text = re.sub(r'(?:\.\./){2,3}references/(?=[a-z-]+\.md)', '' if inside else 'references/', text)
            # `test-driven-development` in this library is another project's skill
            text = re.sub(r'(?<![\w-])test-driven-development(?![\w-])', 'addyosmani-test-driven-development', text)
            text = re.sub(r'`skills/([a-z-]+)/SKILL\.md`', r'`../\1/SKILL.md`', text)
            write(lib(path), text)
    # the frontmatter name of the renamed skill is set by build.py
    sub('using-agent-skills/SKILL.md', ('10. addyosmani-test-driven-development     →', '10. addyosmani-test-driven-development →'))
    sub('idea-refine/SKILL.md', ('bash skills/idea-refine/scripts/idea-refine.sh', 'bash "${CLAUDE_SKILL_DIR}/scripts/idea-refine.sh"'))
    heading_note('idea-refine', DIR_NOTE)


# ---------------------------------------------------------------- anatomy
def anatomy():
    copy_tree(src('wheresryan22_anatomy', 'examples'), lib('anatomy', 'examples'), keep=r'\.(mjs|js|css|ts|tsx|json|md)$')


# ---------------------------------------------------------------- UI UX Pro Max family
def uupm():
    for name in ('uupm-design', 'uupm-slides', 'uupm-brand', 'uupm-design-system', 'uupm-banner-design', 'uupm-ui-styling'):
        for path in list(md_files(name)):
            text = read(lib(path))
            text = re.sub(r'(?<![\w.])\.\./(brand|design-system|slides|banner-design|ui-styling|design)/', r'../uupm-\1/', text)
            write(lib(path), text)
    sub('uupm-design/SKILL.md',
        ('| Brand identity, voice, assets | `brand` |', '| Brand identity, voice, assets | `uupm-brand` |'),
        ('| Tokens, specs, CSS vars | `design-system` |', '| Tokens, specs, CSS vars | `uupm-design-system` |'),
        ('| shadcn/ui, Tailwind, code | `ui-styling` |', '| shadcn/ui, Tailwind, code | `uupm-ui-styling` |'),
        ('`ui-ux-pro-max`, `brand`, and `design-system` skills', '`ui-ux-pro-max`, `uupm-brand`, and `uupm-design-system` skills'),
        ('bundled `brand` → `design-system` → `ui-ux-pro-max`', 'bundled `uupm-brand` → `uupm-design-system` → `ui-ux-pro-max`'),
        ('(brand skill)', '(`uupm-brand` skill)'), ('(design-system skill)', '(`uupm-design-system` skill)'),
        ('(ui-styling skill)', '(`uupm-ui-styling` skill)'))
    sub('uupm-design-system/SKILL.md', ('**Skill Dependencies:** brand, ui-styling', '**Skill Dependencies:** uupm-brand, uupm-ui-styling'),
        ('**With brand:**', '**With uupm-brand:**'), ('**With ui-styling:**', '**With uupm-ui-styling:**'))
    note('uupm-design/references/design-routing.md', '## Skill Dependencies',
         'In this library the skills below are called `uupm-brand`, `uupm-design-system`, `uupm-ui-styling`, `uupm-banner-design` '
         'and `uupm-slides`. The logo, CIP and icon parts are inside `uupm-design`.')
    sub('uupm-design/references/social-photos-design.md',
        ('`ui-ux-pro-max`, `brand`, and `design-system`', '`ui-ux-pro-max`, `uupm-brand`, and `uupm-design-system`'),
        ('1. **`brand`**', '1. **`uupm-brand`**'), ('2. **`design-system`**', '2. **`uupm-design-system`**'))
    sub('uupm-design/references/slides.md', ('Activate the `design` skill', 'Activate the `uupm-design` skill'))
    for path in ('uupm-design/references/slides-create.md', 'uupm-slides/references/create.md'):
        sub(path, ('Invoke `slides` skill', 'Invoke `uupm-slides` skill'))
    sub('uupm-brand/references/update.md', ('- `brand` - ', '- `uupm-brand` - '), ('- `design-system` - ', '- `uupm-design-system` - '))
    sub('uupm-brand/scripts/sync-brand-to-tokens.cjs', ("'..', '..', 'design-system', 'scripts'", "'..', '..', 'uupm-design-system', 'scripts'"),
        ('design-system sub-skill not found', 'uupm-design-system skill not found'))
    if os.path.isfile(lib('uupm-brand', 'scripts', 'tests', 'test_sync_brand_to_tokens.py')):
        sub('uupm-brand/scripts/tests/test_sync_brand_to_tokens.py',
            ('SCRIPTS.parent.parent / "design-system" / ', 'SCRIPTS.parent.parent / "uupm-design-system" / '))
    stray = lib('uupm-ui-styling', 'scripts', '.coverage')
    if os.path.exists(stray):
        os.remove(stray)  # a test-coverage database that upstream committed by accident
        touched.add('uupm-ui-styling/scripts/.coverage (removed)')
    sub('ui-ux-pro-max/SKILL.md', ('${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/', SKILL_DIR + '/scripts/'))
    heading_note('ui-ux-pro-max', DIR_NOTE)


# ---------------------------------------------------------------- Stitch
def stitch():
    # stitch-loop had this name already; the others were renamed from <name> to stitch-<name>
    have = [n[len('stitch-'):] for n in skills_from('google-labs-code/stitch-skills') if n.startswith('stitch-') and n != 'stitch-loop']
    alt = '|'.join(sorted(have, key=len, reverse=True))
    for folder in skills_from('google-labs-code/stitch-skills'):
        for path in list(md_files(folder)):
            text = read(lib(path))
            text = re.sub(r'\[skills/(%s)/SKILL\.md\]\(\.\./\1/SKILL\.md\)' % alt, r'[stitch-\1/SKILL.md](../stitch-\1/SKILL.md)', text)
            text = re.sub(r'(?<![\w.])\.\./(%s)/' % alt, r'../stitch-\1/', text)
            text = re.sub(r'stitch-skills/plugins/[a-z-]+/skills/(%s)/(\S+)' % alt, '"' + SKILL_DIR + r'/../stitch-\1/\2"', text)
            text = re.sub(r'`(%s)`( |\n)skill' % alt, r'`stitch-\1`\2skill', text)
            text = re.sub(r'\*\*(%s)\*\*( |\n)skill' % alt, r'**stitch-\1**\2skill', text)
            text = re.sub(r'(?<![\w`*/:-])(%s) skill' % alt, r'`stitch-\1` skill', text)
            text = re.sub(r'(?m)^(\d+\. |- )`(%s)`:' % alt, r'\1`stitch-\2`:', text)
            text = text.replace('`upload-to-stitch` Python script', '`stitch-upload-to-stitch` Python script')
            text = re.sub(r' \(in the `stitch-utilities` plugin\)| in the `stitch-utilities` plugin| in `stitch-utilities`(?: plugin)?', '', text)
            if folder != 'stitch-upload-to-stitch':  # the script is in that skill only
                text = text.replace('python3 <SKILL_DIR>/scripts/upload_to_stitch.py',
                                    'python3 "<SKILL_DIR>/../stitch-upload-to-stitch/scripts/upload_to_stitch.py"')
            if SKILL_DIR + '/../stitch-' in text and 'This skill\'s folder is `' not in text and path.endswith('/SKILL.md'):
                write(lib(path), text)
                heading_note(folder, DIR_NOTE)
                continue
            write(lib(path), text)
    sub('stitch-upload-to-stitch/SKILL.md', (
        'you MUST ask the user to provide the Stitch API key. Do not proceed without a valid API key.',
        'stop and ask the user to add the Stitch MCP server with their key themselves, in their own terminal, and to tell you '
        'when it is done. Never ask for the key in chat, and don\'t show it.'))


# ---------------------------------------------------------------- marketing
def link_building():
    repo = 'coreyhaines31_marketingskills'
    base = f'https://github.com/coreyhaines31/marketingskills/blob/{commit_of("link-building")}/tools/'
    text = read(lib('link-building/SKILL.md'))
    wanted = sorted(set(re.findall(r'(?:\.\./)+tools/integrations/([a-z-]+\.md)', text)) or
                    set(re.findall(r'references/integrations/([a-z-]+\.md)', text)))
    if not wanted:
        problems.append('link-building: no integration links found')
    for name in wanted:
        body = read(src(repo, 'tools', 'integrations', name))
        body = body.replace('](../clis/', '](' + base + 'clis/')
        body = re.sub(r'\]\((?!https?:|#)([a-z-]+\.md)\)', lambda m: '](' + base + 'integrations/' + m[1] + ')', body)
        if 'tools/clis/' in body:
            head, _, rest = body.partition('\n')
            body = (head + '\n\n> The `node tools/clis/...` commands below come from the [marketingskills repo](' + base
                    + 'clis/) and aren\'t in this library. Clone that repo to use them, or call the API or MCP server directly.\n' + rest)
        write(lib('link-building', 'references', 'integrations', name), body)
    # upstream links to a reference file; the setup guide is a skill of its own
    sub('ads/references/google-ads-audit-checklist.md',
        ('[conversion-tracking.md](conversion-tracking.md)', '[the conversion-tracking skill](../../conversion-tracking/SKILL.md)'))
    write(lib('link-building/SKILL.md'), re.sub(r'(?:\.\./)+tools/integrations/', 'references/integrations/', text))




def cavecrew():
    for name in ('cavecrew-investigator', 'cavecrew-builder', 'cavecrew-reviewer'):
        copy(src('JuliusBrussee_caveman', 'agents', name + '.md'), lib('cavecrew', 'agents', name + '.md'))
    end = "main context shrinks per delegation."
    note('cavecrew/SKILL.md', next((x for x in read(lib('cavecrew/SKILL.md')).splitlines() if x.endswith(end)), end),
         '**If your agent list doesn\'t show these three**, start a general-purpose agent (a small, fast model is fine) and '
         'give it the full text of `agents/<name>.md` from this skill\'s folder. To have them as real agents in Claude Code, '
         'copy those three files into `~/.claude/agents/`.')
    text = read(lib('cavecrew/README.md'))
    write(lib('cavecrew/README.md'), text.replace('](../../agents/', '](agents/'))


def antislop():
    heading_note('antislop', '**Installed from the agent-skills library:** skip the setup wizard below. Its parts are skills of '
                 'their own, in folders next to this one: `../antislop-ui/SKILL.md`, `../antislop-copywriting/SKILL.md`, '
                 '`../antislop-human/SKILL.md`, `../antislop-layoutmobile/SKILL.md` and `../antislop-code/SKILL.md`. Where the '
                 'text says `skills/<name>/SKILL.md`, read that one. If one is missing, tell the user it can be added with the '
                 'library\'s installer.')
    for name in ('code', 'copywriting', 'human', 'layoutmobile', 'ui'):
        sub(f'antislop-{name}/SKILL.md', ('Read together with `antislop.md` (the core).',
            'Read together with `antislop.md` (the core; in this library it is `../antislop/SKILL.md`).'))


def n8n():
    sub('n8n-workflow-patterns/webhook_processing.md', ('](../../n8n-expression-syntax/', '](../n8n-expression-syntax/'))


# ---------------------------------------------------------------- everything-claude-code
def ecc():
    repo = 'affaan-m_ecc'
    url = f'https://github.com/affaan-m/ECC/blob/{commit_of("react-patterns")}/'
    for skill in ('react-patterns', 'react-testing', 'react-performance'):
        for name in ('coding-style', 'hooks', 'patterns', 'security', 'testing'):
            body = read(src(repo, 'rules', 'react', name + '.md'))
            body = re.sub(r'\]\(\.\./(typescript|common)/', r'](' + url + r'rules/\1/', body)
            body = body.replace('](../../skills/e2e-testing/', '](../../../e2e-testing/')
            body = re.sub(r'`skills/([a-z-]+)/SKILL\.md`', r'`../\1/SKILL.md`', body)
            write(lib(skill, 'rules', 'react', name + '.md'), body)
        text = read(lib(skill, 'SKILL.md'))
        text = re.sub(r'(?:\.\./)+rules/react/', 'rules/react/', text)
        text = text.replace(', [angular-developer](../angular-developer/SKILL.md) for framework comparison', '')
        write(lib(skill, 'SKILL.md'), text)
    for rel in ('setup-package-manager.js', 'lib/package-manager.js', 'lib/utils.js', 'lib/agent-data-home.js', 'lib/path-safety.js'):
        copy(src(repo, 'scripts', *rel.split('/')), lib('tdd-workflow', 'scripts', *rel.split('/')))
    sub('tdd-workflow/SKILL.md',
        ('1. **Run the package-manager detector** (ships with ECC):',
         '1. **Run the package-manager detector** (in this skill\'s folder; run it from the project):'),
        ('node scripts/setup-package-manager.js --detect', 'node "${CLAUDE_SKILL_DIR}/scripts/setup-package-manager.js" --detect'))
    heading_note('tdd-workflow', DIR_NOTE)


def repo_scan():
    """ECC's repo-scan is only a pointer to haibindev/repo-scan. Ship the real one, with an English front."""
    repo = 'haibindev_repo-scan'
    copy_tree(src(repo, 'scripts'), lib('repo-scan', 'scripts'), keep=r'\.py$', skip=r'(^|/)test')
    copy_tree(src(repo, 'templates'), lib('repo-scan', 'templates'), keep=r'\.html$')
    copy_tree(src(repo, 'config'), lib('repo-scan', 'config'), keep=r'\.json$')
    for name in ('deep-mode.md', 'full-mode.md', 'reference.md'):
        copy(src(repo, name), lib('repo-scan', name))
    copy(src(repo, 'LICENSE'), lib('repo-scan', 'LICENSE.txt'))
    text = read(src(repo, 'SKILL.md'))
    write(lib('repo-scan', 'workflow.md'), text[text.index('\n---', 3) + 4:].lstrip('\n'))
    write(lib('repo-scan', 'SKILL.md'), read(os.path.join(HERE, 'overrides', 'repo-scan.SKILL.md')))


# ---------------------------------------------------------------- scripts that failed on Windows

SAY_UTF8 = """    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows can't print these symbols otherwise
"""


def windows():
    # Python on Windows reads and writes files in the local code page unless told otherwise
    for path in glob.glob(lib('skill-creator', '**', '*.py'), recursive=True):
        text = read(path)
        text = text.replace('.read_text()', '.read_text(encoding="utf-8")')
        text = re.sub(r'(?m)^(.*\.write_text\((?!.*encoding=).*)\)$', r'\1, encoding="utf-8")', text)
        text = re.sub(r'(with open\([\w.]+(?:, "[rw]")?)\) as', r'\1, encoding="utf-8") as', text)
        text = text.replace('.read_text(errors="replace")', '.read_text(encoding="utf-8", errors="replace")')
        if re.search(r'\.read_text\((?!encoding=)|\.write_text\((?!.*encoding=)', text):
            problems.append(f'{os.path.relpath(path, LIB)}: a file is still read or written without an encoding')
        write(path, text)
    for name, main in (('scripts/package_skill.py', 'def main():\n'), ('scripts/aggregate_benchmark.py', 'def main():\n'),
                       ('eval-viewer/generate_review.py', 'def main() -> None:\n')):
        sub('skill-creator/' + name, (main, main + SAY_UTF8))
    claude = '"claude",\n            "-p", query,'
    sub('skill-creator/scripts/run_eval.py',
        ('import select\nimport subprocess\nimport sys\nimport time\n',
         'import queue\nimport shutil\nimport subprocess\nimport sys\nimport threading\nimport time\n'),
        (claude, 'shutil.which("claude") or ' + claude),
        ("""        triggered = False
        start_time = time.time()
""", """        # agent-skills: a reader thread instead of select(), which only works on sockets on Windows
        chunks = queue.Queue()

        def read_output():
            for piece in iter(lambda: os.read(process.stdout.fileno(), 8192), b""):
                chunks.put(piece)
            chunks.put(None)

        threading.Thread(target=read_output, daemon=True).start()

        triggered = False
        start_time = time.time()
"""),
        ("""                if process.poll() is not None:
                    remaining = process.stdout.read()
                    if remaining:
                        buffer += remaining.decode("utf-8", errors="replace")
                    break

                ready, _, _ = select.select([process.stdout], [], [], 1.0)
                if not ready:
                    continue

                chunk = os.read(process.stdout.fileno(), 8192)
                if not chunk:
                    break
""", """                try:
                    chunk = chunks.get(timeout=1.0)
                except queue.Empty:
                    continue
                if chunk is None:
                    break
"""))
    sub('skill-creator/scripts/improve_description.py',
        ('import re\nimport subprocess\n', 'import re\nimport shutil\nimport subprocess\n'),
        ('cmd = ["claude", "-p"', 'cmd = [shutil.which("claude") or "claude", "-p"'),
        ('        text=True,\n        env=env,', '        text=True,\n        encoding="utf-8",\n        env=env,'))
    sub('contract-writer/contract.py', ("""    return mac if os.path.exists(mac) else None
""", """    if os.path.exists(mac):
        return mac
    # Windows: Chrome and Edge aren't on the PATH there; Edge comes with Windows
    for base in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        for rest in (("Google", "Chrome", "Application", "chrome.exe"), ("Microsoft", "Edge", "Application", "msedge.exe")):
            path = os.path.join(os.environ.get(base, ""), *rest)
            if os.environ.get(base) and os.path.exists(path):
                return path
    return None
"""))


# ---------------------------------------------------------------- the ads PDF

def ai_ads():
    """The report tool filled gaps with invented numbers, and its instructions described another data layout."""
    for name, path, digest in (
            ('generate_ads_pdf.py', 'scripts/generate_ads_pdf.py', 'd230c5ffa84553b1774d4cd279f409b335938e47fb540cc7cb67939cd6569b16'),
            ('ads-report-pdf.SKILL.md', 'skills/ads-report-pdf/SKILL.md', '63532e16fcb7bf0c92adb8a934fc8df5f4d01fce8fb30cf5be4ce24debecca1f')):
        override('zubair-trabzada_ai-ads-claude', path, digest, name, 'ai-ads-strategist/' + path)
    sub('ai-ads-strategist/SKILL.md', (
        'PDF reports generated via `Bash(python3 ~/.claude/skills/ai-ads-strategist/scripts/generate_ads_pdf.py)`.',
        'PDF reports are made with `python3 "${CLAUDE_SKILL_DIR}/scripts/generate_ads_pdf.py" ads-report-data.json` '
        '(`${CLAUDE_SKILL_DIR}` is the folder this SKILL.md is in). '
        'Write that data file first, as `skills/ads-report-pdf/SKILL.md` describes: without one there is no report.'))


def folder_names():
    """The folder skill sends people to another skill for its naming rules: that skill goes in as a reference."""
    skill, guide = 'folder-structure-designer/SKILL.md', 'folder-structure-designer/references/filename-convention.md'
    copy(src('mohitagw15856_pm-claude-skills', 'skills', 'filename-convention', 'SKILL.md'), lib(guide))
    promo = '\n\nRun this skill in your browser: https://mohitagw15856.github.io/pm-claude-skills/skill/%s.html\n'
    sub(skill, ('(../filename-convention/SKILL.md)', '(references/filename-convention.md)'),
        ('- "Our files are chaos."' + promo % 'folder-structure-designer', '- "Our files are chaos."\n'))
    sub(guide, ('(../folder-structure-designer/SKILL.md)', '(../SKILL.md)'),
        ('- "Fix the v2-final-FINAL problem."' + promo % 'filename-convention', '- "Fix the v2-final-FINAL problem."\n'))


# ---------------------------------------------------------------- corrections, one patch per file

def patches():
    """Apply maintenance/patches/<file in library>.patch. Each header says what was wrong."""
    root = os.path.join(HERE, 'patches')
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=os.path.dirname(LIB))  # plain folders: ignore the repository around them
    for path in sorted(glob.glob(os.path.join(root, '**', '*.patch'), recursive=True)):
        name = os.path.relpath(path, root)[:-len('.patch')].replace(os.sep, '/')

        def git(*args):
            return subprocess.run(['git', '-c', 'core.autocrlf=false', 'apply', '--whitespace=nowarn', *args, path],
                                  cwd=LIB, env=env, capture_output=True, encoding='utf-8', errors='replace')
        if git('--check').returncode == 0:
            git()
            touched.add(name)
        elif git('--check', '-R').returncode:
            problems.append(f'{name}: the patch does not fit any more: ' + git('--check').stderr.strip()[:200])


def claude_paths():
    """Claude Code fills in ${CLAUDE_SKILL_DIR}. It leaves {baseDir} as literal text, so a command that uses it cannot find the skill's own scripts."""
    for root, dirs, files in os.walk(LIB):
        dirs[:] = [d for d in dirs if d not in ('node_modules', '__pycache__')]
        for name in files:
            if not name.endswith(('.md', '.py', '.sh', '.js', '.txt')):
                continue
            path = os.path.join(root, name)
            text = read(path)
            if '{baseDir}' not in text:
                continue
            write(path, text.replace('{baseDir}', SKILL_DIR))


GROUPS = [claude_seo, claude_ads, trail_of_bits, addyosmani, anatomy, uupm, stitch, link_building, cavecrew, antislop, n8n, ecc, repo_scan, windows, ai_ads, folder_names, claude_paths, patches]


def main():
    global SRC, LIB
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    SRC = os.path.abspath(sys.argv[1])
    LIB = os.path.abspath(sys.argv[2] if len(sys.argv) == 3 else os.path.join(HERE, '..', 'library'))
    for row in {(row[3], row[4]) for row in index() if row[1] == 'library'}:
        folder = src(row[0].replace('/', '_'))
        if os.path.isdir(folder):
            head = subprocess.run(['git', '-C', folder, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
            if head != row[1]:
                sys.exit(f'{folder} is at {head[:12] or "no commit"}, but index.tsv lists {row[1][:12]}. Run: git -C {folder} '
                         f'fetch --depth 1 origin {row[1]} && git -C {folder} checkout {row[1]}')
    for group in GROUPS:
        before = len(touched)
        group()
        print(f'{group.__name__:15} {len(touched) - before} files changed')
    if problems:
        print('\nNOT finished. Look at these first:', file=sys.stderr)
        for p in problems:
            print('  -', p, file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
