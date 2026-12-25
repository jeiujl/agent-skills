# Profound extension setup

> **In this library** the `seo-profound` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/profound/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\profound\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: delete `PROFOUND_API_KEY` from the `env` part of `~/.claude/settings.json`, and remove the skill with this library's installer.

Profound (https://tryprofound.com) tracks brand mentions across LLMs as
a time-series: the complement to SE Ranking's on-demand sampling.

## Install

Run the command above. It stores `PROFOUND_API_KEY` in the `~/.claude/settings.json`
env block, mode 0o600. Claude Code reads it when a new session starts.

## Codex

The setup script saves the key for Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[shell_environment_policy.set]
PROFOUND_API_KEY = "your-key"
```

If that section is already there, add the line to it.

## Verify

```
/seo profound citations "Claude SEO"
```

## When to use Profound vs. SE Ranking

| Use Profound | Use SE Ranking |
|---|---|
| Trend analysis (week-over-week brand mention drift) | Single-shot SoV measurement |
| ChatGPT + Perplexity deep coverage | All 5 platforms in one call |
| Alerts on citation rate change | Competitor-keyword gap analysis |

The two are complementary, not redundant. Install both for full AI
visibility coverage; install one if budget-constrained.
