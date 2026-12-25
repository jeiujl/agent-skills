# Bing Webmaster Tools + IndexNow extension setup

> **In this library** the `seo-bing` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/bing-webmaster/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\bing-webmaster\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: delete `BING_WEBMASTER_API_KEY`, `INDEXNOW_KEY` and `INDEXNOW_KEY_LOCATION` from the `env` part of `~/.claude/settings.json`, and remove the skill with this library's installer.

## What this gives you

1. **Bing Webmaster Tools API**: inbound links, crawl stats, search
   keywords, and competitor link comparison via
   `"$HOME/.claude/skills/seo/scripts/claude-seo" run bing_webmaster.py` (already shipped with claude-seo).
2. **IndexNow URL submission** for Amazon, Bing, Naver, Seznam.cz,
   Yandex, and Yep via `"$HOME/.claude/skills/seo/scripts/claude-seo" run indexnow_submit.py`.
3. A unified `seo-bing` skill that routes the right command at the
   right script.

## Install

Run the command above. You'll be prompted for:

- Bing Webmaster Tools API key (https://www.bing.com/webmasters/api)
- IndexNow host key (any random 32+ char string)
- IndexNow keyLocation URL (must serve the key file at that URL)

Both groups can be left blank if you only want one. The installer
writes only the env vars you provide, to the `env` part of
`~/.claude/settings.json`. Claude Code reads them when a new session starts.

## Codex

The setup script saves the keys for Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[shell_environment_policy.set]
BING_WEBMASTER_API_KEY = "your-key"
INDEXNOW_KEY = "your-indexnow-key"
INDEXNOW_KEY_LOCATION = "https://example.com/your-indexnow-key.txt"
```

If that section is already there, add the lines to it.

## IndexNow setup checklist

1. Generate a key: `openssl rand -hex 32`
2. Save the key to a file at the **root** of your site, named `<key>.txt`,
   served at `https://example.com/<key>.txt`. The file body is the key.
3. Run:
   ```
   /seo bing verify-indexnow
   ```
   The verifier fetches your keyLocation URL and confirms the body
   matches the key, the #1 onboarding mistake.

## Microsoft Copilot citation

Microsoft Copilot pulls citations from the Bing index. Pages that
aren't in Bing aren't citable. IndexNow notifies participating
engines about changed URLs and can speed discovery, but it does not
guarantee indexing speed.

