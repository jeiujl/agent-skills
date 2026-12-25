# Ahrefs extension setup

> **In this library** the `seo-ahrefs` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/ahrefs/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\ahrefs\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: remove the server with `claude mcp remove ahrefs`, and remove the skill with this library's installer.

Wires the official [`@ahrefs/mcp@0.0.11`](https://www.npmjs.com/package/@ahrefs/mcp)
server into your Claude Code session so the `seo-ahrefs` skill can call
live Ahrefs data.

## Install

Run the command above. The installer:

1. Verifies Node 18+ is on `$PATH` (the `.sh` installer also verifies Python 3,
   used only for its `~/.claude.json` merge script; the `.ps1` installer
   merges with Node and needs no Python).
2. Prompts for your Ahrefs API token (input is hidden).
3. Atomically writes `mcpServers.ahrefs` into `~/.claude.json`
   with your token in the `env` block. The settings file is `chmod 0o600`
   after the merge (same hardening as the OAuth token).
4. Pre-warms the `@ahrefs/mcp@0.0.11` npm package via `npx --yes` so the first
   MCP call doesn't spend 10+ seconds downloading.

## Verify

Run `claude mcp list` in your terminal: it starts the server and shows whether
it connects. It does not test the token. To do that, open a new Claude Code
session and ask:

```
/seo ahrefs metrics https://example.com
```

If you see "Ahrefs MCP not connected", the npm package may not be cached yet.
Re-run the installer to pre-warm or run `npx --yes --package=@ahrefs/mcp@0.0.11 -- node -e 0` manually.
(Don't add `--help` to the server itself: it starts and waits forever.)

## Rotate token

Run the installer again and type the new token.

The merge script is idempotent: re-running only replaces the
`mcpServers.ahrefs` entry, leaving the rest of `~/.claude.json` intact.
The token is saved as `API_KEY`, the only name the server reads. Older versions
of this installer saved it as `AHREFS_API_TOKEN`, which never worked: run the
installer again if you set Ahrefs up before.

## Codex

The setup script connects Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[mcp_servers.ahrefs]
command = "npx"
args = ["--yes", "--package=@ahrefs/mcp@0.0.11", "mcp"]
env = { API_KEY = "your-ahrefs-token" }
startup_timeout_sec = 60
```

`codex mcp list` then shows `ahrefs`. It hides the values under `env`.

## Cost model

Ahrefs charges per "unit". A unit covers most read endpoints (domain
metrics, backlink data) at 1 unit each; bulk endpoints cost more.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `No token provided` | Installer didn't capture input | Re-run installer; type token at the prompt, then press Enter |
| `npx: package not found` | Offline run / fresh machine | Run with internet on; the installer pre-warms but the cache needs network |
| 401 from any `/seo ahrefs *` command | Token revoked / expired | Generate a new token at https://ahrefs.com/api and re-run the installer |
