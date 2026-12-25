<#
.SYNOPSIS
  Install skills and agents from this library into Claude Code and Codex.

.DESCRIPTION
  With no options, installs the core skills into Claude Code (%USERPROFILE%\.claude\skills)
  and Codex (%USERPROFILE%\.agents\skills), and the core agents into
  %USERPROFILE%\.claude\agents and %USERPROFILE%\.codex\agents. Everything else stays in
  this folder, and the library-router skill reads the best skill or agent from it when a
  task needs one.

  Only skills and agents this script installed are ever replaced or removed: it keeps a
  list of them in each folder (.agent-skills-managed), so your own are left alone.

.EXAMPLE
  .\install.ps1                        # core skills + core agents into Claude Code and Codex
  .\install.ps1 -Profile all           # every skill (+ all agents)
  .\install.ps1 -Add motion,seo        # add categories or skill names
  .\install.ps1 -Remove gsap-timeline  # remove skills this script installed
  .\install.ps1 -List design           # list skills (* = core)
  .\install.ps1 -Agents engineering,design   # add agents by division or name
  .\install.ps1 -Agents all            # every agent (core and all also remove other agents it installed)
  .\install.ps1 -NoAgents              # core skills only, no agents
  .\install.ps1 -RemoveAgents all      # remove the agents this script installed (or name divisions)
  .\install.ps1 -ListAgents marketing  # list agents in a division
  .\install.ps1 -SetupRea              # also run REA's own setup (needs Node.js 22.23.4+)
  .\install.ps1 -SetupGraphify         # also install the graphifyy Python package for the graphify skill
  .\install.ps1 -SetupAgentDesktop     # also install the agent-desktop CLI and connect it to Claude Code
  .\install.ps1 -SetupCentralBrain     # also set up your Obsidian central brain (clone, hooks, global rules)
  .\install.ps1 -SetupCentralBrain -BrainRepo https://github.com/you/brain.git -BrainDir D:\brain -NoAutoSave
  .\install.ps1 -Reset                 # remove every skill and agent this script installed

  If Windows blocks the script, run it with:
  powershell -ExecutionPolicy Bypass -File .\install.ps1

  Skill categories: design motion html frontend backend tokens workflow testing
                    security marketing sales seo ads research learning automation desktop brain writing agents
  Agent divisions:  academic design engineering finance game-development gis healthcare
                    marketing paid-media product project-management research sales
                    security spatial-computing specialized support testing ads
