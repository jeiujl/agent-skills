#!/usr/bin/env bash
# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO: Matomo extension installer.
#
# Self-hosted (or Matomo Cloud) Reporting API. Provides organic traffic,
# landing pages, device / country breakdowns, and referrer analysis as a
# GA4 alternative or complement.
#
# Prereq: a Matomo instance URL, an API token_auth, and (optionally) a
# default site ID.
set -euo pipefail

main() {
    SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" >/dev/null 2>&1 && pwd)"
    # This script sits in <skills folder>/seo/extensions/matomo.
    SKILL_DIR="$(cd "${SOURCE_DIR}/../../.." >/dev/null 2>&1 && pwd)"

    echo "════════════════════════════════════════"
    echo "║ Claude SEO - Matomo extension       ║"
    echo "════════════════════════════════════════"

    command -v python3 >/dev/null 2>&1 || { echo "✗ Python 3 required."; exit 1; }
    [ -f "${SKILL_DIR}/seo-matomo/SKILL.md" ] || { echo "✗ Add the seo-matomo skill first (in the agent-skills folder): ./install.sh --add seo-matomo"; exit 1; }
    echo "✓ Found skill: ${SKILL_DIR}/seo-matomo/SKILL.md"
    echo "This works for both Claude Code and Codex."

    read -t 600 -rp "Matomo instance URL (e.g. https://analytics.example.com): " MATOMO_URL || MATOMO_URL=""
    [ -z "${MATOMO_URL}" ] && { echo "✗ Matomo URL required."; exit 1; }

    read -t 600 -rsp "Matomo API token_auth (32-char hex): " MATOMO_TOKEN || MATOMO_TOKEN=""
    echo
    [ -z "${MATOMO_TOKEN}" ] && { echo "✗ Matomo token_auth required."; exit 1; }

    read -t 600 -rp "Default site ID (idSite, optional, e.g. 1): " MATOMO_SITE_ID || MATOMO_SITE_ID=""
    echo

    # Credentials go to ~/.config/claude-seo/matomo.json (0600, atomic), not
    # into ~/.claude/settings.json: settings.json is a general-purpose config
    # file that tooling reads, prints, and syncs, and an API token has no
    # business in it. matomo_auth.py still falls back to the MATOMO_*
    # environment variables, which stays the right choice on a shared machine.
    CLAUDE_SEO_SECRET="${MATOMO_TOKEN}" python3 - "${MATOMO_URL}" "${MATOMO_SITE_ID}" <<'PY'
import ipaddress, json, os, socket, sys, tempfile
from urllib.parse import urlsplit

# Standard library only: this can run before the Python packages that
# matomo_auth.py needs are there. Same file and keys as its save_config().
# PowerShell 5.1 drops an empty string argument to a native command, so the
# optional site ID may simply not arrive. Tolerate that rather than crashing
# the installer after the token has already been typed.
url = sys.argv[1]
site = sys.argv[2] if len(sys.argv) > 2 else ""
data = {"matomo_url": url, "matomo_token": os.environ["CLAUDE_SEO_SECRET"],  # environment, not argv (ps)
        "matomo_site_id": site}
path = os.path.expanduser("~/.config/claude-seo/matomo.json")
os.makedirs(os.path.dirname(path), exist_ok=True)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".matomo.", suffix=".json")  # 0600
try:
    with os.fdopen(fd, "w") as fh:
        json.dump({k: v for k, v in data.items() if v}, fh, indent=2)
    os.replace(tmp, path)
except BaseException:
    os.unlink(tmp)
    raise

# Every Matomo request goes through the SSRF guard, which refuses private
# addresses unless they are named in CLAUDE_SEO_LOCAL_TARGETS. Tell the
# user now, with the exact host:port, rather than at the first failed call.
try:
    host, port = urlsplit(url).hostname or "", urlsplit(url).port
    ips = [info[4][0] for info in socket.getaddrinfo(host, None, socket.AF_INET, socket.SOCK_STREAM)] if host else []
except (OSError, ValueError):
    ips = []
if any(not ipaddress.ip_address(ip).is_global for ip in ips):
    target = f"{host}:{port}" if port else host
    print("! Your Matomo is on a private address, which the scripts refuse until you allow it.")
    print("  Run this first, in the terminal where you run the check or start Claude Code or Codex:")
    print(f"  export CLAUDE_SEO_LOCAL_TARGETS={target}")
PY

    echo
    echo "Done. Check it with (the first line installs the Python packages, once):"
    echo "  \"${SKILL_DIR}/seo/scripts/claude-seo\" setup"
    echo "  \"${SKILL_DIR}/seo/scripts/claude-seo\" run matomo_auth.py --check"
    echo "Credentials live in ~/.config/claude-seo/matomo.json (0600)."
    echo "MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID fill in what the file leaves out."
    echo "Full docs: ${SOURCE_DIR}/docs/MATOMO-SETUP.md"
}
main "$@"