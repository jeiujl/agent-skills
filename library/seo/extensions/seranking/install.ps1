# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO - SE Ranking extension installer (Windows / PowerShell).
$ErrorActionPreference = "Stop"

# python.org's installer adds "py", but leaves "python" off the PATH unless asked.
$Python = "python"; $PyArgs = @("-")
if (Get-Command py -ErrorAction SilentlyContinue) { $Python = "py"; $PyArgs = @("-3", "-") }
if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) {
    throw "Python 3 is required."
}

$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\seranking.
$SkillDir = [System.IO.Path]::GetFullPath((Join-Path $SourceDir "../../.."))
$SettingsJson = Join-Path $(if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME ".claude" }) "settings.json"

if (-not (Test-Path (Join-Path $SkillDir "seo-seranking/SKILL.md"))) { throw "Add the seo-seranking skill first (in the agent-skills folder): .\install.ps1 -Add seo-seranking" }
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your key. Run it yourself in a PowerShell window." }
Write-Host "This saves the key for Claude Code. For Codex, follow the Codex section in"
Write-Host "  $SourceDir\docs\SERANKING-SETUP.md"

$Key = Read-Host "SE Ranking API key" -AsSecureString
$Plain = [System.Net.NetworkCredential]::new("", $Key).Password
if (-not $Plain) { throw "No key provided." }

$pyScript = @"
import json, os, sys, tempfile
path, key = sys.argv[1], os.environ['CLAUDE_SEO_SECRET']
data = {}
if os.path.exists(path):
    try: data = json.load(open(path, encoding='utf-8-sig'))
    except ValueError: sys.exit('x ' + path + ' is not valid JSON. Nothing was changed; fix it and rerun.')
data.setdefault('env', {})['SERANKING_API_KEY'] = key
os.makedirs(os.path.dirname(path), exist_ok=True)
fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or '.', prefix='.settings.', suffix='.json')
with os.fdopen(fd, 'w', encoding='utf-8') as fh:
    json.dump(data, fh, indent=2, ensure_ascii=False)
os.replace(tmp, path)
"@
$env:CLAUDE_SEO_SECRET = $Plain
try {
    $pyScript | & $Python @PyArgs $SettingsJson
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (python exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET -ErrorAction SilentlyContinue }
Write-Host "[OK] Wrote env.SERANKING_API_KEY to $SettingsJson"
Write-Host "Done. Open a new Claude Code session and try: /seo seranking ai-visibility brandname"
Write-Host "Check that the key is saved (prints True; a wrong key only shows on the first request):"
Write-Host "  Select-String -Quiet SERANKING_API_KEY `"$SettingsJson`""