#>
[CmdletBinding()]
param(
  # Named -Preset because $Profile is a built-in PowerShell variable; -Profile still works
  [Alias('Profile')][ValidateSet('core', 'all')][string]$Preset,
  [string[]]$Add = @(),
  [string[]]$Remove = @(),
  [string[]]$Agents = @(),
  [switch]$NoAgents,
  [string[]]$RemoveAgents = @(),
  [switch]$ListAgents,
  [switch]$SetupRea,
  [switch]$SetupGraphify,
  [switch]$SetupAgentDesktop,
  [switch]$SetupCentralBrain,
  # The vault's git repo and folder for -SetupCentralBrain; -NoAutoSave turns off the background session saves
  [string]$BrainRepo = 'https://github.com/jeiujl/centralbrain.git',
  [string]$BrainDir = '',
  [switch]$NoAutoSave,
  [switch]$Reset,
  [ValidateSet('claude', 'codex', 'both')][string]$Target = 'both',
  [switch]$List,
  [Parameter(Position = 0)][string]$Category = '',
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'

$Root = $PSScriptRoot
$Index = Import-Csv -Path (Join-Path $Root 'index.tsv') -Delimiter "`t"
$ByName = @{}; foreach ($row in $Index) { $ByName[$row.name] = $row }
$Core = Get-Content (Join-Path $Root 'profiles/core.txt') | Where-Object { $_ -and -not $_.StartsWith('#') }
$AgentIndex = Import-Csv -Path (Join-Path $Root 'agents/index.tsv') -Delimiter "`t" -Encoding UTF8
$AgentCore = Get-Content (Join-Path $Root 'profiles/agents-core.txt') | Where-Object { $_ -and -not $_.StartsWith('#') }
$Manifest = '.agent-skills-managed'
# agent-desktop version that -SetupAgentDesktop installs; it matches library/agent-desktop.
# Official package: npm agent-desktop (github.com/vercel-labs/agent-desktop).
$AgentDesktopVersion = '1.4.0'
# REA (Reverse Engineer Anything) version that -SetupRea runs; it matches
# library/reverse-engineer-anything. Official package: npm rea-agents (github.com/morluto/rea).
$ReaVersion = '6.8.0'

$claudeHome = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
$ClaudeAgents = Join-Path $claudeHome 'agents'
$CodexAgents = Join-Path $codexHome 'agents'
$Dirs = switch ($Target) {
  'claude' { @(Join-Path $claudeHome 'skills') }
  'codex' { @(Join-Path $HOME '.agents/skills') }
  default { @((Join-Path $claudeHome 'skills'), (Join-Path $HOME '.agents/skills')) }
}
$AgentDirs = switch ($Target) {
  'claude' { @($ClaudeAgents) }
  'codex' { @($CodexAgents) }
  default { @($ClaudeAgents, $CodexAgents) }
}

if ($List) {
  $Index | Where-Object { -not $Category -or $_.category -eq $Category } | ForEach-Object {
    $mark = if ($Core -contains $_.name) { '*' } else { ' ' }
    '{0} {1,-40} {2}' -f $mark, $_.name, $_.category
  }
  return
}

if ($ListAgents) {
  $shown = @($AgentIndex | Where-Object { -not $Category -or $_.division -eq $Category })
  $shown | ForEach-Object { '{0} {1,-48} {2,-20} {3}' -f $(if ($AgentCore -contains $_.id) { '*' } else { ' ' }), $_.id, $_.division, $_.name }
  ''
  "$($shown.Count) agents (* = core)"
  return
}

# Comma-separated values passed as one string still work: -Add "motion,seo"
function Split-Names([string[]]$values) { $values | ForEach-Object { $_ -split ',' } | Where-Object { $_ } }

# Turn names, categories and profiles into a list of skill names
function Expand-Names([string[]]$tokens) {
  $out = [System.Collections.Generic.List[string]]::new()
  foreach ($token in $tokens) {
    $names = switch ($token) {
      'core' { $Core }
      'all' { $Index.name }
      default {
        $inCategory = @($Index | Where-Object { $_.category -eq $token } | ForEach-Object { $_.name })
        if ($inCategory.Count) { $inCategory }
        elseif ($ByName.ContainsKey($token)) { $token }
        else { Write-Warning "No skill or category called '$token' (see .\install.ps1 -List)"; @() }
      }
    }
    foreach ($n in $names) { if (-not $out.Contains($n)) { $out.Add($n) } }
  }
  return $out
}

# Some skills use files from another skill's folder (profiles/requires.tsv): add those too
$Requires = @{}
foreach ($line in (Get-Content (Join-Path $Root 'profiles/requires.tsv'))) {
  $cells = $line -split "`t"
  if (-not $line.StartsWith('#') -and $cells.Count -gt 1 -and $cells[1]) { $Requires[$cells[0]] = $cells[1] -split ',' }
}
function Add-Required([string[]]$names) {
  $out = [System.Collections.Generic.List[string]]::new()
  foreach ($n in $names) { if (-not $out.Contains($n)) { $out.Add($n) } }
  for ($i = 0; $i -lt $out.Count; $i++) {
    foreach ($n in $Requires[$out[$i]]) { if (-not $out.Contains($n)) { $out.Add($n) } }
  }
  return $out
}

# After a removal: name the skills left behind without one they need
function Write-Orphans([string[]]$names) {
  foreach ($n in ($names | Sort-Object)) {
    foreach ($gone in $Requires[$n]) {
      if ($gone -and $names -notcontains $gone) {
        Write-Host "  ! $n needs $gone, which isn't installed any more (.\install.ps1 -Add $n puts it back)"
      }
    }
  }
}

# Turn divisions and agent names into agent index rows
function Expand-Agents([string[]]$tokens) {
  $out = [System.Collections.Generic.List[object]]::new()
  $seen = @{}
  foreach ($token in $tokens) {
    $rows = if ($token -eq 'core') { @($AgentIndex | Where-Object { $AgentCore -contains $_.id }) }
            else { @($AgentIndex | Where-Object { $token -eq 'all' -or $_.id -eq $token -or $_.division -eq $token -or $_.codex -eq $token }) }
    if (-not $rows.Count) { Write-Warning "No agent or division called '$token' (see .\install.ps1 -ListAgents)" }
    foreach ($r in $rows) { if (-not $seen.ContainsKey($r.id)) { $seen[$r.id] = 1; $out.Add($r) } }
  }
  return $out
}

function Get-Managed($dir) {
  $file = Join-Path $dir $Manifest
  if (Test-Path $file) { @(Get-Content $file | Where-Object { $_ }) } else { @() }
}

function Set-Managed($dir, [string[]]$names) {
  $file = Join-Path $dir $Manifest
  if ($names.Count) { Set-Content -Path $file -Value ($names | Sort-Object -Unique) -Encoding utf8 }
  elseif (Test-Path $file) { Remove-Item -Force $file }
}

# Agents are single files: <id>.md for Claude Code, <codex name>.toml for Codex
function Get-AgentFile($dir, $row) { if ($dir -eq $CodexAgents) { "$($row.codex).toml" } else { "$($row.id).md" } }
function Get-AgentSource($dir, $row) {
  if ($dir -eq $CodexAgents) { Join-Path $Root "agents/codex/$($row.codex).toml" }
  else { Join-Path $Root "agents/claude/$($row.division)/$($row.id).md" }
}

# Skills without a licence that allows copying them here are downloaded from their
# own repository, pinned to the commit that was reviewed.
function Get-RemoteSkill($row) {
  $cache = Join-Path $Root (".cache/{0}@{1}" -f ($row.repo -replace '/', '_'), $row.commit)
  $source = Join-Path $cache $row.path
  # Check for SKILL.md, not just the folder: an interrupted download can leave an empty folder
  if (-not (Test-Path (Join-Path $source 'SKILL.md'))) {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "git is needed to install $($row.repo) skills" }
    $opts = @('-c', 'gc.auto=0', '-c', 'maintenance.auto=false', '-c', 'core.autocrlf=false', '-C', $cache)
    foreach ($try in 1, 2) {
      if (-not (Test-Path (Join-Path $cache '.git'))) {
        New-Item -ItemType Directory -Force -Path $cache | Out-Null
        git @opts init -q
        git @opts remote add origin "https://github.com/$($row.repo)"
        # Fetch the files too (a few MB). With --filter=blob:none, git fetched them during the
        # checkout, and on Windows that failed with "unable to read sha1 file".
        git @opts fetch -q --depth 1 origin $row.commit
      }
      git @opts checkout -q FETCH_HEAD -- $row.path
      if ($LASTEXITCODE -eq 0 -and (Test-Path (Join-Path $source 'SKILL.md'))) { return $source }
      # Start clean instead of reusing a half-finished download
      Remove-Item -Recurse -Force $cache -ErrorAction SilentlyContinue
    }
    throw "Could not download $($row.name) from $($row.repo). Run the installer again to retry."
  }
  return $source
}

