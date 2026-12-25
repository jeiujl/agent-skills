# SE Ranking extension setup

> **In this library** the `seo-seranking` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/seranking/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\seranking\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: delete `SERANKING_API_KEY` from the `env` part of `~/.claude/settings.json`, and remove the skill with this library's installer.

SE Ranking's API exposes traditional SEO data (SERP, backlinks,
competitors) plus AI Share-of-Voice across 5 AI platforms.

## Install

Run the command above. The installer prompts for an API key (hidden input) and
writes `env.SERANKING_API_KEY` into `~/.claude/settings.json` with mode 0o600.
Claude Code reads it when a new session starts.

## Codex

The setup script saves the key for Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[shell_environment_policy.set]
SERANKING_API_KEY = "your-key"
```

If that section is already there, add the line to it.

## Get an API key

https://seranking.com/api.html: pricing is unit-based; the AI visibility
endpoint costs ~5 units per query (1 per platform).

## Verify

```
/seo seranking ai-visibility "Claude SEO"
```

Expected output: percentages per platform (ChatGPT, Gemini, Perplexity,
AI Overviews, AI Mode) with sample-size confidence notes.

## Rotate key

Re-run the installer; it overwrites `env.SERANKING_API_KEY` atomically
(tempfile + replace) without touching other settings.

