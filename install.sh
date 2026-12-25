#!/usr/bin/env bash
# Install skills from this library into Claude Code (~/.claude/skills) and
# Codex (~/.agents/skills), and agents (The Agency + claude-ads) into
# ~/.claude/agents and ~/.codex/agents. Run ./install.sh --help for options.
#
# Only skills and agents this script installed are ever replaced or removed:
# it keeps a list of them in each folder (.agent-skills-managed), so your own
# skills and agents are left alone.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
INDEX="$ROOT/index.tsv"
CORE="$ROOT/profiles/core.txt"
REQUIRES="$ROOT/profiles/requires.tsv"
AGENT_INDEX="$ROOT/agents/index.tsv"
AGENT_CORE="$ROOT/profiles/agents-core.txt"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
CODEX_DIR="$HOME/.agents/skills"
CLAUDE_AGENTS="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/agents"
CODEX_AGENTS="${CODEX_HOME:-$HOME/.codex}/agents"
MANIFEST=".agent-skills-managed"
# agent-desktop version that --setup-agent-desktop installs; it matches library/agent-desktop.
# Official package: npm agent-desktop (github.com/vercel-labs/agent-desktop).
AGENT_DESKTOP_VERSION="1.4.0"
# REA (Reverse Engineer Anything) version that --setup-rea runs; it matches
# library/reverse-engineer-anything. Official package: npm rea-agents (github.com/morluto/rea).
REA_VERSION="6.8.0"

TARGET="both"
DRY_RUN=0
RESET=0
LIST=""
DO_LIST=0
LIST_AGENTS=""
DO_LIST_AGENTS=0
PROFILE_GIVEN=0
PROFILE_NAME=""
NO_AGENTS=0
SETUP_REA=0
SETUP_GRAPHIFY=0
SETUP_AGENT_DESKTOP=0
SETUP_CENTRALBRAIN=0
BRAIN_REPO="https://github.com/jeiujl/centralbrain.git"
BRAIN_DIR=""
NO_AUTOSAVE=0
WANT=()
DROP=()
AGENT_WANT=()
AGENT_DROP=()

