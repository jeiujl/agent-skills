#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
set -euo pipefail

# DataForSEO Extension Installer for Claude SEO
# Wraps everything in main() to prevent partial execution on network failure

main() {
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/dataforseo.
    SKILL_DIR="$(cd "${SCRIPT_DIR}/../../.." >/dev/null 2>&1 && pwd)/seo-dataforseo"
    # MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
    # NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
    # there, so entries written to settings.json silently never load.
    # With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
    MCP_CONFIG_FILE="${CLAUDE_CONFIG_DIR:-${HOME}}/.claude.json"

    echo "════════════════════════════════════════"
    echo "║   DataForSEO Extension - Installer   ║"
    echo "║   For Claude SEO                     ║"
    echo "════════════════════════════════════════"
    echo ""

    # Check prerequisites
    [ -f "${SKILL_DIR}/SKILL.md" ] || { echo "✗ Add the seo-dataforseo skill first (in the agent-skills folder): ./install.sh --add seo-dataforseo"; exit 1; }
    echo "✓ Found skill: ${SKILL_DIR}/SKILL.md"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }

    if ! command -v node >/dev/null 2>&1; then
        echo "✗ Node.js is required but not installed."
        echo "  Install Node.js 20+: https://nodejs.org/"
        exit 1
    fi

    NODE_VERSION=$(node -v | sed 's/v//' | cut -d. -f1)
    if [ "${NODE_VERSION}" -lt 20 ]; then
        echo "✗ Node.js 20+ required (found v${NODE_VERSION})."
        echo "  Update: https://nodejs.org/"
        exit 1
    fi
    echo "✓ Node.js v$(node -v | sed 's/v//') detected"

    if ! command -v npx >/dev/null 2>&1; then
        echo "✗ npx is required but not found (comes with npm)."
        exit 1
    fi
    echo "✓ npx detected"

    # Prompt for credentials
    echo ""
    echo "This connects Claude Code. For Codex, follow the Codex section in"
    echo "  ${SCRIPT_DIR}/docs/DATAFORSEO-SETUP.md"
    echo ""
    echo "DataForSEO API credentials required."
    echo "Sign up at: https://app.dataforseo.com/register"
    echo ""

    read -t 600 -rp "DataForSEO username (email): " DFSE_USERNAME || DFSE_USERNAME=""
    if [ -z "${DFSE_USERNAME}" ]; then
        echo "✗ Username cannot be empty."
        exit 1
    fi

    read -t 600 -rsp "DataForSEO password: " DFSE_PASSWORD || DFSE_PASSWORD=""
    echo ""
    if [ -z "${DFSE_PASSWORD}" ]; then
        echo "✗ Password cannot be empty."
        exit 1
    fi

    # Merge MCP config into ~/.claude.json
    echo ""
    echo "→ Configuring MCP server..."

    # Credentials travel in the environment (never argv, never interpolated into the source string)
    # and the settings file is written atomically with 0600 permissions.
    CLAUDE_SEO_USERNAME="${DFSE_USERNAME}" CLAUDE_SEO_SECRET="${DFSE_PASSWORD}" python3 - "${MCP_CONFIG_FILE}" <<'PY'
import json, os, sys, tempfile

settings_path = sys.argv[1]
username = os.environ["CLAUDE_SEO_USERNAME"]
password = os.environ["CLAUDE_SEO_SECRET"]

if os.path.exists(settings_path):
    try:
        with open(settings_path, encoding='utf-8-sig') as f:
            settings = json.load(f)
    except ValueError:
        sys.exit(f"✗ {settings_path} is not valid JSON. Nothing was changed; fix it and rerun.")
else:
    settings = {}

settings.setdefault('mcpServers', {})['dataforseo'] = {
    'command': 'npx',
    'args': ['-y', 'dataforseo-mcp-server@2.8.10'],
    'env': {
        'DATAFORSEO_USERNAME': username,
        'DATAFORSEO_PASSWORD': password,
        'ENABLED_MODULES': 'SERP,KEYWORDS_DATA,ONPAGE,DATAFORSEO_LABS,BACKLINKS,DOMAIN_ANALYTICS,BUSINESS_DATA,CONTENT_ANALYSIS,AI_OPTIMIZATION',
    },
}

os.makedirs(os.path.dirname(settings_path) or '.', exist_ok=True)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(settings_path) or '.', prefix='.settings.', suffix='.json')
try:
    with os.fdopen(fd, 'w') as f:
        json.dump(settings, f, indent=2)
    os.chmod(tmp, 0o600)
    os.replace(tmp, settings_path)
except Exception:
    if os.path.exists(tmp):
        os.unlink(tmp)
    raise
PY
    if [ $? -ne 0 ]; then
        echo "  ⚠  Could not auto-configure MCP server."
        echo "  Add the dataforseo server manually to ~/.claude.json"
        echo "  See: ${SCRIPT_DIR}/docs/DATAFORSEO-SETUP.md"
    fi
    echo "  ✓ MCP server configured in ${MCP_CONFIG_FILE}"

    # Pre-warm npm package without starting the MCP server binary.
    echo "→ Pre-downloading dataforseo-mcp-server (your login is already saved)..."
    npx --yes --package=dataforseo-mcp-server@2.8.10 -- node -e "" </dev/null >/dev/null 2>&1 \
        || echo "  ! The download failed. Claude Code tries again when it starts the server."

    echo ""
    echo "✓ DataForSEO is set up in Claude Code."
    echo ""
    echo "Usage:"
    echo "  1. Start Claude Code:  claude"
    echo "  2. Run commands:"
    echo "     /seo dataforseo serp best coffee shops"
    echo "     /seo dataforseo keywords seo tools"
    echo "     /seo dataforseo backlinks example.com"
    echo "     /seo dataforseo ai-mentions your brand"
    echo ""
    echo "All commands: see ${SKILL_DIR}/SKILL.md"
    echo ""
    echo "Check that the server starts (a wrong password only shows on the first request):"
    echo "  claude mcp list"
}

main "$@"