$wantTokens = @(Split-Names $Add)
if ($Preset) { $wantTokens = @($Preset) + $wantTokens }
$dropTokens = @(Split-Names $Remove)
$agentWant = @(Split-Names $Agents)
$agentDrop = @(Split-Names $RemoveAgents)
$defaultRun = -not $Reset -and -not $dropTokens.Count -and -not $wantTokens.Count -and -not $agentWant.Count -and -not $agentDrop.Count
if ($defaultRun) { $wantTokens = @('core') }
if ($NoAgents) { $agentWant = @() }
elseif (-not $agentWant.Count -and $Preset -eq 'all') { $agentWant = @('all') }
elseif (-not $agentWant.Count -and ($defaultRun -or $Preset)) { $agentWant = @('core') }

if ($DryRun) { Write-Host 'Dry run: nothing will be changed.' }
$skillDirs = if ($Reset -or $dropTokens.Count -or $wantTokens.Count) { $Dirs } else { @() }
foreach ($dir in $skillDirs) {
  Write-Host $dir
  if (-not $DryRun) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
  $managed = [System.Collections.Generic.List[string]]::new()
  foreach ($n in (Get-Managed $dir)) { $managed.Add($n) }

  $toRemove = @()
  if ($Reset) { $toRemove += $managed.ToArray() }
  if ($dropTokens.Count) { $toRemove += Expand-Names $dropTokens }
  foreach ($name in ($toRemove | Select-Object -Unique)) {
    if (-not $managed.Contains($name)) { continue }
    Write-Host "  - $name"
    if (-not $DryRun) {
      Remove-Item -Recurse -Force (Join-Path $dir $name) -ErrorAction SilentlyContinue
      [void]$managed.Remove($name)
    }
  }

  if ($dropTokens.Count -and -not $wantTokens.Count -and -not $DryRun) { Write-Orphans $managed.ToArray() }

  if ($wantTokens.Count) {
    $names = @(Expand-Names $wantTokens)
    # A plain run also refreshes what was added earlier, as far as the library still has it
    if ($defaultRun) { $names += @($managed | Where-Object { $ByName.ContainsKey($_) }) }
    foreach ($name in (Add-Required $names)) {
      $row = $ByName[$name]
      $dest = Join-Path $dir $name
      if ((Test-Path $dest) -and -not $managed.Contains($name)) {
        # A folder this script left behind without recording it (an earlier run that stopped
        # part-way) is taken over: an empty folder, or one whose SKILL.md is the library's copy.
        # Anything else is your own skill and is left alone.
        $adopt = -not (Get-ChildItem -Force $dest -ErrorAction SilentlyContinue | Select-Object -First 1)
        $destSkill = Join-Path $dest 'SKILL.md'
        if (-not $adopt -and (Test-Path $destSkill)) {
          try {
            $src = if ($row.kind -eq 'remote') { Get-RemoteSkill $row } else { Join-Path $Root "library/$name" }
            $have = [System.IO.File]::ReadAllText($destSkill)
            foreach ($cand in 'SKILL.md', 'SKILL.windows.md') {
              $c = Join-Path $src $cand
              if ((Test-Path $c) -and [System.IO.File]::ReadAllText($c).Replace('{{AGENT_SKILLS_ROOT}}', $Root) -ceq $have) { $adopt = $true }
            }
          } catch {}
        }
        if (-not $adopt) {
          Write-Host "  - ${name}: skipped, you already have your own skill with this name"
          continue
        }
      }
      if ($DryRun) { Write-Host "  + $name ($($row.kind))"; continue }
      try {
        $source = if ($row.kind -eq 'remote') { Get-RemoteSkill $row } else { Join-Path $Root "library/$name" }
        if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
        Copy-Item -Recurse -Path $source -Destination $dest
        # Some skills ship a Windows version of SKILL.md: use it on Windows, drop it elsewhere
        $winSkill = Join-Path $dest 'SKILL.windows.md'
        if (Test-Path $winSkill) {
          if ([System.Environment]::OSVersion.Platform -eq 'Win32NT') { Move-Item -Force $winSkill (Join-Path $dest 'SKILL.md') }
          else { Remove-Item -Force $winSkill }
        }
        # Skills that need to know where this library is (library-router)
        $skillFile = Join-Path $dest 'SKILL.md'
        if (-not (Test-Path $skillFile)) { throw "its SKILL.md is missing after copying" }
        $skillText = [System.IO.File]::ReadAllText($skillFile)
        if ($skillText.Contains('{{AGENT_SKILLS_ROOT}}')) {
          [System.IO.File]::WriteAllText($skillFile, $skillText.Replace('{{AGENT_SKILLS_ROOT}}', $Root), (New-Object System.Text.UTF8Encoding $false))
        }
      } catch {
        Write-Warning "Couldn't install ${name}: $_"
        if ((Test-Path $dest) -and -not (Test-Path (Join-Path $dest 'SKILL.md'))) { Remove-Item -Recurse -Force $dest -ErrorAction SilentlyContinue }
        continue
      }
      if (-not $managed.Contains($name)) { $managed.Add($name) }
      # Record it straight away, so a later failure can't leave installed skills unrecorded
      Set-Managed $dir $managed.ToArray()
      Write-Host "  + $name"
    }
  }
  if (-not $DryRun) { Set-Managed $dir $managed.ToArray() }
  Write-Host "  $($managed.Count) skills from this library installed here"
}

