# Unlighthouse extension setup

> **In this library** the `seo-unlighthouse` skill is already installed, so its setup script only downloads Unlighthouse in advance, for both Claude Code and Codex. It asks for nothing. Run it in your own terminal:
> `bash ~/.claude/skills/seo/extensions/unlighthouse/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\unlighthouse\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: remove the skill with this library's installer.

[Unlighthouse](https://unlighthouse.dev) is an MIT-licensed multi-page
Lighthouse runner that produces a single aggregate report. No API
quota, no credentials, no network egress beyond crawling the target.

## Install

Run the command above. The installer:

1. Verifies Python 3 + Node 18+.
2. Pre-warms `unlighthouse@0.13.5` via `npx --yes`.

No API keys, no settings.json mutation.

## Verify

```
/seo unlighthouse https://example.com --max-routes 5
```

## When to use Unlighthouse vs. PageSpeed Insights

| Use Unlighthouse | Use PSI |
|---|---|
| Site has 100s of pages and you want every one audited | Single-URL focused audit |
| Offline / restricted environment | Field data from real Chrome users (CrUX) |
| CI-driven regression check post-deploy | Quick CLI/web-form check |
| Free / no quota concern | PSI quota OK for small sites |

PSI uses CrUX field data when available (real users); Unlighthouse
runs Lighthouse lab tests locally. For trustworthy CWV measurement
on production traffic, prefer PSI / CrUX.

