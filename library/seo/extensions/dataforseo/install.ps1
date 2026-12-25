# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# DataForSEO Extension Installer for Claude SEO (Windows)
# PowerShell installation script

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "|   DataForSEO Extension - Installer   |" -ForegroundColor Cyan
Write-Host "|   For Claude SEO                     |" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check prerequisites
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\dataforseo.
$SkillDir = Join-Path ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir "../../.."))) "seo-dataforseo"
if (-not (Test-Path "$SkillDir\SKILL.md")) { throw "Add the seo-dataforseo skill first (in the agent-skills folder): .\install.ps1 -Add seo-dataforseo" }
Write-Host "[OK] Found skill: $SkillDir" -ForegroundColor Green

$nodeCmd = Get-Command -Name node -ErrorAction SilentlyContinue
if ($null -eq $nodeCmd) {
    Write-Host "[X] Node.js is required but not installed." -ForegroundColor Red
    Write-Host "  Install Node.js 20+: https://nodejs.org/"
    exit 1
}

$nodeVersion = (node -v) -replace 'v','' -split '\.' | Select-Object -First 1
if ([int]$nodeVersion -lt 20) {
    Write-Host "[X] Node.js 20+ required (found v$nodeVersion)." -ForegroundColor Red
    exit 1
}
Write-Host "[OK] Node.js $(node -v) detected" -ForegroundColor Green

$npxCmd = Get-Command -Name npx -ErrorAction SilentlyContinue
if ($null -eq $npxCmd) {
    Write-Host "[X] npx is required but not found (comes with npm)." -ForegroundColor Red
    exit 1
}
Write-Host "[OK] npx detected" -ForegroundColor Green

# Prompt for credentials
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your login. Run it yourself in a PowerShell window." }
Write-Host ""
Write-Host "This connects Claude Code. For Codex, follow the Codex section in"
Write-Host "  $ScriptDir\docs\DATAFORSEO-SETUP.md"
Write-Host ""
Write-Host "DataForSEO API credentials required." -ForegroundColor Yellow
Write-Host "Sign up at: https://app.dataforseo.com/register"
Write-Host ""

$DfseUsername = Read-Host "DataForSEO username (email)"
if ([string]::IsNullOrEmpty($DfseUsername)) {
    Write-Host "[X] Username cannot be empty." -ForegroundColor Red
    exit 1
}

$DfsePasswordSecure = Read-Host "DataForSEO password" -AsSecureString
$DfsePassword = [Runtime.InteropServices.Marshal]::PtrToStringBSTR(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($DfsePasswordSecure)
)
if ([string]::IsNullOrEmpty($DfsePassword)) {
    Write-Host "[X] Password cannot be empty." -ForegroundColor Red
    exit 1
}

# MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
# NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
# there, so entries written to settings.json silently never load.
# With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
$McpConfigFile = Join-Path $(if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { $env:USERPROFILE }) ".claude.json"

# Merge MCP config into ~/.claude.json with Node, which reads and writes it the
# way Claude Code does. ConvertFrom-Json would change other settings: Windows
# PowerShell 5.1 garbles non-English text, and it stops when two project paths
# differ only in upper and lower case (C:/ and c:/), which is common in this file.
Write-Host ""
Write-Host "-> Configuring MCP server..." -ForegroundColor Yellow
$js = @'
const fs = require('fs'), path = require('path');
const file = process.argv[2];
let data = {};
if (fs.existsSync(file)) {
  try { data = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '')); }
  catch (e) { console.error('x ' + file + ' is not valid JSON. Nothing was changed; fix it and rerun.'); process.exit(1); }
}
data.mcpServers = data.mcpServers || {};
data.mcpServers['dataforseo'] = {
  command: 'cmd',  // Claude Code asks for this wrapper around npx on Windows
  args: ['/c', 'npx', '-y', 'dataforseo-mcp-server@2.8.10'],
  env: {
    DATAFORSEO_USERNAME: process.env.CLAUDE_SEO_USERNAME,
    DATAFORSEO_PASSWORD: process.env.CLAUDE_SEO_SECRET,
    ENABLED_MODULES: 'SERP,KEYWORDS_DATA,ONPAGE,DATAFORSEO_LABS,BACKLINKS,DOMAIN_ANALYTICS,BUSINESS_DATA,CONTENT_ANALYSIS,AI_OPTIMIZATION'
  }
};
// Write to a temp file and swap it in, so a crash never leaves a half-written file.
const tmp = file + '.' + process.pid + '.tmp';
try {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2), { mode: 0o600 });
  fs.renameSync(tmp, file);
} catch (e) { fs.rmSync(tmp, { force: true }); console.error('x ' + e.message); process.exit(1); }
'@
$env:CLAUDE_SEO_USERNAME = $DfseUsername
$env:CLAUDE_SEO_SECRET = $DfsePassword
try {
    $js | node - $McpConfigFile
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (node exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET, Env:CLAUDE_SEO_USERNAME -ErrorAction SilentlyContinue }
# Restrict the credential-bearing settings file to the current user only.
try {
    icacls $McpConfigFile /inheritance:r /grant:r "${env:USERNAME}:F" | Out-Null
} catch {
    Write-Host "  Note: could not restrict ~/.claude.json ACL; review manually." -ForegroundColor Yellow
}
Write-Host "  [OK] MCP server configured in $McpConfigFile" -ForegroundColor Green

# Pre-warm npx package without starting the server, which waits for input forever.
# Continue: with Stop, 5.1 ends the script when npx prints a warning.
Write-Host "-> Pre-downloading dataforseo-mcp-server (your login is already saved)..." -ForegroundColor Yellow
$ErrorActionPreference = "Continue"
& npx --yes --package=dataforseo-mcp-server@2.8.10 -- node -e 0 *> $null
if ($LASTEXITCODE -ne 0) { Write-Host "  ! The download failed. Claude Code tries again when it starts the server." -ForegroundColor Yellow }

Write-Host ""
Write-Host "[OK] DataForSEO is set up in Claude Code." -ForegroundColor Green
Write-Host ""
Write-Host "Usage:" -ForegroundColor Cyan
Write-Host "  1. Start Claude Code:  claude"
Write-Host "  2. Run commands:"
Write-Host "     /seo dataforseo serp best coffee shops"
Write-Host "     /seo dataforseo keywords seo tools"
Write-Host "     /seo dataforseo backlinks example.com"
Write-Host "     /seo dataforseo ai-mentions your brand"
Write-Host ""
Write-Host "All commands: see $SkillDir\SKILL.md"
Write-Host ""
Write-Host "Check that the server starts (a wrong password only shows on the first request):"
Write-Host "  claude mcp list"