if ($Reset -or $agentWant.Count -or $agentDrop.Count) {
  foreach ($dir in $AgentDirs) {
    Write-Host $dir
    $managed = [System.Collections.Generic.List[string]]::new()
    foreach ($n in (Get-Managed $dir)) { $managed.Add($n) }
    $added = 0; $updated = 0; $removed = 0

    $dropFiles = @()
    if ($Reset -or $agentDrop -contains 'all') { $dropFiles = $managed.ToArray() }
    elseif ($agentDrop.Count) { $dropFiles = @(Expand-Agents $agentDrop | ForEach-Object { Get-AgentFile $dir $_ }) }
    foreach ($file in $dropFiles) {
      if (-not $managed.Contains($file)) { continue }
      if (-not $DryRun) { Remove-Item -Force (Join-Path $dir $file) -ErrorAction SilentlyContinue; [void]$managed.Remove($file) }
      $removed++
    }

    if ($agentWant.Count) {
      if (-not $DryRun) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
      $wanted = @(Expand-Agents $agentWant)
      foreach ($row in $wanted) {
        $file = Get-AgentFile $dir $row
        $dest = Join-Path $dir $file
        if ((Test-Path $dest) -and -not $managed.Contains($file)) {
          Write-Host "  - ${file}: skipped, you already have your own agent with this name"
          continue
        }
        if (Test-Path $dest) { $updated++ } else { $added++ }
        if ($DryRun) { continue }
        Copy-Item -Force -Path (Get-AgentSource $dir $row) -Destination $dest
        if (-not $managed.Contains($file)) { $managed.Add($file) }
      }
      # core and all are whole sets: drop agents this script installed that are not in them
      if ($agentWant -contains 'all' -or $agentWant -contains 'core') {
        $current = @{}; foreach ($row in $wanted) { $current[(Get-AgentFile $dir $row)] = 1 }
        foreach ($file in @($managed.ToArray())) {
          if ($current.ContainsKey($file)) { continue }
          if (-not $DryRun) { Remove-Item -Force (Join-Path $dir $file) -ErrorAction SilentlyContinue; [void]$managed.Remove($file) }
          $removed++
        }
      }
    }
    if ($added -or $updated -or $removed) { Write-Host "  agents: +$added new, $updated refreshed, -$removed removed" }
    if (-not $DryRun -and (Test-Path $dir)) { Set-Managed $dir $managed.ToArray() }
    Write-Host "  $($managed.Count) agents installed here"
  }
}

