#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: Unlighthouse extension installer.
#
# Wraps the existing scripts/unlighthouse_run.py into a discoverable
# seo-unlighthouse skill. No API keys: Unlighthouse is fully local,
# MIT-licensed, runs on top of Lighthouse via npx.
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/unlighthouse.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"

    echo "════════════════════════════════════════"
    echo "║   Claude SEO: Unlighthouse            ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }
    command -v npx     >/dev/null 2>&1 || { echo "✗ Node 18+ / npx required."; exit 1; }

    [ -f "${SKILL_DIR}/seo-unlighthouse/SKILL.md" ] || { echo "✗ Add the seo-unlighthouse skill first (in the agent-skills folder): ./install.sh --add seo-unlighthouse"; exit 1; }
    echo "✓ Found skill: ${SKILL_DIR}/seo-unlighthouse"

    echo "→ Pre-warming unlighthouse (for both Claude Code and Codex)..."
    npx --yes --package=unlighthouse@0.13.5 unlighthouse-ci --help </dev/null >/dev/null 2>&1 \
        || { echo "✗ The download failed. Check your internet connection and run this again."; exit 1; }

    echo "Done. Try: /seo unlighthouse https://example.com"
    echo "Check that it runs (prints a version number):"
    echo "  npx --yes --package=unlighthouse@0.13.5 unlighthouse-ci --version"
}
main "$@"
