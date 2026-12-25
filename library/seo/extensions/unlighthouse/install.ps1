# agent-skills: changed so it only sets up the key and the connection. The skill itself comes from the library.
$ErrorActionPreference = "Stop"
if (-not (Get-Command py, python -ErrorAction SilentlyContinue)) { throw "Python 3 required" }
if (-not (Get-Command npx -ErrorAction SilentlyContinue))    { throw "Node 18+ / npx required" }
$SourceDir = Split-Path -Parent $MyInvocation.MyCommand.Path
# This script sits in <skills folder>\seo\extensions\unlighthouse.
$SkillDir = [System.IO.Path]::GetFullPath((Join-Path $SourceDir "../../.."))
if (-not (Test-Path (Join-Path $SkillDir "seo-unlighthouse/SKILL.md"))) { throw "Add the seo-unlighthouse skill first (in the agent-skills folder): .\install.ps1 -Add seo-unlighthouse" }
# Continue: with Stop, 5.1 ends the script when npx prints a warning.
$ErrorActionPreference = "Continue"
Write-Host "Downloading unlighthouse (for both Claude Code and Codex)..."
& npx --yes --package=unlighthouse@0.13.5 unlighthouse-ci --help *> $null
if ($LASTEXITCODE -ne 0) { Write-Host "[X] The download failed. Check your internet connection and run this again." -ForegroundColor Red; exit 1 }
Write-Host "Done. Try: /seo unlighthouse https://example.com"
Write-Host "Check that it runs (prints a version number):"
Write-Host "  npx --yes --package=unlighthouse@0.13.5 unlighthouse-ci --version"
