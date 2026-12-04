<#
.SYNOPSIS
  Central brain hooks for Claude Code on Windows (Windows PowerShell 5.1 or PowerShell 7).

.DESCRIPTION
  Installed by agent-skills: .\install.ps1 -SetupCentralBrain. Lives in ~/.claude/centralbrain/
  next to config.json (vault path and settings), queue/ and hook.log.

  -Event start   SessionStart hook. Pulls the vault, prints 70 Maps/Now.md so Claude starts with
                 the brain in context, retries saves that got stuck, and queues finished Codex
                 sessions (~/.codex/sessions) so they are saved too.
  -Event end     SessionEnd hook. Queues this session and starts a detached worker, then returns
                 at once (SessionEnd hooks only get a few seconds).
  -Event worker  Internal. Commits and pushes vault changes; if the session had real work and
                 isn't saved yet, runs a headless `claude -p` that files it into the brain
                 (AGENTS.md "Save a session"), then pushes.
  -Event backfill [-Days 90] [-Max N] [-List] [-Yes]
                 Saves past chats one at a time: Claude Code and Codex sessions on this PC from the
                 last N days, plus chats imported into 05 Raw/chats. Runs brain_hook.py (Python).
  -Event import -Path <export.zip>
                 Puts a claude.ai or ChatGPT data export into 05 Raw/chats (one file per chat, keys
                 and emails redacted), for the backfill to file. Runs brain_hook.py (Python).

  Nothing here sends data anywhere except git push to the user's own vault remote and the
  headless Claude run on the user's own Claude account.
#>
param(
  [ValidateSet('start', 'end', 'worker', 'backfill', 'import')][string]$Event = 'start',
  [string]$Id = '',
  [int]$Days = 90,
  [int]$Max = 0,
  [switch]$List,
  [switch]$Yes,
  [string]$Path = ''
)
$ErrorActionPreference = 'Continue'
# The headless saver runs Claude Code too; its own hooks must do nothing.
if ($env:CENTRALBRAIN_SAVER -eq '1') { exit 0 }

$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$ConfigPath = Join-Path $Here 'config.json'
$QueueDir = Join-Path $Here 'queue'
$WorkDir = Join-Path $Here 'work'
$LogPath = Join-Path $Here 'hook.log'
$OnWindows = ($env:OS -eq 'Windows_NT')