usage() {
  cat <<'EOF'
Usage: ./install.sh [options]

With no options, installs the core skills and the core agents into Claude Code and
Codex. Everything else stays in this folder, and the library-router skill reads the
best skill or agent from it when a task needs one.

Skills
  --profile core|all     Install a whole profile (default: core), with the matching
                         agents (core agents, or all of them)
  --add NAMES            Install skills by name or category, comma-separated
                         (e.g. --add gsap-timeline,motion,seo)
  --remove NAMES         Remove skills (names or categories) this script installed
  --list [CATEGORY]      List skills (* = core) and exit

Agents (The Agency + claude-ads ads agents)
  --agents NAMES         Install agents: core, all, a division or an agent id,
                         comma-separated (e.g. --agents core,ads or --agents all).
                         core and all also remove other agents this script installed
  --no-agents            Don't install agents in this run
  --remove-agents [NAMES]
                         Remove agents this script installed (all if no names)
  --list-agents [DIVISION]
                         List agents and exit

REA (Reverse Engineer Anything)
  --setup-rea            Also run REA's own setup (npx rea-agents@VERSION setup),
                         which registers its MCP server with your agents. Needs
                         Node.js 22.23.4+, 24.22.1+ or 26.12.1+. Never run by default.

Graphify
  --setup-graphify       Also install the graphifyy Python package that the graphify
                         skill uses (via uv, pipx or pip). Needs Python 3.10+.

agent-desktop (operate desktop apps)
  --setup-agent-desktop  Also install the agent-desktop CLI with npm (pinned version)
                         and connect it to Claude Code as an MCP server. Needs Node.js 18+.

Central brain (your Obsidian vault as every agent's memory)
  --setup-centralbrain   Clone or update the vault, add the Claude Code hooks that load it
                         at the start of a session and save the session at the end, and
                         add the brain rules to ~/.claude/CLAUDE.md and ~/.codex/AGENTS.md.
                         Needs git and Python 3.
  --brain-repo URL       The vault's git repo (default: https://github.com/jeiujl/centralbrain.git)
  --brain-dir DIR        Where the vault lives (default: ~/Documents/centralbrain)
  --no-autosave          Don't save sessions as notes in the background (still commits and pushes)

  --reset                Remove every skill and agent this script installed
  --target claude|codex|both
                         Where to install (default: both)
  --dry-run              Show what would change without changing anything
  -h, --help             Show this help

Skill categories: design motion html frontend backend tokens workflow testing
                  security marketing sales seo ads research learning automation desktop brain writing agents
Agent divisions:  academic design engineering finance game-development gis healthcare
                  marketing paid-media product project-management research sales
                  security spatial-computing specialized support testing ads
EOF
}

split() { echo "$1" | tr ',' '\n' | sed '/^$/d'; }
has_value() { [ $# -gt 1 ] && [ "${2#-}" = "$2" ]; }

while [ $# -gt 0 ]; do
  case "$1" in
    --profile) WANT+=("$2"); PROFILE_GIVEN=1; PROFILE_NAME="$2"; shift 2 ;;
    --add) while read -r n; do WANT+=("$n"); done < <(split "$2"); shift 2 ;;
    --remove) while read -r n; do DROP+=("$n"); done < <(split "$2"); shift 2 ;;
    --agents) while read -r n; do AGENT_WANT+=("$n"); done < <(split "$2"); shift 2 ;;
    --no-agents) NO_AGENTS=1; shift ;;
    --remove-agents)
      if has_value "$@"; then while read -r n; do AGENT_DROP+=("$n"); done < <(split "$2"); shift; else AGENT_DROP+=(all); fi
      shift ;;
    --reset) RESET=1; shift ;;
    --target) TARGET="$2"; shift 2 ;;
    --list) DO_LIST=1; if has_value "$@"; then LIST="$2"; shift; fi; shift ;;
    --list-agents) DO_LIST_AGENTS=1; if has_value "$@"; then LIST_AGENTS="$2"; shift; fi; shift ;;
    --setup-rea) SETUP_REA=1; shift ;;
    --setup-graphify) SETUP_GRAPHIFY=1; shift ;;
    --setup-agent-desktop) SETUP_AGENT_DESKTOP=1; shift ;;
    --setup-centralbrain) SETUP_CENTRALBRAIN=1; shift ;;
    --brain-repo) BRAIN_REPO="$2"; shift 2 ;;
    --brain-dir) BRAIN_DIR="$2"; shift 2 ;;
    --no-autosave) NO_AUTOSAVE=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
done

case "$TARGET" in
  claude) DIRS=("$CLAUDE_DIR"); AGENT_DIRS=("$CLAUDE_AGENTS") ;;
  codex) DIRS=("$CODEX_DIR"); AGENT_DIRS=("$CODEX_AGENTS") ;;
  both) DIRS=("$CLAUDE_DIR" "$CODEX_DIR"); AGENT_DIRS=("$CLAUDE_AGENTS" "$CODEX_AGENTS") ;;
  *) echo "--target must be claude, codex or both" >&2; exit 1 ;;
esac

# The lists may have Windows line endings too, in a clone made before .gitattributes
core_names() { tr -d '\r' < "$CORE" | grep -v '^#' | sed '/^$/d'; }
field() { awk -F'\t' -v n="$1" -v c="$2" '{ sub(/\r$/, "") } NR > 1 && $1 == n { print $c; exit }' "$INDEX"; }

if [ "$DO_LIST" = 1 ]; then
  core="$(core_names)"
  awk -F'\t' -v cat="$LIST" 'NR > 1 && (cat == "" || $3 == cat) { print $1 "\t" $3 }' "$INDEX" |
    while IFS="$(printf '\t')" read -r name cat; do
      mark=" "; echo "$core" | grep -qx "$name" && mark="*"
      printf '%s %-40s %s\n' "$mark" "$name" "$cat"
    done
  exit 0
