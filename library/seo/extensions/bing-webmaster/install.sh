#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: Bing Webmaster + IndexNow extension installer.
#
# Wires the existing scripts/bing_webmaster.py and indexnow_submit.py into
# a discoverable seo-bing skill and stores the Bing Webmaster Tools API
# key + IndexNow host key in ~/.claude/settings.json.
#
# Microsoft Copilot citations are fed by the Bing index, making this the
# canonical extension for "AI search visibility outside Google".
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/bing-webmaster.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"
    SETTINGS_JSON="${CLAUDE_CONFIG_DIR:-${HOME}/.claude}/settings.json"

    echo "════════════════════════════════════════"
    echo "║ Claude SEO: Bing Webmaster + IndexNow ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }
    [ -f "${SKILL_DIR}/seo-bing/SKILL.md" ] || { echo "✗ Add the seo-bing skill first (in the agent-skills folder): ./install.sh --add seo-bing"; exit 1; }
    echo "This saves the keys for Claude Code. For Codex, follow the Codex section in"
    echo "  ${SOURCE_DIR}/docs/BING-WEBMASTER-SETUP.md"

    read -t 600 -rsp "Bing Webmaster Tools API key (https://www.bing.com/webmasters/api): " BING_KEY || BING_KEY=""
    echo
    read -t 600 -rp  "IndexNow host key (32+ chars, you'll publish this at /<key>.txt): " INDEXNOW_KEY || INDEXNOW_KEY=""
    read -t 600 -rp  "IndexNow keyLocation URL (https://example.com/<key>.txt): " INDEXNOW_LOC || INDEXNOW_LOC=""

    [ -z "${BING_KEY}" ] && [ -z "${INDEXNOW_KEY}" ] && {
        echo "✗ Provide at least one of: Bing API key, IndexNow key."; exit 1;
    }

    mkdir -p "$(dirname "${SETTINGS_JSON}")"
    CLAUDE_SEO_SECRET="${BING_KEY}" CLAUDE_SEO_INDEXNOW_KEY="${INDEXNOW_KEY}" python3 - "${SETTINGS_JSON}" "${INDEXNOW_LOC}" <<'PY'
import json, os, sys, tempfile
path = sys.argv[1]
idx_loc = sys.argv[2] if len(sys.argv) > 2 else ""
bing = os.environ.get("CLAUDE_SEO_SECRET", "")
idx_key = os.environ.get("CLAUDE_SEO_INDEXNOW_KEY", "")
data = {}
if os.path.exists(path):
    try: data = json.load(open(path, encoding="utf-8-sig"))
    except ValueError: sys.exit(f"✗ {path} is not valid JSON. Nothing was changed; fix it and rerun.")
env = data.setdefault("env", {})
if bing: env["BING_WEBMASTER_API_KEY"] = bing
if idx_key: env["INDEXNOW_KEY"] = idx_key
if idx_loc: env["INDEXNOW_KEY_LOCATION"] = idx_loc
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", prefix=".settings.", suffix=".json")
with os.fdopen(fd, "w", encoding="utf-8") as fh: json.dump(data, fh, indent=2, ensure_ascii=False)
os.chmod(tmp, 0o600); os.replace(tmp, path)
PY
    echo "✓ Saved to ${SETTINGS_JSON}:"
    [ -z "${BING_KEY}" ] || echo "  BING_WEBMASTER_API_KEY"
    [ -z "${INDEXNOW_KEY}" ] || echo "  INDEXNOW_KEY"
    [ -z "${INDEXNOW_LOC}" ] || echo "  INDEXNOW_KEY_LOCATION"

    echo
    echo "Done. Open a new Claude Code session. To check that your IndexNow key is"
    echo "published on your site, run there: /seo bing verify-indexnow"
    echo "Check which names are saved (a wrong Bing key only shows on the first request):"
    echo "  grep -oE 'BING_WEBMASTER_API_KEY|INDEXNOW_KEY(_LOCATION)?' \"${SETTINGS_JSON}\""
}
main "$@"