if ($SetupRea) {
  $reaArgs = @('--yes', "rea-agents@$ReaVersion", 'setup', '--skill=false')
  Write-Host ''
  Write-Host "REA setup: npx $($reaArgs -join ' ')"
  Write-Host '  (registers the REA MCP server; the reverse-engineer-anything skill comes from this library)'
  if ($DryRun) {
    Write-Host '  dry run: not running it'
  } elseif (-not (Get-Command node -ErrorAction SilentlyContinue) -or -not (Get-Command npx -ErrorAction SilentlyContinue)) {
    Write-Warning 'REA needs Node.js 22.23.4+, 24.22.1+ or 26.12.1+ (https://nodejs.org). Install it, then run .\install.ps1 -SetupRea again.'
  } else {
    $v = [version]((node -p 'process.versions.node').Trim())
    $ok = ($v.Major -eq 22 -and $v -ge [version]'22.23.4') -or ($v.Major -eq 24 -and $v -ge [version]'24.22.1') -or ($v -ge [version]'26.12.1')
    if (-not $ok) {
      Write-Warning "REA needs Node.js 22.23.4+, 24.22.1+ or 26.12.1+; you have $v. Update Node, then run .\install.ps1 -SetupRea again."
    } else {
      & npx @reaArgs
    }
  }
  $hasSkill = $false
  foreach ($dir in $Dirs) { if ((Get-Managed $dir) -contains 'reverse-engineer-anything') { $hasSkill = $true } }
  if (-not $hasSkill -and -not $DryRun) { Write-Host '  Note: the REA skill isn''t installed. Add it with .\install.ps1 -Add reverse-engineer-anything' }
}

if ($SetupGraphify) {
  Write-Host ''
  Write-Host 'Graphify setup: installing the graphifyy package (the graphify skill runs it)'
  if ($DryRun) {
    Write-Host '  dry run: not installing'
  } elseif (Get-Command uv -ErrorAction SilentlyContinue) {
    & uv tool install --upgrade graphifyy
  } elseif (Get-Command pipx -ErrorAction SilentlyContinue) {
    & pipx install --force graphifyy
  } elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -m pip install --user --upgrade graphifyy
  } elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python -m pip install --user --upgrade graphifyy
  } else {
    Write-Warning 'Graphify needs Python 3.10+ (https://www.python.org/downloads/). Install it, then run .\install.ps1 -SetupGraphify again.'
  }
}

