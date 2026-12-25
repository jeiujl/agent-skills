#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: Ahrefs extension installer.
#
# Wires the official @ahrefs/mcp server into ~/.claude.json.
#
# Prereq: an Ahrefs API token. Get one at https://ahrefs.com/api.
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/ahrefs.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"
    # MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
    # NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
    # there, so entries written to settings.json silently never load.
    # With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
    MCP_CONFIG_JSON="${CLAUDE_CONFIG_DIR:-${HOME}}/.claude.json"

    echo "════════════════════════════════════════"
    echo "║   Claude SEO: Ahrefs extension       ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || {
        echo "✗ Python 3 required."; exit 1;
    }
    command -v npx >/dev/null 2>&1 || {
        echo "✗ Node 18+ / npx required."; exit 1;
    }

    [ -f "${SKILL_DIR}/seo-ahrefs/SKILL.md" ] || { echo "✗ Add the seo-ahrefs skill first (in the agent-skills folder): ./install.sh --add seo-ahrefs"; exit 1; }
    echo "✓ Found skill: ${SKILL_DIR}/seo-ahrefs/SKILL.md"
    echo "This connects Claude Code. For Codex, follow the Codex section in"
    echo "  ${SOURCE_DIR}/docs/AHREFS-SETUP.md"

    read -t 600 -rsp "Ahrefs API token: " AHREFS_TOKEN || AHREFS_TOKEN=""
    echo
    if [ -z "${AHREFS_TOKEN}" ]; then
        echo "✗ No token provided."; exit 1;
    fi

    # Merge MCP config into ~/.claude.json atomically.
    mkdir -p "$(dirname "${MCP_CONFIG_JSON}")"
    CLAUDE_SEO_SECRET="${AHREFS_TOKEN}" python3 - "${MCP_CONFIG_JSON}" <<'PY'
import json
import os
import sys
import tempfile

# The token arrives in the environment, not argv: argv is visible to other
# local users through ps, the environment is not.
path, token = sys.argv[1], os.environ["CLAUDE_SEO_SECRET"]
data = {}
if os.path.exists(path):
    try:
        with open(path, encoding="utf-8-sig") as fh:
            data = json.load(fh)
    except ValueError:
        sys.exit(f"✗ {path} is not valid JSON. Nothing was changed; fix it and rerun.")
data.setdefault("mcpServers", {})["ahrefs"] = {
    "command": "npx",
    "args": ["--yes", "--package=@ahrefs/mcp@0.0.11", "mcp"],
    "env": {"API_KEY": token},  # the name @ahrefs/mcp reads
}
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".",
                          prefix=".settings.", suffix=".json")
try:
    with os.fdopen(fd, "w") as fh:
        json.dump(data, fh, indent=2)
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)
except Exception:
    if os.path.exists(tmp):
        os.unlink(tmp)
    raise
PY
    echo "✓ Wrote mcpServers.ahrefs to ${MCP_CONFIG_JSON}"

    # Pre-warm the package so the first MCP invocation isn't slow. Not with
    # `mcp --help`: that starts the server, which waits for input forever.
    echo "→ Pre-downloading @ahrefs/mcp (your token is already saved)..."
    npx --yes --package=@ahrefs/mcp@0.0.11 -- node -e "" </dev/null >/dev/null 2>&1 \
        || echo "! The download failed. Claude Code tries again when it starts the server."

    echo
    echo "Done. Open a new Claude Code session and run:"
    echo "  /seo ahrefs metrics https://example.com"
    echo "Full docs: ${SOURCE_DIR}/docs/AHREFS-SETUP.md"
    echo
    echo "Check that the server starts (a wrong token only shows on the first request):"
    echo "  claude mcp list"
}

main "$@"
