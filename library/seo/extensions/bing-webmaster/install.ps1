# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
$ErrorActionPreference = "Stop"
# python.org's installer adds "py", but leaves "python" off the PATH unless asked.
$Python = "python"; $PyArgs = @("-")
if (Get-Command py -ErrorAction SilentlyContinue) { $Python = "py"; $PyArgs = @("-3", "-") }
if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) { throw "Python 3 required" }
$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\bing-webmaster.
$SkillDir = [System.IO.Path]::GetFullPath((Join-Path $SourceDir "../../.."))
$SettingsJson = Join-Path $(if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME ".claude" }) "settings.json"
if (-not (Test-Path (Join-Path $SkillDir "seo-bing/SKILL.md"))) { throw "Add the seo-bing skill first (in the agent-skills folder): .\install.ps1 -Add seo-bing" }
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your keys. Run it yourself in a PowerShell window." }
Write-Host "This saves the keys for Claude Code. For Codex, follow the Codex section in"
Write-Host "  $SourceDir\docs\BING-WEBMASTER-SETUP.md"
$BingKey = (Read-Host "Bing Webmaster Tools API key" -AsSecureString)
$IdxKey  = Read-Host "IndexNow host key (32+ chars)"
$IdxLoc  = Read-Host "IndexNow keyLocation URL"
$BingPlain = [System.Net.NetworkCredential]::new("", $BingKey).Password
if (-not $BingPlain -and -not $IdxKey) { throw "Provide at least one of: Bing API key, IndexNow key." }
$py = @"
import json, os, sys, tempfile
path = sys.argv[1]
idx_loc = sys.argv[2] if len(sys.argv) > 2 else ''
bing = os.environ.get('CLAUDE_SEO_SECRET', '')
idx_key = os.environ.get('CLAUDE_SEO_INDEXNOW_KEY', '')
data = {}
if os.path.exists(path):
    try: data = json.load(open(path, encoding='utf-8-sig'))
    except ValueError: sys.exit('x ' + path + ' is not valid JSON. Nothing was changed; fix it and rerun.')
env = data.setdefault('env', {})
if bing: env['BING_WEBMASTER_API_KEY'] = bing
if idx_key: env['INDEXNOW_KEY'] = idx_key
if idx_loc: env['INDEXNOW_KEY_LOCATION'] = idx_loc
os.makedirs(os.path.dirname(path), exist_ok=True)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or '.', prefix='.settings.', suffix='.json')
with os.fdopen(fd, 'w', encoding='utf-8') as fh: json.dump(data, fh, indent=2, ensure_ascii=False)
os.replace(tmp, path)
"@
$env:CLAUDE_SEO_SECRET = $BingPlain
$env:CLAUDE_SEO_INDEXNOW_KEY = $IdxKey
try {
    $py | & $Python @PyArgs $SettingsJson $IdxLoc
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (python exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET -ErrorAction SilentlyContinue; Remove-Item Env:CLAUDE_SEO_INDEXNOW_KEY -ErrorAction SilentlyContinue }
Write-Host "[OK] Saved to ${SettingsJson}:"
if ($BingPlain) { Write-Host "  BING_WEBMASTER_API_KEY" }
if ($IdxKey) { Write-Host "  INDEXNOW_KEY" }
if ($IdxLoc) { Write-Host "  INDEXNOW_KEY_LOCATION" }
Write-Host "Done. Open a new Claude Code session. To check that your IndexNow key is"
Write-Host "published on your site, run there: /seo bing verify-indexnow"
Write-Host "Check that a key is saved (prints True; a wrong Bing key only shows on the first request):"
Write-Host "  Select-String -Quiet 'BING_WEBMASTER_API_KEY|INDEXNOW_KEY' `"$SettingsJson`""