fi

agent_core_ids() { tr -d '\r' < "$AGENT_CORE" | grep -v '^#' | sed '/^$/d'; }

if [ "$DO_LIST_AGENTS" = 1 ]; then
  awk -F'\t' -v d="$LIST_AGENTS" '{ sub(/\r$/, "") } NR == FNR { if ($0 !~ /^#/ && $0 != "") core[$0] = 1; next }
    FNR > 1 && (d == "" || $2 == d) { printf "%s %-48s %-20s %s\n", ($1 in core ? "*" : " "), $1, $2, $4; n++ }
    END { printf "\n%d agents (* = core)\n", n }' "$AGENT_CORE" "$AGENT_INDEX"
  exit 0
fi

# Turn names, categories and profiles into a list of skill names
expand() {
  for token in "$@"; do
    case "$token" in
      core) core_names ;;
      all) awk -F'\t' 'NR > 1 { print $1 }' "$INDEX" ;;
      *)
        if awk -F'\t' -v t="$token" 'NR > 1 && $3 == t { found = 1; print $1 } END { exit !found }' "$INDEX"; then :
        elif [ -n "$(field "$token" 1)" ]; then echo "$token"
        else echo "  ! no skill or category called '$token' (see ./install.sh --list)" >&2
        fi ;;
    esac
  done | awk '!seen[$0]++'
}

