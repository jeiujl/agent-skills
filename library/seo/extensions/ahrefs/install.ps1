# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Claude SEO - Ahrefs extension installer (Windows / PowerShell).
# Mirrors extensions/ahrefs/install.sh.
[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

function Test-Cmd($name) {
    $null = Get-Command $name -ErrorAction SilentlyContinue
    return $?
}

if (-not (Test-Cmd npx)) { throw "Node 18+ / npx is required." }

$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\ahrefs.
$SkillDir = [System.IO.Path]::GetFullPath((Join-Path $SourceDir "../../.."))
# MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
# NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
# there, so entries written to settings.json silently never load.
# With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
$McpConfigJson = Join-Path $(if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { $HOME }) ".claude.json"

$SkillTarget = Join-Path $SkillDir "seo-ahrefs"
if (-not (Test-Path (Join-Path $SkillTarget "SKILL.md"))) { throw "Add the seo-ahrefs skill first (in the agent-skills folder): .\install.ps1 -Add seo-ahrefs" }
Write-Host "[OK] Found skill: $SkillTarget"
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your token. Run it yourself in a PowerShell window." }
Write-Host "This connects Claude Code. For Codex, follow the Codex section in"
Write-Host "  $SourceDir\docs\AHREFS-SETUP.md"

$Token = Read-Host "Ahrefs API token" -AsSecureString
$Plain = [System.Net.NetworkCredential]::new("", $Token).Password
if (-not $Plain) { throw "No token provided." }

# Merge ~/.claude.json with Node, which reads and writes it the way Claude Code
# does. ConvertFrom-Json would change other settings: Windows PowerShell 5.1
# garbles non-English text, and it stops when two project paths differ only in
# upper and lower case (C:/ and c:/), which is common in this file.
$js = @'
const fs = require('fs'), path = require('path');
const file = process.argv[2];
let data = {};
if (fs.existsSync(file)) {
  try { data = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '')); }
  catch (e) { console.error('x ' + file + ' is not valid JSON. Nothing was changed; fix it and rerun.'); process.exit(1); }
}
data.mcpServers = data.mcpServers || {};
data.mcpServers['ahrefs'] = {
  command: 'cmd',  // Claude Code asks for this wrapper around npx on Windows
  args: ['/c', 'npx', '--yes', '--package=@ahrefs/mcp@0.0.11', 'mcp'],
  env: { API_KEY: process.env.CLAUDE_SEO_SECRET }  // the name @ahrefs/mcp reads
};
// Write to a temp file and swap it in, so a crash never leaves a half-written file.
const tmp = file + '.' + process.pid + '.tmp';
try {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2), { mode: 0o600 });
  fs.renameSync(tmp, file);
} catch (e) { fs.rmSync(tmp, { force: true }); console.error('x ' + e.message); process.exit(1); }
'@
$env:CLAUDE_SEO_SECRET = $Plain
try {
    $js | node - $McpConfigJson
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (node exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET -ErrorAction SilentlyContinue }
Write-Host "[OK] Wrote mcpServers.ahrefs to $McpConfigJson"

# Pre-warm. Not with `mcp --help`: that starts the server, which waits for input
# forever. Continue: with Stop, 5.1 ends the script when npx prints a warning.
Write-Host "Pre-downloading @ahrefs/mcp (your token is already saved)..."
$ErrorActionPreference = "Continue"
& npx --yes --package=@ahrefs/mcp@0.0.11 -- node -e 0 *> $null
if ($LASTEXITCODE -ne 0) { Write-Host "! The download failed. Claude Code tries again when it starts the server." }

Write-Host ""
Write-Host "Done. Open a new Claude Code session and run /seo ahrefs metrics <url>."
Write-Host "Check that the server starts (a wrong token only shows on the first request):"
Write-Host "  claude mcp list"
