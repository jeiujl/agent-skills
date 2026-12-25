# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
$ErrorActionPreference = "Stop"
# python.org's installer adds "py", but leaves "python" off the PATH unless asked.
$Python = "python"; $PyArgs = @("-")
if (Get-Command py -ErrorAction SilentlyContinue) { $Python = "py"; $PyArgs = @("-3", "-") }
if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) { throw "Python 3 required" }
$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\matomo.
$SkillDir = [System.IO.Path]::GetFullPath((Join-Path $SourceDir "../../.."))
if (-not (Test-Path (Join-Path $SkillDir "seo-matomo/SKILL.md"))) { throw "Add the seo-matomo skill first (in the agent-skills folder): .\install.ps1 -Add seo-matomo" }
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your key. Run it yourself in a PowerShell window." }
Write-Host "This works for both Claude Code and Codex."
$MatomoUrl  = Read-Host "Matomo instance URL (e.g. https://analytics.example.com)"
if (-not $MatomoUrl) { throw "Matomo URL required" }
$TokenSecure = Read-Host "Matomo API token_auth (32-char hex)" -AsSecureString
$TokenPlain = [System.Net.NetworkCredential]::new("", $TokenSecure).Password
if (-not $TokenPlain) { throw "Matomo token_auth required" }
$SiteId = Read-Host "Default site ID (idSite, optional, e.g. 1)"
# Credentials go to ~/.config/claude-seo/matomo.json (0600 on POSIX, an
# icacls-restricted ACL on Windows), written atomically via os.replace, not
# into ~/.claude/settings.json: settings.json is a general-purpose config file
# that tooling reads, prints, and syncs, and an API token has no business in
# it. matomo_auth.py still falls back to the MATOMO_* environment variables.
$py = @'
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
    print(f'  $env:CLAUDE_SEO_LOCAL_TARGETS = "{target}"')
'@
$env:CLAUDE_SEO_SECRET = $TokenPlain
try {
    $py | & $Python @PyArgs $MatomoUrl $SiteId
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (python exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET -ErrorAction SilentlyContinue }
$ConfigFile = Join-Path $HOME ".config\claude-seo\matomo.json"
Write-Host "[OK] Wrote Matomo credentials to $ConfigFile"
# Continue: a warning from icacls must not end the script; the file is already saved.
$ErrorActionPreference = "Continue"
& icacls $ConfigFile /inheritance:r /grant:r "$($env:USERNAME):F" *> $null
if ($LASTEXITCODE -ne 0) { Write-Host "! Could not limit $ConfigFile to your Windows user. Check who can read it." -ForegroundColor Yellow }
$RunPython = if ($Python -eq "py") { "py -3" } else { "python" }
$Runtime = Join-Path $SkillDir "seo/scripts/runtime.py"
Write-Host "Check it with (the first line installs the Python packages, once):"
Write-Host "  $RunPython `"$Runtime`" setup"
Write-Host "  $RunPython `"$Runtime`" run matomo_auth.py --check"
Write-Host "MATOMO_URL / MATOMO_API_TOKEN / MATOMO_SITE_ID fill in what the file leaves out."