if ($SetupAgentDesktop) {
  Write-Host ''
  Write-Host "agent-desktop setup: npm install -g agent-desktop@$AgentDesktopVersion"
  Write-Host '  (the CLI and MCP server the agent-desktop skill drives)'
  if ($DryRun) {
    Write-Host '  dry run: not installing'
  } elseif (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-Warning 'agent-desktop needs Node.js 18+ (https://nodejs.org). Install it, then run .\install.ps1 -SetupAgentDesktop again.'
  } else {
    & npm install -g "agent-desktop@$AgentDesktopVersion"
    if ($LASTEXITCODE -ne 0) {
      Write-Warning 'npm install failed; see the messages above.'
    } else {
      & agent-desktop status
      $mcpCmd = 'claude mcp add --scope user agent-desktop -- cmd /c agent-desktop mcp'
      if ($Target -ne 'codex' -and (Get-Command claude -ErrorAction SilentlyContinue)) {
        # Run through cmd so PowerShell can't swallow the "--" before the server command
        & cmd.exe /d /c 'claude mcp get agent-desktop >nul 2>&1'
        if ($LASTEXITCODE -eq 0) {
          Write-Host '  Claude Code: agent-desktop is already connected'
        } else {
          & cmd.exe /d /c $mcpCmd
          if ($LASTEXITCODE -eq 0) { Write-Host '  Claude Code: connected agent-desktop as an MCP server' }
          else { Write-Warning "Couldn't connect it to Claude Code. Run this yourself: $mcpCmd" }
        }
      } elseif ($Target -ne 'codex') {
        Write-Host "  Claude Code isn't on PATH. When it is, run: $mcpCmd"
      }
      Write-Host '  Claude desktop app: Settings > Developer > Edit Config; Codex: ~/.codex/config.toml.'
      Write-Host '  See tools/SETUP.md (PC control) for the exact lines.'
    }
  }
}