# Some skills use files from another skill's folder (profiles/requires.tsv): add those too
with_required() {
  awk -F'\t' '
    function add(name, list, count, i) {
      if (name in seen) return
      seen[name] = 1; print name
      count = split(need[name], list, ",")
      for (i = 1; i <= count; i++) add(list[i])
    }
    { sub(/\r$/, "") }
    NR == FNR { if ($0 !~ /^#/) need[$1] = $2; next }
    { add($1) }' "$REQUIRES" -
}

# A plain run also refreshes what was added earlier, as far as the library still has it
installed_before() {
  [ "$DEFAULT_RUN" = 1 ] && [ -f "$1/$MANIFEST" ] || return 0
  awk -F'\t' '{ sub(/\r$/, "") } NR == FNR { known[$1] = 1; next } $1 in known { print $1 }' "$INDEX" <(managed "$1")
}

# After a removal: name the skills left behind without one they need
warn_orphans() {
  [ -f "$1/$MANIFEST" ] || return 0
  awk -F'\t' '{ sub(/\r$/, "") }
    NR == FNR { if ($0 !~ /^#/ && $2 != "") need[$1] = $2; next }
    { have[$1] = 1 }
    END { for (s in have) { n = split(need[s], list, ","); for (i = 1; i <= n; i++) if (!(list[i] in have)) print s, list[i] } }' \
    "$REQUIRES" <(managed "$1") | sort | while read -r skill gone; do
    echo "  ! $skill needs $gone, which isn't installed any more (./install.sh --add $skill puts it back)"
  done
}

# Turn divisions and agent names into index rows: id <tab> division <tab> codex name
expand_agents() {
  for token in "$@"; do
    if [ "$token" = core ]; then
      awk -F'\t' '{ sub(/\r$/, "") } NR == FNR { if ($0 !~ /^#/ && $0 != "") core[$0] = 1; next }
        FNR > 1 && ($1 in core) { print $1 "\t" $2 "\t" $3 }' "$AGENT_CORE" "$AGENT_INDEX"
      continue
    fi
    awk -F'\t' -v t="$token" '{ sub(/\r$/, "") } NR > 1 && (t == "all" || $1 == t || $2 == t || $3 == t) { found = 1; print $1 "\t" $2 "\t" $3 }
      END { exit !found }' "$AGENT_INDEX" ||
      echo "  ! no agent or division called '$token' (see ./install.sh --list-agents)" >&2
  done | awk '!seen[$0]++'
}

# install.ps1 on Windows writes this list with Windows line endings and a mark at the start
managed() { LC_ALL=C tr -d '\r\357\273\277' < "$1/$MANIFEST"; }

is_managed() { [ -f "$1/$MANIFEST" ] && managed "$1" | grep -xF "$2" > /dev/null; }

mark_managed() {
  is_managed "$1" "$2" || echo "$2" >> "$1/$MANIFEST"
}

unmark() {
  [ -f "$1/$MANIFEST" ] || return 0
  managed "$1" | grep -vxF "$2" > "$1/$MANIFEST.tmp" || true
  mv "$1/$MANIFEST.tmp" "$1/$MANIFEST"
}

managed_count() {
  if [ -f "$1/$MANIFEST" ]; then managed "$1" | sed '/^$/d' | wc -l | tr -d ' '; else echo 0; fi
}

# Skills without a licence that allows copying them here are downloaded from
# their own repository, pinned to the commit that was reviewed.
fetch_remote() {
  local repo="$1" commit="$2" path="$3"
  local cache="$ROOT/.cache/$(echo "$repo" | tr '/' '_')@$commit"
  # Check for SKILL.md, not just the folder: an interrupted download can leave an empty folder
  if [ ! -f "$cache/$path/SKILL.md" ]; then
    command -v git >/dev/null || { echo "  ! git is needed to install $repo skills" >&2; return 1; }
    local try opts=(-c gc.auto=0 -c maintenance.auto=false -c core.autocrlf=false -C "$cache")
    for try in 1 2; do
      if [ ! -d "$cache/.git" ]; then
        mkdir -p "$cache"
        git "${opts[@]}" init -q
        git "${opts[@]}" remote add origin "https://github.com/$repo"
        # Fetch the files too (a few MB). With --filter=blob:none, git fetched them during the
        # checkout, and on Windows that failed with "unable to read sha1 file".
        git "${opts[@]}" fetch -q --depth 1 origin "$commit" || true
      fi
      if git "${opts[@]}" checkout -q FETCH_HEAD -- "$path" && [ -f "$cache/$path/SKILL.md" ]; then
        echo "$cache/$path"
        return 0
      fi
      # Start clean instead of reusing a half-finished download
      rm -rf "$cache"
    done
    echo "  ! Could not download $path from $repo. Run the installer again to retry." >&2
    return 1
  fi
  echo "$cache/$path"
}

install_one() {
  local dir="$1" name="$2" kind src
  kind="$(field "$name" 2)"
  if [ -e "$dir/$name" ] && ! is_managed "$dir" "$name"; then
    # A folder this script left behind without recording it (a run that stopped part-way) is
    # taken over: an empty folder, or one whose SKILL.md is the library's copy. Anything else
    # is your own skill and is left alone.
    local adopt=0 lib
    if [ -d "$dir/$name" ] && [ -z "$(ls -A "$dir/$name" 2>/dev/null)" ]; then adopt=1
    elif [ -f "$dir/$name/SKILL.md" ]; then
      if [ "$kind" = remote ]; then
        lib="$(fetch_remote "$(field "$name" 4)" "$(field "$name" 5)" "$(field "$name" 6)" 2>/dev/null)" || lib=""
      else
        lib="$ROOT/library/$name"
      fi
      if [ -n "$lib" ] && [ -f "$lib/SKILL.md" ]; then
        esc="$(printf '%s' "$ROOT" | sed 's/[&|\\]/\\&/g')"
        sed "s|{{AGENT_SKILLS_ROOT}}|$esc|g" "$lib/SKILL.md" | cmp -s - "$dir/$name/SKILL.md" && adopt=1
      fi
    fi
    if [ "$adopt" = 0 ]; then
      echo "  - $name: skipped, you already have your own skill with this name"
      return
    fi
  fi
  if [ "$DRY_RUN" = 1 ]; then echo "  + $name ($kind)"; return; fi
  if [ "$kind" = remote ]; then
    src="$(fetch_remote "$(field "$name" 4)" "$(field "$name" 5)" "$(field "$name" 6)")" || return 0
  else
    src="$ROOT/library/$name"
  fi
  mark_managed "$dir" "$name" # before copying: the next run then repairs one that stopped half-way
  rm -rf "${dir:?}/$name"
  cp -R "$src" "$dir/$name"
  if [ ! -f "$dir/$name/SKILL.md" ]; then
    echo "  ! Couldn't install $name: its SKILL.md is missing after copying" >&2
    rm -rf "${dir:?}/$name"
    unmark "$dir" "$name"
    return 0
  fi
  # Some skills ship a Windows version of SKILL.md; only install.ps1 uses it
  rm -f "$dir/$name/SKILL.windows.md"
  # Skills that need to know where this library is (library-router)
  if grep -q '{{AGENT_SKILLS_ROOT}}' "$dir/$name/SKILL.md" 2>/dev/null; then
    esc="$(printf '%s' "$ROOT" | sed 's/[&|\\]/\\&/g')"
    sed "s|{{AGENT_SKILLS_ROOT}}|$esc|g" "$dir/$name/SKILL.md" > "$dir/$name/SKILL.md.tmp" && mv "$dir/$name/SKILL.md.tmp" "$dir/$name/SKILL.md"
  fi
  echo "  + $name"
}

remove_one() {
  local dir="$1" name="$2"
  if ! is_managed "$dir" "$name"; then return; fi
  if [ "$DRY_RUN" = 1 ]; then echo "  - $name"; return; fi
  rm -rf "${dir:?}/$name"
  unmark "$dir" "$name"
  echo "  - $name"
}

# Agents are single files: <id>.md for Claude Code, <codex name>.toml for Codex
agent_file() {
  if [ "$1" = "$CODEX_AGENTS" ]; then echo "$4.toml"; else echo "$2.md"; fi
}

agent_source() {
  if [ "$1" = "$CODEX_AGENTS" ]; then echo "$ROOT/agents/codex/$4.toml"; else echo "$ROOT/agents/claude/$3/$2.md"; fi
}

sync_agents() {
  local dir="$1" added=0 updated=0 removed=0 id div codex file
  if [ "$RESET" = 1 ] || [ ${#AGENT_DROP[@]} -gt 0 ]; then
    local drop_files=""
    if [ "$RESET" = 1 ] || printf '%s\n' "${AGENT_DROP[@]}" | grep -qx all; then
      [ -f "$dir/$MANIFEST" ] && drop_files="$(managed "$dir")"
    else
      drop_files="$(expand_agents "${AGENT_DROP[@]}" | while IFS="$(printf '\t')" read -r id div codex; do agent_file "$dir" "$id" "$div" "$codex"; done)"
    fi
    while read -r file; do
      [ -n "$file" ] && is_managed "$dir" "$file" || continue
      if [ "$DRY_RUN" = 0 ]; then rm -f "${dir:?}/$file"; unmark "$dir" "$file"; fi
      removed=$((removed + 1))
    done <<< "$drop_files"
  fi
  if [ ${#AGENT_WANT[@]} -gt 0 ]; then
    [ "$DRY_RUN" = 1 ] || mkdir -p "$dir"
    local wanted
    wanted="$(expand_agents "${AGENT_WANT[@]}")"
    while IFS="$(printf '\t')" read -r id div codex; do
      [ -n "$id" ] || continue
      file="$(agent_file "$dir" "$id" "$div" "$codex")"
      if [ -e "$dir/$file" ] && ! is_managed "$dir" "$file"; then
        echo "  - $file: skipped, you already have your own agent with this name"
        continue
      fi
      if [ -e "$dir/$file" ]; then updated=$((updated + 1)); else added=$((added + 1)); fi
      [ "$DRY_RUN" = 1 ] && continue
      cp "$(agent_source "$dir" "$id" "$div" "$codex")" "$dir/$file"
      mark_managed "$dir" "$file"
    done <<< "$wanted"
    # core and all are whole sets: drop agents this script installed that aren't in them
    if printf '%s\n' "${AGENT_WANT[@]}" | grep -qx -e all -e core && [ -f "$dir/$MANIFEST" ]; then
      local current
      current="$(echo "$wanted" | while IFS="$(printf '\t')" read -r id div codex; do agent_file "$dir" "$id" "$div" "$codex"; done)"
      while read -r file; do
        [ -n "$file" ] || continue
        echo "$current" | grep -qxF "$file" && continue
        if [ "$DRY_RUN" = 0 ]; then rm -f "${dir:?}/$file"; unmark "$dir" "$file"; fi
        removed=$((removed + 1))
      done < <(managed "$dir")
    fi
  fi
  [ "$added$updated$removed" = 000 ] || echo "  agents: +$added new, $updated refreshed, -$removed removed"
}

DEFAULT_RUN=0
if [ "$RESET" = 0 ] && [ ${#DROP[@]} -eq 0 ] && [ ${#WANT[@]} -eq 0 ] &&
   [ ${#AGENT_WANT[@]} -eq 0 ] && [ ${#AGENT_DROP[@]} -eq 0 ]; then
  DEFAULT_RUN=1; WANT=(core)
fi
if [ "$NO_AGENTS" = 1 ]; then AGENT_WANT=()
elif [ ${#AGENT_WANT[@]} -eq 0 ] && [ "$PROFILE_NAME" = all ]; then AGENT_WANT=(all)
elif [ ${#AGENT_WANT[@]} -eq 0 ] && { [ "$DEFAULT_RUN" = 1 ] || [ "$PROFILE_GIVEN" = 1 ]; }; then AGENT_WANT=(core)
fi

[ "$DRY_RUN" = 1 ] && echo "Dry run: nothing will be changed."
[ "$RESET" = 1 ] || [ ${#DROP[@]} -gt 0 ] || [ ${#WANT[@]} -gt 0 ] || DIRS=()
for dir in ${DIRS[@]+"${DIRS[@]}"}; do
  echo "$dir"
  [ "$DRY_RUN" = 1 ] || mkdir -p "$dir"
  if [ "$RESET" = 1 ] && [ -f "$dir/$MANIFEST" ]; then
    while read -r name; do remove_one "$dir" "$name"; done < <(managed "$dir")
  fi
  if [ ${#DROP[@]} -gt 0 ]; then
    while read -r name; do remove_one "$dir" "$name"; done < <(expand "${DROP[@]}")
    [ "$DRY_RUN" = 1 ] || [ ${#WANT[@]} -gt 0 ] || warn_orphans "$dir"
  fi
  if [ ${#WANT[@]} -gt 0 ]; then
    while read -r name; do install_one "$dir" "$name"; done < <({ expand "${WANT[@]}"; installed_before "$dir"; } | with_required)
  fi
  echo "  $(managed_count "$dir") skills from this library installed here"
done

if [ "$RESET" = 1 ] || [ ${#AGENT_WANT[@]} -gt 0 ] || [ ${#AGENT_DROP[@]} -gt 0 ]; then
  for dir in "${AGENT_DIRS[@]}"; do
    echo "$dir"
    sync_agents "$dir"
    echo "  $(managed_count "$dir") agents installed here"
  done
fi

setup_rea() {
  local cmd=(npx --yes "rea-agents@$REA_VERSION" setup --skill=false)
  echo
  echo "REA setup: ${cmd[*]}"
  echo "  (registers the REA MCP server; the reverse-engineer-anything skill comes from this library)"
  if [ "$DRY_RUN" = 1 ]; then echo "  dry run: not running it"; return 0; fi
  if ! command -v npx >/dev/null || ! command -v node >/dev/null; then
    echo "  ! REA needs Node.js 22.23.4+, 24.22.1+ or 26.12.1+ (https://nodejs.org). Install it, then run ./install.sh --setup-rea again." >&2
    return 1
  fi
  if ! node -e 'const [a,b,c]=process.versions.node.split(".").map(Number);
      const ok=(a===22&&(b>23||(b===23&&c>=4)))||(a===24&&(b>22||(b===22&&c>=1)))||a>26||(a===26&&(b>12||(b===12&&c>=1)));
      process.exit(ok?0:1)'; then
    echo "  ! REA needs Node.js 22.23.4+, 24.22.1+ or 26.12.1+; you have $(node -v). Update Node, then run ./install.sh --setup-rea again." >&2
    return 1
  fi
  "${cmd[@]}"
}

REA_FAILED=0
if [ "$SETUP_REA" = 1 ]; then
  setup_rea || REA_FAILED=1
  rea_skill=0
  for dir in "${DIRS[@]}"; do is_managed "$dir" reverse-engineer-anything && rea_skill=1; done
  [ "$rea_skill" = 1 ] || [ "$DRY_RUN" = 1 ] || echo "  Note: the REA skill isn't installed. Add it with ./install.sh --add reverse-engineer-anything"
fi

setup_graphify() {
  echo
  echo "Graphify setup: installing the graphifyy package (the graphify skill runs it)"
  if [ "$DRY_RUN" = 1 ]; then echo "  dry run: not installing"; return 0; fi
  if command -v uv >/dev/null; then uv tool install --upgrade graphifyy
  elif command -v pipx >/dev/null; then pipx install --force graphifyy
  elif command -v python3 >/dev/null; then python3 -m pip install --user --upgrade graphifyy
  else
    echo "  ! Graphify needs Python 3.10+ (https://www.python.org/downloads/). Install it, then run ./install.sh --setup-graphify again." >&2
    return 1
  fi
}
GRAPHIFY_FAILED=0
if [ "$SETUP_GRAPHIFY" = 1 ]; then setup_graphify || GRAPHIFY_FAILED=1; fi

setup_agent_desktop() {
  echo
  echo "agent-desktop setup: npm install -g agent-desktop@$AGENT_DESKTOP_VERSION"
  echo "  (the CLI and MCP server the agent-desktop skill drives)"
  if [ "$DRY_RUN" = 1 ]; then echo "  dry run: not installing"; return 0; fi
  if ! command -v npm >/dev/null; then
    echo "  ! agent-desktop needs Node.js 18+ (https://nodejs.org). Install it, then run ./install.sh --setup-agent-desktop again." >&2
    return 1
  fi
  if ! npm install -g "agent-desktop@$AGENT_DESKTOP_VERSION"; then
    echo "  ! npm install failed. If it was a permissions error, set an npm prefix you own (npm config set prefix ~/.npm-global) or use a Node version manager, then try again." >&2
    return 1
  fi
  agent-desktop status || true
  [ "$(uname -s)" = Darwin ] && echo "  macOS: run 'agent-desktop permissions --guide' once to grant Accessibility."
  if [ "$TARGET" != codex ]; then
    if command -v claude >/dev/null; then
      if claude mcp get agent-desktop >/dev/null 2>&1; then
        echo "  Claude Code: agent-desktop is already connected"
      elif claude mcp add --scope user agent-desktop -- agent-desktop mcp; then
        echo "  Claude Code: connected agent-desktop as an MCP server"
      else
        echo "  ! Couldn't connect it to Claude Code. Run: claude mcp add --scope user agent-desktop -- agent-desktop mcp" >&2
      fi
    else
      echo "  Claude Code isn't on PATH. When it is, run: claude mcp add --scope user agent-desktop -- agent-desktop mcp"
    fi
  fi
  echo "  Claude desktop app and Codex: see tools/SETUP.md (PC control) for the config lines."
}
AGENT_DESKTOP_FAILED=0
if [ "$SETUP_AGENT_DESKTOP" = 1 ]; then setup_agent_desktop || AGENT_DESKTOP_FAILED=1; fi

setup_centralbrain() {
  echo
  echo "Central brain setup: your Obsidian vault as the shared memory of Claude Code and Codex"
  local dir="${BRAIN_DIR:-${CENTRALBRAIN_DIR:-$HOME/Documents/centralbrain}}"
  if [ "$DRY_RUN" = 1 ]; then echo "  dry run: would clone or update $dir and set up the hooks"; return 0; fi
  if ! command -v git >/dev/null; then
    echo "  ! The central brain needs git. Install it, then run ./install.sh --setup-centralbrain again." >&2
    return 1
  fi
  if ! command -v python3 >/dev/null; then
    echo "  ! The central brain hooks need Python 3. Install it, then run ./install.sh --setup-centralbrain again." >&2
    return 1
  fi
  if [ -d "$dir/.git" ]; then
    echo "  vault: updating $dir"
    git -C "$dir" pull --ff-only -q || echo "  ! git pull failed in $dir; sort it out there (git status). Carrying on with the local copy." >&2
  elif [ -d "$dir" ] && [ -n "$(ls -A "$dir" 2>/dev/null)" ]; then
    echo "  ! $dir exists but isn't a git clone, so it won't sync. Carrying on with it." >&2
  else
    echo "  vault: cloning $BRAIN_REPO into $dir"
    mkdir -p "$(dirname "$dir")"
    if ! git clone -q "$BRAIN_REPO" "$dir"; then
      echo "  ! Couldn't clone $BRAIN_REPO. Check the address and your GitHub access, then run ./install.sh --setup-centralbrain again." >&2
      return 1
    fi
  fi
  [ -f "$dir/AGENTS.md" ] || echo "  ! $dir has no AGENTS.md (the vault rules). The hooks stay quiet until it does." >&2
  local args=(install --vault "$dir" --target "$TARGET")
  [ "$NO_AUTOSAVE" = 1 ] && args+=(--no-autosave)
  python3 -I "$ROOT/tools/centralbrain/brain_hook.py" "${args[@]}" || return 1
  if ! python3 -c 'import yaml' 2>/dev/null; then
    echo "  installing PyYAML for the vault scripts (python3 -m pip install --user pyyaml)"
    python3 -m pip install --user -q pyyaml || echo "  ! Couldn't install PyYAML; the vault's maps and checks need it (try: pipx, brew or your package manager)." >&2
  fi
  command -v claude >/dev/null || echo "  Claude Code is not on PATH, so sessions are committed and pushed but not auto-saved as notes."
  git -C "$dir" config user.email >/dev/null || echo "  ! git has no user.email, so the hooks can't commit. Set it: git config --global user.name \"Your Name\"; git config --global user.email you@example.com" >&2
  if [ "$TARGET" != codex ] && [ -f "$dir/AGENTS.md" ]; then
    local out
    out="$(python3 -I "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/centralbrain/brain_hook.py" start 2>/dev/null)"
    case "$out" in
      *"Central brain"*) echo "  test: the start hook loads the brain (${#out} characters of context)" ;;
      *) echo "  ! test: the start hook printed nothing useful; see ~/.claude/centralbrain/hook.log" >&2 ;;
    esac
  fi
  echo
  echo "  Next, in Obsidian: Open folder as vault > $dir. Then Settings > Community plugins > turn them on >"
  echo "  Browse > install and enable \"Git\" (by Vinzent): Pull on startup on, Auto commit-and-sync and Auto pull intervals 10."
  echo "  Full guide: 60 Guides/Central brain setup.md in the vault."
}
CENTRALBRAIN_FAILED=0
if [ "$SETUP_CENTRALBRAIN" = 1 ]; then setup_centralbrain || CENTRALBRAIN_FAILED=1; fi

echo
echo "Done. Restart Claude Code / Codex to pick up the changes."
echo "Every installed skill and agent adds its description to each session, so keep the active set lean."
[ "$REA_FAILED" = 0 ] && [ "$GRAPHIFY_FAILED" = 0 ] && [ "$AGENT_DESKTOP_FAILED" = 0 ] && [ "$CENTRALBRAIN_FAILED" = 0 ] || exit 1
