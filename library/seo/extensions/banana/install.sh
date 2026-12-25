#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
set -euo pipefail

# Banana Image Generation Extension Installer for Claude SEO
# Wraps everything in main() to prevent partial execution on network failure

main() {
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/banana.
    SKILL_DIR="$(cd "${SCRIPT_DIR}/../../.." >/dev/null 2>&1 && pwd)/seo-image-gen"
    # MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
    # NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
    # there, so entries written to settings.json silently never load.
    # With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
    MCP_CONFIG_FILE="${CLAUDE_CONFIG_DIR:-${HOME}}/.claude.json"

    echo "════════════════════════════════════════"
    echo "║  Banana Image Gen - SEO Extension    ║"
    echo "║  For Claude SEO                      ║"
    echo "════════════════════════════════════════"
    echo ""

    # Check prerequisites
    [ -f "${SKILL_DIR}/SKILL.md" ] || { echo "✗ Add the seo-image-gen skill first (in the agent-skills folder): ./install.sh --add seo-image-gen"; exit 1; }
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

    echo ""
    echo "This connects Claude Code. For Codex, follow the Codex section in"
    echo "  ${SCRIPT_DIR}/docs/BANANA-SETUP.md"
    echo ""

    # Check if nanobanana-mcp is already configured
    MCP_CONFIGURED=false
    if [ -f "${MCP_CONFIG_FILE}" ]; then
        if python3 - "${MCP_CONFIG_FILE}" <<'PY' 2>/dev/null; then
import json, sys
settings_path = sys.argv[1]
with open(settings_path, 'r', encoding='utf-8-sig') as f:
    settings = json.load(f)
if 'mcpServers' in settings and 'nanobanana-mcp' in settings['mcpServers']:
    sys.exit(0)
else:
    sys.exit(1)
PY
            MCP_CONFIGURED=true
            echo "✓ nanobanana-mcp already configured in ${MCP_CONFIG_FILE}"
            echo "  To change the key: python3 \"${SCRIPT_DIR}/scripts/setup_mcp.py\""
        fi
    fi

    # If MCP not configured, prompt for API key
    if [ "${MCP_CONFIGURED}" = false ]; then
        echo "Google AI API key required for image generation."
        echo "Get a free key at: https://aistudio.google.com/apikey"
        echo ""

        read -t 600 -rsp "Google AI API key (GOOGLE_AI_API_KEY): " GOOGLE_AI_API_KEY || GOOGLE_AI_API_KEY=""
        echo ""
        if [ -z "${GOOGLE_AI_API_KEY}" ]; then
            echo "✗ API key cannot be empty."
            exit 1
        fi

        # Configure MCP server
        echo "→ Configuring nanobanana-mcp server..."
        # Credentials travel in the environment (never argv, never interpolated into the source string)
        # and the settings file is written atomically with 0600 permissions.
        CLAUDE_SEO_SECRET="${GOOGLE_AI_API_KEY}" python3 - "${MCP_CONFIG_FILE}" <<'PY'
import json, os, sys, tempfile

settings_path, api_key = sys.argv[1], os.environ["CLAUDE_SEO_SECRET"]

if os.path.exists(settings_path):
    try:
        with open(settings_path, encoding='utf-8-sig') as f:
            settings = json.load(f)
    except ValueError:
        sys.exit(f"✗ {settings_path} is not valid JSON. Nothing was changed; fix it and rerun.")
else:
    settings = {}

settings.setdefault('mcpServers', {})['nanobanana-mcp'] = {
    'command': 'npx',
    'args': ['-y', '@ycse/nanobanana-mcp@1.1.1'],
    'env': {
        'GOOGLE_AI_API_KEY': api_key,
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
            echo "✗ Could not auto-configure MCP server."
            echo "  See: ${SCRIPT_DIR}/docs/BANANA-SETUP.md"
            exit 1
        fi
        echo "  ✓ nanobanana-mcp configured in ${MCP_CONFIG_FILE}"
    fi

    # Pre-warm npm package without starting the MCP server binary.
    echo "→ Pre-downloading nanobanana-mcp (your key is already saved)..."
    npx --yes --package=@ycse/nanobanana-mcp@1.1.1 -- node -e "" </dev/null >/dev/null 2>&1 \
        || echo "  ! The download failed. Claude Code tries again when it starts the server."

    echo ""
    echo "✓ Image generation is set up in Claude Code."
    echo ""
    echo "Usage:"
    echo "  1. Start Claude Code:  claude"
    echo "  2. Run commands:"
    echo "     /seo image-gen og \"Professional SaaS dashboard\""
    echo "     /seo image-gen hero \"Dramatic sunset over city skyline\""
    echo "     /seo image-gen product \"Wireless headphones on marble\""
    echo "     /seo image-gen infographic \"SEO ranking factors 2026\""
    echo "     /seo image-gen custom \"Any creative concept\""
    echo "     /seo image-gen batch \"Product variations\" 3"
    echo ""
    echo "Full docs: ${SCRIPT_DIR}/docs/BANANA-SETUP.md"
    echo ""
    echo "Check the setup (a wrong key only shows on the first image):"
    echo "  python3 \"${SCRIPT_DIR}/scripts/validate_setup.py\""
}

main "$@"