if ($SetupCentralBrain) {
  # Windows PowerShell 5.1 turns a native command's stderr into a terminating error under 'Stop'
  # when it's redirected (the python, git and hook checks below), so keep going on errors here
  $ErrorActionPreference = 'Continue'
  Write-Host ''
  Write-Host 'Central brain setup: your Obsidian vault as the shared memory of Claude Code and Codex'
  $onWindows = ($env:OS -eq 'Windows_NT')
  $brainDir = if ($BrainDir) { $BrainDir } elseif ($env:CENTRALBRAIN_DIR) { $env:CENTRALBRAIN_DIR } else { Join-Path (Join-Path $HOME 'Documents') 'centralbrain' }
  $brainDir = [System.IO.Path]::GetFullPath($brainDir)
  $brainHome = Join-Path $claudeHome 'centralbrain'
  $utf8 = New-Object System.Text.UTF8Encoding $false   # no BOM: Claude Code can't read JSON that starts with one
  $markStart = '<!-- centralbrain:start -->'
  $markEnd = '<!-- centralbrain:end -->'
  $vaultFwd = $brainDir -replace '\\', '/'
  $brainBlock = @"
$markStart
## Central brain
My central brain is the Obsidian vault at ``$vaultFwd`` (a git repo). It holds my projects, repos, past AI sessions, clients, tools and knowledge, so you don't need old chats.
- Before you answer about my past work, projects, clients, tools or decisions, read ``70 Maps/Now.md`` there, then the notes you need (search file names and ``aliases``). Don't ask me to re-explain what the brain already says.
- When you write to the brain, follow the vault's ``AGENTS.md``.
- When a session has real work or decisions, save it to the brain before you finish (brain-save skill, or AGENTS.md "Save a session") and tell me in one line what you saved.
$markEnd

"@ -replace "`r`n", "`n"
  function Set-BrainBlock([string]$Path) {
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Path) | Out-Null
    $old = if (Test-Path $Path) { [System.IO.File]::ReadAllText($Path) } else { '' }
    $pattern = [regex]::Escape($markStart) + '(?s).*?' + [regex]::Escape($markEnd) + '\r?\n?'
    if ([regex]::IsMatch($old, $pattern)) { $new = [regex]::Replace($old, $pattern, { param($m) $brainBlock }) }
    elseif ($old.Trim()) { $new = $old.TrimEnd("`r", "`n") + "`n`n" + $brainBlock }
    else { $new = $brainBlock }
    if ($new -ne $old) { [System.IO.File]::WriteAllText($Path, $new, $utf8) }
  }

  if ($DryRun) {
    Write-Host "  dry run: would clone or update $brainDir and set up the hooks in $brainHome"
  } elseif (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Warning 'The central brain needs Git (https://git-scm.com/download/win). Install it, then run .\install.ps1 -SetupCentralBrain again.'
  } else {
    # 1. The vault: clone it, or update the clone you have
    $vaultOk = $true
    if (Test-Path (Join-Path $brainDir '.git')) {
      Write-Host "  vault: updating $brainDir"
      & git -C $brainDir pull --ff-only -q
      if ($LASTEXITCODE -ne 0) { Write-Warning "git pull failed in $brainDir; sort it out there (git status). Carrying on with the local copy." }
    } elseif ((Test-Path $brainDir) -and (Get-ChildItem -Force $brainDir | Select-Object -First 1)) {
      Write-Warning "$brainDir exists but isn't a git clone, so it won't sync. Carrying on with it."
    } else {
      Write-Host "  vault: cloning $BrainRepo into $brainDir (a GitHub sign-in window may open)"
      & git clone -q $BrainRepo $brainDir
      if ($LASTEXITCODE -ne 0) {
        $vaultOk = $false
        Write-Warning "Couldn't clone $BrainRepo. Check the address and that you can open it on GitHub, then run .\install.ps1 -SetupCentralBrain again."
      }
    }
    if ($vaultOk -and -not (Test-Path (Join-Path $brainDir 'AGENTS.md'))) {
      Write-Warning "$brainDir has no AGENTS.md (the vault rules). The hooks stay quiet until it does."
    }

    if ($vaultOk) {
      # 2. Hook script and its settings
      New-Item -ItemType Directory -Force -Path $brainHome | Out-Null
      $hookScript = Join-Path $brainHome 'brain-hook.ps1'
      Copy-Item (Join-Path $Root 'tools/centralbrain/brain-hook.ps1') $hookScript -Force
      Copy-Item (Join-Path $Root 'tools/centralbrain/brain_hook.py') (Join-Path $brainHome 'brain_hook.py') -Force   # backfill and chat import
      $cfgPath = Join-Path $brainHome 'config.json'
      $cfg = [ordered]@{ vault = $brainDir; autosave = (-not $NoAutoSave); model = 'sonnet'; min_prompts = 3; codex = $true }
      if (Test-Path $cfgPath) {
        try {
          $oldCfg = [System.IO.File]::ReadAllText($cfgPath) | ConvertFrom-Json
          foreach ($k in 'model', 'min_prompts', 'codex') { if ($null -ne $oldCfg.$k) { $cfg[$k] = $oldCfg.$k } }
        } catch {}
      }
      [System.IO.File]::WriteAllText($cfgPath, (ConvertTo-Json -InputObject $cfg), $utf8)
      Write-Host ("  config: {0} (auto-save {1})" -f $cfgPath, $(if ($cfg.autosave) { 'on' } else { 'off' }))

      # 3. Claude Code hooks in settings.json (SessionStart loads the brain, SessionEnd saves it)
      if ($Target -ne 'codex') {
        $settingsPath = Join-Path $claudeHome 'settings.json'
        $settings = $null
        try {
          if (Test-Path $settingsPath) {
            $raw = [System.IO.File]::ReadAllText($settingsPath)
            if ($raw.Trim()) { $settings = $raw | ConvertFrom-Json }
            Copy-Item $settingsPath "$settingsPath.bak-centralbrain" -Force
          }
          if ($null -eq $settings) { $settings = New-Object PSObject }
          if (-not $settings.PSObject.Properties['hooks']) { $settings | Add-Member -NotePropertyName hooks -NotePropertyValue (New-Object PSObject) }
          $exe = if ($onWindows) { 'powershell.exe' } else { 'pwsh' }
          $hookCmd = $exe + ' -NoProfile -ExecutionPolicy Bypass -File "' + ($hookScript -replace '\\', '/') + '"'
          $events = @(
            @{ Name = 'SessionStart'; Arg = 'start'; Matcher = 'startup|resume|clear|compact'; Timeout = 30 },
            @{ Name = 'SessionEnd'; Arg = 'end'; Matcher = ''; Timeout = 60 })
          foreach ($ev in $events) {
            $hookGroups = New-Object System.Collections.ArrayList
            if ($settings.hooks.PSObject.Properties[$ev.Name]) {
              foreach ($g in @($settings.hooks.($ev.Name))) {
                if ((ConvertTo-Json -InputObject $g -Depth 20 -Compress) -notmatch 'centralbrain/brain') { [void]$hookGroups.Add($g) }
              }
            }
            $group = [ordered]@{}
            if ($ev.Matcher) { $group.matcher = $ev.Matcher }
            $group.hooks = @([pscustomobject][ordered]@{ type = 'command'; command = "$hookCmd -Event $($ev.Arg)"; timeout = $ev.Timeout })
            [void]$hookGroups.Add([pscustomobject]$group)
            $settings.hooks | Add-Member -NotePropertyName $ev.Name -NotePropertyValue $hookGroups.ToArray() -Force
          }
          # Windows PowerShell 5.1 would write some arrays as {"value":[...],"Count":n} without this
          if ($PSVersionTable.PSVersion.Major -lt 6) { Remove-TypeData System.Array -ErrorAction SilentlyContinue }
          [System.IO.File]::WriteAllText($settingsPath, (ConvertTo-Json -InputObject $settings -Depth 32), $utf8)
          Write-Host "  Claude Code: SessionStart and SessionEnd hooks added to $settingsPath"
        } catch {
          Write-Warning "Couldn't update $settingsPath ($_). Add the hooks by hand: see tools/SETUP.md (Central brain)."
        }
        Set-BrainBlock (Join-Path $claudeHome 'CLAUDE.md')
        Write-Host "  Claude Code: brain block in $(Join-Path $claudeHome 'CLAUDE.md')"
      }
      if ($Target -ne 'claude') {
        Set-BrainBlock (Join-Path $codexHome 'AGENTS.md')
        Write-Host "  Codex: brain block in $(Join-Path $codexHome 'AGENTS.md')"
      }
      if ($onWindows) {
        [Environment]::SetEnvironmentVariable('CENTRALBRAIN_DIR', $brainDir, 'User')
        $env:CENTRALBRAIN_DIR = $brainDir
        Write-Host "  CENTRALBRAIN_DIR = $brainDir (user environment variable, for skills and other tools)"
      }

      # 4. What the vault scripts and the auto-save need
      $py = $null
      foreach ($c in 'py', 'python', 'python3') {
        if (Get-Command $c -ErrorAction SilentlyContinue) {
          & $c -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" 2>$null
          if ($LASTEXITCODE -eq 0) { $py = $c; break }
        }
      }
      if (-not $py) {
        Write-Warning 'Python 3 not found. Agents can still use the brain, but the maps and checks in .tools need it: https://www.python.org/downloads/ (tick "Add python.exe to PATH").'
      } else {
        & $py -c "import yaml" 2>$null
        if ($LASTEXITCODE -ne 0) {
          Write-Host "  installing PyYAML for the vault scripts ($py -m pip install --user pyyaml)"
          & $py -m pip install --user -q pyyaml
        }
        Write-Host "  Python: $py (vault maps and checks)"
      }
      $gitEmail = (& git -C $brainDir config user.email) 2>$null
      if (-not $gitEmail) {
        Write-Warning 'git has no user.email, so the hooks and the Obsidian Git plugin can''t commit. Set it: git config --global user.name "Your Name"; git config --global user.email you@example.com'
      }
      if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
        Write-Host '  Claude Code is not on PATH, so sessions are committed and pushed but not auto-saved as notes. Install Claude Code to turn that on.'
      }

      # 5. Quick test of the start hook
      if ($Target -ne 'codex' -and (Test-Path (Join-Path $brainDir 'AGENTS.md'))) {
        $exe = if ($onWindows) { 'powershell.exe' } else { 'pwsh' }
        $out = & $exe -NoProfile -ExecutionPolicy Bypass -File $hookScript -Event start 2>$null | Out-String
        if ($out -match 'Central brain') { Write-Host ("  test: the start hook loads the brain ({0} characters of context)" -f $out.Length) }
        else { Write-Warning "test: the start hook printed nothing useful; see $(Join-Path $brainHome 'hook.log')" }
      }

      Write-Host ''
      Write-Host '  Next, in Obsidian: Open folder as vault > choose the folder above. Then Settings > Community plugins >'
      Write-Host '  turn on community plugins > Browse > install and enable "Git" (by Vinzent). In its settings: Pull on'
      Write-Host '  startup on, Auto commit-and-sync and Auto pull intervals 10. Full guide: 60 Guides/Central brain setup.md in the vault.'
    }
  }
}

Write-Host ''
Write-Host 'Done. Restart Claude Code / Codex to pick up the changes.'
Write-Host 'Every installed skill and agent adds its description to each session, so keep the active set lean.'
