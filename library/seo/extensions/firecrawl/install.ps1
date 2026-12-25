# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
# Firecrawl Extension Installer for Claude SEO (Windows)
$ErrorActionPreference = 'Stop'

Write-Host "====================================" -ForegroundColor Cyan
Write-Host "  Firecrawl Extension - Installer" -ForegroundColor Cyan
Write-Host "  For Claude SEO" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\firecrawl.
$SkillDir = Join-Path ([System.IO.Path]::GetFullPath((Join-Path $ScriptDir "../../.."))) "seo-firecrawl"
# MCP servers live in ~/.claude.json (the file `claude mcp add` writes).
# NOT ~/.claude/settings.json - `mcpServers` is not a key Claude Code reads
# there, so entries written to settings.json silently never load.
# With CLAUDE_CONFIG_DIR set, Claude Code keeps the file in that folder.
$McpConfigFile = Join-Path $(if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { $env:USERPROFILE }) ".claude.json"

# Check prerequisites
if (-not (Test-Path "$SkillDir\SKILL.md")) { throw "Add the seo-firecrawl skill first (in the agent-skills folder): .\install.ps1 -Add seo-firecrawl" }
Write-Host "v Found skill: $SkillDir" -ForegroundColor Green

$nodeVersion = if (Get-Command node -ErrorAction SilentlyContinue) { (node -v) -replace 'v','' }
if (-not $nodeVersion) {
    Write-Host "x Node.js is required but not installed." -ForegroundColor Red
    exit 1
}
$major = [int]($nodeVersion -split '\.')[0]
if ($major -lt 20) {
    Write-Host "x Node.js 20+ required (found v$nodeVersion)." -ForegroundColor Red
    exit 1
}
Write-Host "v Node.js v$nodeVersion detected" -ForegroundColor Green

# Prompt for API key
if ($Host.Name -eq "ConsoleHost" -and [Console]::IsInputRedirected) { throw "This script asks for your key. Run it yourself in a PowerShell window." }
Write-Host ""
Write-Host "This connects Claude Code. For Codex, follow the Codex section in"
Write-Host "  $ScriptDir\docs\FIRECRAWL-SETUP.md"
Write-Host ""
Write-Host "Firecrawl API key required." -ForegroundColor Yellow
Write-Host "Sign up at: https://www.firecrawl.dev/app/sign-up"
Write-Host "Free tier: 500 credits/month"
Write-Host ""

$apiKey = Read-Host "Firecrawl API key" -AsSecureString
$apiKeyPlain = [Runtime.InteropServices.Marshal]::PtrToStringBSTR(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($apiKey))
if ([string]::IsNullOrWhiteSpace($apiKeyPlain)) {
    Write-Host "x API key cannot be empty." -ForegroundColor Red
    exit 1
}

# Configure MCP server with Node, which reads and writes ~/.claude.json the way
# Claude Code does. ConvertFrom-Json would change other settings: Windows
# PowerShell 5.1 garbles non-English text, and it stops when two project paths
# differ only in upper and lower case (C:/ and c:/), which is common in this file.
Write-Host ""
Write-Host "=> Configuring MCP server..." -ForegroundColor Yellow
$js = @'
const fs = require('fs'), path = require('path');
const file = process.argv[2];
let data = {};
if (fs.existsSync(file)) {
  try { data = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '')); }
  catch (e) { console.error('x ' + file + ' is not valid JSON. Nothing was changed; fix it and rerun.'); process.exit(1); }
}
data.mcpServers = data.mcpServers || {};
data.mcpServers['firecrawl-mcp'] = {
  command: 'cmd',  // Claude Code asks for this wrapper around npx on Windows
  args: ['/c', 'npx', '-y', 'firecrawl-mcp@3.11.0'],
  env: { FIRECRAWL_API_KEY: process.env.CLAUDE_SEO_SECRET }
};
// Write to a temp file and swap it in, so a crash never leaves a half-written file.
const tmp = file + '.' + process.pid + '.tmp';
try {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2), { mode: 0o600 });
  fs.renameSync(tmp, file);
} catch (e) { fs.rmSync(tmp, { force: true }); console.error('x ' + e.message); process.exit(1); }
'@
$env:CLAUDE_SEO_SECRET = $apiKeyPlain
try {
    $js | node - $McpConfigFile
    # A native command's non-zero exit does not throw, even with Stop.
    if ($LASTEXITCODE -ne 0) { throw "Nothing was saved (node exited $LASTEXITCODE). See the message above." }
} finally { Remove-Item Env:CLAUDE_SEO_SECRET -ErrorAction SilentlyContinue }
# Restrict the credential-bearing settings file to the current user only.
try {
    icacls $McpConfigFile /inheritance:r /grant:r "${env:USERNAME}:F" | Out-Null
} catch {
    Write-Host "  Note: could not restrict ~/.claude.json ACL; review manually." -ForegroundColor Yellow
}
Write-Host "  v MCP server configured in $McpConfigFile" -ForegroundColor Green

# Pre-warm without starting the server.
# Continue: with Stop, 5.1 ends the script when npx prints a warning.
Write-Host "=> Pre-downloading firecrawl-mcp (your key is already saved)..." -ForegroundColor Yellow
$ErrorActionPreference = 'Continue'
& npx --yes --package=firecrawl-mcp@3.11.0 -- node -e 0 *> $null
if ($LASTEXITCODE -ne 0) { Write-Host "  ! The download failed. Claude Code tries again when it starts the server." -ForegroundColor Yellow }

Write-Host ""
Write-Host "v Firecrawl is set up in Claude Code." -ForegroundColor Green
Write-Host ""
Write-Host "Usage:"
Write-Host "  /seo firecrawl crawl https://example.com"
Write-Host "  /seo firecrawl map https://example.com"
Write-Host "  /seo firecrawl scrape https://example.com/page"
Write-Host ""
Write-Host "Check that the server starts (a wrong key only shows on the first request):"
Write-Host "  claude mcp list"