function Write-Log([string]$msg) {
  try { Add-Content -Path $LogPath -Value ('{0} {1} {2}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Event, $msg) -Encoding UTF8 } catch {}
}

$cfg = @{
  vault       = (Join-Path (Join-Path $HOME 'Documents') 'centralbrain')
  autosave    = $true
  model       = 'sonnet'
  min_prompts = 3
  codex       = $true
}
if (Test-Path $ConfigPath) {
  try {
    $j = Get-Content $ConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($p in $j.PSObject.Properties) { $cfg[$p.Name] = $p.Value }
  } catch { Write-Log "config.json unreadable: $_" }
}
$Vault = [string]$cfg.vault

function Invoke-Git([string[]]$GitArgs, [int]$TimeoutSec = 30) {
  $env:GIT_TERMINAL_PROMPT = '0'
  $psi = New-Object System.Diagnostics.ProcessStartInfo
  $psi.FileName = 'git'
  $psi.Arguments = ($GitArgs | ForEach-Object { if ($_ -match '[\s"]') { '"' + ($_ -replace '"', '\"') + '"' } else { $_ } }) -join ' '
  $psi.WorkingDirectory = $Vault
  $psi.UseShellExecute = $false
  $psi.RedirectStandardOutput = $true
  $psi.RedirectStandardError = $true
  $psi.CreateNoWindow = $true
  try { $p = [System.Diagnostics.Process]::Start($psi) } catch { Write-Log "git not runnable: $_"; return $null }
  $out = $p.StandardOutput.ReadToEndAsync()
  $err = $p.StandardError.ReadToEndAsync()
  if (-not $p.WaitForExit($TimeoutSec * 1000)) {
    try { $p.Kill() } catch {}
    Write-Log "git $($psi.Arguments) timed out"
    return $null
  }
  if ($p.ExitCode -ne 0) { Write-Log ("git {0} failed: {1}" -f $psi.Arguments, $err.Result.Trim()) }
  return [pscustomobject]@{ Code = $p.ExitCode; Out = $out.Result }
}

function Sync-Vault([string]$Message) {
  $s = Invoke-Git @('status', '--porcelain') 20
  if ($s -and $s.Out.Trim()) {
    $null = Invoke-Git @('add', '-A') 60
    $null = Invoke-Git @('commit', '-q', '-m', $Message) 60
  }
  $p = Invoke-Git @('push', '-q') 90
  if ($p -and $p.Code -ne 0) {
    $null = Invoke-Git @('pull', '--no-rebase', '-q') 90
    $null = Invoke-Git @('push', '-q') 90
  }
}

function Start-Detached([string]$WorkerArgs) {
  $exe = (Get-Process -Id $PID).Path
  if ($OnWindows) {
    $cmd = '"' + $exe + '" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $PSCommandPath + '" ' + $WorkerArgs
    try {
      # Created through WMI, so it isn't tied to Claude Code's process and survives its exit
      $si = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ ShowWindow = [uint16]0 }
      $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; CurrentDirectory = $Here; ProcessStartupInformation = $si }
      if ($r.ReturnValue -eq 0) { return }
      Write-Log "WMI start returned $($r.ReturnValue)"
    } catch { Write-Log "WMI start failed: $_" }
    Start-Process -FilePath $exe -ArgumentList ('-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $PSCommandPath + '" ' + $WorkerArgs) -WindowStyle Hidden
  } else {
    Start-Process -FilePath 'nohup' -ArgumentList ('"' + $exe + '" -NoProfile -File "' + $PSCommandPath + '" ' + $WorkerArgs) -RedirectStandardOutput '/dev/null' -RedirectStandardError (Join-Path $WorkDir 'nohup.err')
  }
}

function Add-Queue([string]$SessionId, [string]$Transcript, [string]$Cwd, [string]$Origin) {
  New-Item -ItemType Directory -Force -Path $QueueDir | Out-Null
  $safe = ($SessionId -replace '[^A-Za-z0-9_.-]', '_')
  $job = [ordered]@{ session_id = $SessionId; transcript = $Transcript; cwd = $Cwd; origin = $Origin; queued = (Get-Date -Format 'o') }
  $job | ConvertTo-Json | Set-Content -Path (Join-Path $QueueDir "$safe.json") -Encoding UTF8
  return $safe
}

# Claude Code and Codex transcripts (JSONL) -> plain "USER: / ASSISTANT:" text. Returns the number of real user prompts.
function Convert-Transcript([string]$Path, [string]$OutPath) {
  $sb = New-Object System.Text.StringBuilder
  $prompts = 0
  foreach ($line in [System.IO.File]::ReadLines($Path)) {
    if ($line.Length -lt 20 -or $line -notmatch '"role"\s*:\s*"(user|assistant)"') { continue }
    if ($line -match '"tool_result"' -and $line -notmatch '"type"\s*:\s*"text"') { continue }
    try { $o = $line | ConvertFrom-Json } catch { continue }
    if ($o.isSidechain -or $o.isMeta) { continue }
    $m = $null
    if ($o.message -and $o.message.role) { $m = $o.message }           # Claude Code
    elseif ($o.payload -and $o.payload.role) { $m = $o.payload }       # Codex rollout
    elseif ($o.role) { $m = $o }
    if (-not $m -or ($m.role -ne 'user' -and $m.role -ne 'assistant')) { continue }
    $texts = @()
    if ($m.content -is [string]) { $texts += $m.content }
    else {
      foreach ($c in @($m.content)) {
        if ($c -and ($c.type -eq 'text' -or $c.type -eq 'input_text' -or $c.type -eq 'output_text') -and $c.text) { $texts += [string]$c.text }
      }
    }
    $text = [regex]::Replace(($texts -join "`n"), '(?s)<system-reminder>.*?</system-reminder>', '').Trim()
    if (-not $text) { continue }
    if ($m.role -eq 'user') {
      if ($text -match '^<(environment_context|user_instructions|permissions|local-command|command-message|command-name)' -or $text -match '^# AGENTS\.md instructions') { continue }
      $prompts++
      $label = 'USER'
    } else { $label = 'ASSISTANT' }
    if ($text.Length -gt 3000) { $text = $text.Substring(0, 3000) + ' [...]' }
    [void]$sb.AppendLine("${label}: $text")
    [void]$sb.AppendLine()
  }
  $all = $sb.ToString()
  if ($all.Length -gt 150000) { $all = $all.Substring(0, 30000) + "`n[... middle of the conversation cut ...]`n`n" + $all.Substring($all.Length - 120000) }
  [System.IO.File]::WriteAllText($OutPath, $all, (New-Object System.Text.UTF8Encoding $false))
  return $prompts
}

# When a transcript started (its first timestamp) and was last written, as 'YYYY-MM-DD HH:MM UTC'.
function Get-TranscriptDates([string]$Transcript) {
  $started = 'unknown'; $last = 'unknown'
  try {
    $i = 0
    foreach ($line in [System.IO.File]::ReadLines($Transcript)) {
      if ($line -match '"timestamp"\s*:\s*"(\d{4}-\d\d-\d\d)T(\d\d:\d\d)') { $started = "$($Matches[1]) $($Matches[2]) UTC"; break }
      $i++
      if ($i -gt 200) { break }
    }
    $last = (Get-Item $Transcript).LastWriteTimeUtc.ToString('yyyy-MM-dd HH:mm') + ' UTC'
  } catch {}
  return @($started, $last)
}

function Invoke-Saver($job, [string]$TextPath, [string]$SafeId) {
  $origin = [string]$job.origin
  $today = Get-Date -Format 'yyyy-MM-dd'
  $dates = Get-TranscriptDates ([string]$job.transcript)
  $prompt = @"
You are saving a finished AI session into the user's central brain. You are already in the vault folder: run git and python commands directly, without cd.
1. Read AGENTS.md and follow its procedure "Save a session" exactly, including the maps, the check, git commit and git push.
2. The session's conversation is in this plain-text file: $TextPath
   Session id: $($job.session_id). Origin: $origin. Its working folder: $($job.cwd). Started: $($dates[0]). Last active: $($dates[1]). Today: $today.
   Name and date the session note by when it started, not by today.
3. If 30 Sessions already has a note with this session_id (or clearly the same conversation), update that note instead of creating a new one.
4. Write the full work record that procedure asks for: the prompts note (every message the user wrote, verbatim and redacted, with its result and quality tags), one 32 Outputs note per deliverable with its status (shipped / partial / failed / abandoned), one 34 Issues note per failure, bug, blocker or mistake (the agent's own included) with cause, fix and lesson, the 25 Code notes for code that changed, and 36 Lessons when a lesson repeats or is new. Be specific (files, commits, numbers) and honest.
5. If the conversation has no real work, decisions or useful information (greetings, a single quick question), change nothing and stop.
6. You are running unattended: never ask questions. Never write secrets: record "a credential (what) appears in (where) - rotate it" instead.
"@
  $out = Join-Path $WorkDir "$SafeId.out.txt"
  $env:CENTRALBRAIN_SAVER = '1'
  $global:OutputEncoding = New-Object System.Text.UTF8Encoding $false
  $tools = 'Read,Write,Edit,Glob,Grep,Bash(git *),Bash(python *),Bash(python3 *),Bash(py *)'
  Push-Location $Vault
  try {
    $prompt | & claude -p --model ([string]$cfg.model) --permission-mode acceptEdits --allowedTools $tools --add-dir $WorkDir *> $out
    Write-Log "saver for $SafeId exited $LASTEXITCODE"
  } catch { Write-Log "saver for $SafeId failed: $_" }
  finally { Pop-Location; $env:CENTRALBRAIN_SAVER = $null }
}

# ---------------------------------------------------------------------------------------------
if ($Event -eq 'backfill' -or $Event -eq 'import') {
  # Both run interactively from a terminal; the code is in brain_hook.py next to this script.
  $pyFile = Join-Path $Here 'brain_hook.py'
  if (-not (Test-Path $pyFile)) { Write-Host "brain_hook.py is missing from $Here. Run the agent-skills installer with -SetupCentralBrain again."; exit 1 }
  $py = $null
  foreach ($c in 'py', 'python', 'python3') {
    if (Get-Command $c -ErrorAction SilentlyContinue) {
      & $c -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" 2>$null
      if ($LASTEXITCODE -eq 0) { $py = $c; break }
    }
  }
  if (-not $py) { Write-Host 'Python 3 is needed for this: https://www.python.org/downloads/ (tick "Add python.exe to PATH").'; exit 1 }
  if ($Event -eq 'import') {
    if (-not $Path) { Write-Host 'Give the export file: -Path "C:\Users\you\Downloads\data-....zip"'; exit 1 }
    & $py -I -X utf8 $pyFile import-chats $Path --days $Days
  } else {
    $a = @('backfill', '--days', $Days, '--max', $Max)
    if ($List) { $a += '--list' }
    if ($Yes) { $a += '--yes' }
    & $py -I -X utf8 $pyFile @a
  }
  exit $LASTEXITCODE
}

if ($Event -eq 'end') {
  try {
    $in = [Console]::In.ReadToEnd() | ConvertFrom-Json
    if (-not $in.session_id) { exit 0 }
    if (-not (Test-Path (Join-Path $Vault 'AGENTS.md'))) { exit 0 }
    New-Item -ItemType Directory -Force -Path $WorkDir | Out-Null
    $safe = Add-Queue ([string]$in.session_id) ([string]$in.transcript_path) ([string]$in.cwd) 'claude_code'
    Start-Detached "-Event worker -Id $safe"
  } catch { Write-Log "end hook: $_" }
  exit 0
}

if ($Event -eq 'worker') {
  $q = Join-Path $QueueDir "$Id.json"
  $run = Join-Path $QueueDir "$Id.running"
  if (-not (Test-Path $q)) { exit 0 }
  if ((Test-Path $run) -and ((Get-Item $run).LastWriteTime -gt (Get-Date).AddMinutes(-60))) { exit 0 }
  New-Item -ItemType Directory -Force -Path $WorkDir | Out-Null
  Set-Content -Path $run -Value (Get-Date -Format 'o')
  try {
    $job = Get-Content $q -Raw -Encoding UTF8 | ConvertFrom-Json
    Sync-Vault ("brain: changes from session {0}" -f $Id)
    $transcript = [string]$job.transcript
    if ($cfg.autosave -and $transcript -and (Test-Path $transcript)) {
      if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
        Write-Log 'autosave skipped: claude is not on PATH'
      } else {
        $skip = $false
        $sessDir = Join-Path $Vault '30 Sessions'
        $hit = $null
        if (Test-Path $sessDir) { $hit = Get-ChildItem -Path $sessDir -Filter '*.md' | Select-String -SimpleMatch ([string]$job.session_id) -List | Select-Object -First 1 }
        if ($hit -and ((Get-Item $hit.Path).LastWriteTime -gt (Get-Item $transcript).LastWriteTime.AddMinutes(-10))) {
          $skip = $true
          Write-Log "$Id already saved in $($hit.Path)"
        }
        if (-not $skip) {
          $txt = Join-Path $WorkDir "$Id.txt"
          $n = Convert-Transcript $transcript $txt
          if ($n -lt [int]$cfg.min_prompts) {
            Write-Log ("{0}: {1} prompts, below min_prompts; not saved" -f $Id, $n)
          } else {
            $null = Invoke-Git @('pull', '--no-rebase', '-q') 90
            Invoke-Saver $job $txt $Id
            Sync-Vault ("brain: auto-save session {0}" -f $Id)
          }
          Remove-Item $txt -ErrorAction SilentlyContinue
        }
      }
    }
    Remove-Item $q -ErrorAction SilentlyContinue
  } catch { Write-Log "worker ${Id}: $_" }
  finally { Remove-Item $run -ErrorAction SilentlyContinue }
  exit 0
}

# ---- start ----------------------------------------------------------------------------------
try { [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false } catch {}
if (-not (Test-Path (Join-Path $Vault 'AGENTS.md'))) {
  Write-Output "Central brain: no vault at $Vault yet (run agent-skills install.ps1 -SetupCentralBrain)."
  exit 0
}
$null = Invoke-Git @('pull', '--ff-only', '-q') 15
$nowPath = Join-Path (Join-Path $Vault '70 Maps') 'Now.md'
$now = ''
if (Test-Path $nowPath) { $now = Get-Content $nowPath -Raw -Encoding UTF8 }
$now = [regex]::Replace($now, '(?s)^\s*---.*?\r?\n---\s*\r?\n', '')
if ($now.Length -gt 7500) { $now = $now.Substring(0, 7500) + "`n[... cut: read the full file]" }
$vaultFwd = $Vault -replace '\\', '/'
Write-Output @"
# Central brain
The user's central brain is the Obsidian vault at $vaultFwd (a git repo). It holds their projects, repos, past AI sessions, clients, tools and knowledge, and it replaces re-reading old chats.
- Before asking about past work, look it up there: the project's note in 10 Projects, then its links. Vault rules: AGENTS.md at the vault root.
- When this session involves real work or decisions, save it to the brain before you finish (brain-save skill, or AGENTS.md "Save a session"), and say in one line what you saved.
Current state (70 Maps/Now.md):

$now
"@

# Retry saves whose worker died, and queue finished Codex sessions.
try {
  if (Test-Path $QueueDir) {
    $started = 0
    foreach ($f in Get-ChildItem -Path $QueueDir -Filter '*.json') {
      if ($started -ge 2) { break }
      $id = $f.BaseName
      $run = Join-Path $QueueDir "$id.running"
      if ($f.LastWriteTime -gt (Get-Date).AddMinutes(-20)) { continue }
      if ((Test-Path $run) -and ((Get-Item $run).LastWriteTime -gt (Get-Date).AddMinutes(-60))) { continue }
      New-Item -ItemType Directory -Force -Path $WorkDir | Out-Null
      Start-Detached "-Event worker -Id $id"
      $started++
    }
  }
  $codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
  $codexSessions = Join-Path $codexHome 'sessions'
  if ($cfg.autosave -and $cfg.codex -and (Test-Path $codexSessions)) {
    $stamp = Join-Path $Here 'codex-scan.txt'
    $cutoff = (Get-Date).AddMinutes(-30)
    if (-not (Test-Path $stamp)) {
      Set-Content -Path $stamp -Value ($cutoff.ToString('o'))    # first run: start from now, no backfill
    } else {
      $last = [datetime]::Parse((Get-Content $stamp -Raw).Trim(), $null, [System.Globalization.DateTimeStyles]::RoundtripKind)
      $new = Get-ChildItem -Path $codexSessions -Recurse -Filter 'rollout-*.jsonl' |
        Where-Object { $_.LastWriteTime -gt $last -and $_.LastWriteTime -le $cutoff } | Sort-Object LastWriteTime | Select-Object -First 5
      New-Item -ItemType Directory -Force -Path $WorkDir | Out-Null
      foreach ($f in $new) {
        $uuid = if ($f.BaseName -match '([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})') { $Matches[1] } else { $f.BaseName }
        $safe = Add-Queue "codex-$uuid" $f.FullName '' 'codex'
        Start-Detached "-Event worker -Id $safe"
      }
      $next = if ($new) { ($new | Select-Object -Last 1).LastWriteTime } else { $cutoff }
      Set-Content -Path $stamp -Value ($next.ToString('o'))
    }
  }
} catch { Write-Log "start housekeeping: $_" }
exit 0
