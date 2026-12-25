#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: SE Ranking extension installer.
#
# SE Ranking's strength for v2: AI Share-of-Voice tracking across
# ChatGPT, Gemini, Perplexity, AI Overviews, and AI Mode. The gap
# analysis ranks this as the highest-impact new extension because no
# other vendor offers a single MCP/API surface for all 5 AI platforms.
#
# Prereq: SE Ranking API key. Get one at https://seranking.com/api
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/seranking.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"
    SETTINGS_JSON="${CLAUDE_CONFIG_DIR:-${HOME}/.claude}/settings.json"

    echo "════════════════════════════════════════"
    echo "║ Claude SEO: SE Ranking extension     ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }

    [ -f "${SKILL_DIR}/seo-seranking/SKILL.md" ] || { echo "✗ Add the seo-seranking skill first (in the agent-skills folder): ./install.sh --add seo-seranking"; exit 1; }
    echo "✓ Found skill: ${SKILL_DIR}/seo-seranking/SKILL.md"
    echo "This saves the key for Claude Code. For Codex, follow the Codex section in"
    echo "  ${SOURCE_DIR}/docs/SERANKING-SETUP.md"

    read -t 600 -rsp "SE Ranking API key: " SR_KEY || SR_KEY=""
    echo
    [ -z "${SR_KEY}" ] && { echo "✗ No key provided."; exit 1; }

    mkdir -p "$(dirname "${SETTINGS_JSON}")"
    CLAUDE_SEO_SECRET="${SR_KEY}" python3 - "${SETTINGS_JSON}" <<'PY'
import json, os, sys, tempfile
path, key = sys.argv[1], os.environ["CLAUDE_SEO_SECRET"]
data = {}
if os.path.exists(path):
    try: data = json.load(open(path, encoding="utf-8-sig"))
    except ValueError: sys.exit(f"✗ {path} is not valid JSON. Nothing was changed; fix it and rerun.")
data.setdefault("env", {})["SERANKING_API_KEY"] = key
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", prefix=".settings.", suffix=".json")
with os.fdopen(fd, "w", encoding="utf-8") as fh:
    json.dump(data, fh, indent=2, ensure_ascii=False)
os.chmod(tmp, 0o600)
os.replace(tmp, path)
PY
    echo "✓ Wrote env.SERANKING_API_KEY to ${SETTINGS_JSON}"

    echo
    echo "Done. Open a new Claude Code session and try: /seo seranking ai-visibility brandname"
    echo "Full docs: ${SOURCE_DIR}/docs/SERANKING-SETUP.md"
    echo
    echo "Check that the key is saved (prints 1; a wrong key only shows on the first request):"
    echo "  grep -c SERANKING_API_KEY \"${SETTINGS_JSON}\""
}

main "$@"
