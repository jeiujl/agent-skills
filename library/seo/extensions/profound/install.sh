#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: Profound (LLM citation tracker) extension installer.
#
# Profound tracks brand citation rates across major LLMs and exposes
# them as structured time-series. Pairs with seo-seranking (which
# samples mention rates) for triangulated AI visibility data.
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/profound.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"
    SETTINGS_JSON="${CLAUDE_CONFIG_DIR:-${HOME}/.claude}/settings.json"

    echo "════════════════════════════════════════"
    echo "║   Claude SEO: Profound extension     ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }
    [ -f "${SKILL_DIR}/seo-profound/SKILL.md" ] || { echo "✗ Add the seo-profound skill first (in the agent-skills folder): ./install.sh --add seo-profound"; exit 1; }
    echo "This saves the key for Claude Code. For Codex, follow the Codex section in"
    echo "  ${SOURCE_DIR}/docs/PROFOUND-SETUP.md"

    read -t 600 -rsp "Profound API key: " PROFOUND_KEY || PROFOUND_KEY=""
    echo
    [ -z "${PROFOUND_KEY}" ] && { echo "✗ No key provided."; exit 1; }

    mkdir -p "$(dirname "${SETTINGS_JSON}")"
    CLAUDE_SEO_SECRET="${PROFOUND_KEY}" python3 - "${SETTINGS_JSON}" <<'PY'
import json, os, sys, tempfile
path, key = sys.argv[1], os.environ["CLAUDE_SEO_SECRET"]
data = {}
if os.path.exists(path):
    try: data = json.load(open(path, encoding="utf-8-sig"))
    except ValueError: sys.exit(f"✗ {path} is not valid JSON. Nothing was changed; fix it and rerun.")
data.setdefault("env", {})["PROFOUND_API_KEY"] = key
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", prefix=".settings.", suffix=".json")
with os.fdopen(fd, "w", encoding="utf-8") as fh: json.dump(data, fh, indent=2, ensure_ascii=False)
os.chmod(tmp, 0o600); os.replace(tmp, path)
PY
    echo "✓ Wrote env.PROFOUND_API_KEY to ${SETTINGS_JSON}"

    echo "Done. Open a new Claude Code session and try: /seo profound citations brandname"
    echo "Check that the key is saved (prints 1; a wrong key only shows on the first request):"
    echo "  grep -c PROFOUND_API_KEY \"${SETTINGS_JSON}\""
}
main "$@"
