# Banana Extension Setup Guide

> **In this library** the `seo-image-gen` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/banana/install.sh`. On Windows, run the setup helper below instead. If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: remove the server with `claude mcp remove nanobanana-mcp`, and remove the skill with this library's installer.

## Google AI API Key

1. Go to [aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click "Create API key"
4. Copy the key. You'll need it during installation

**Free tier limits:**
- Check current limits in Google AI Studio before batch work

## MCP Server Configuration

The installer configures this automatically. If you need to set it up manually,
add to `~/.claude.json`:

```json
{
  "mcpServers": {
    "nanobanana-mcp": {
      "command": "npx",
      "args": ["-y", "@ycse/nanobanana-mcp@1.1.1"],
      "env": {
        "GOOGLE_AI_API_KEY": "your-api-key-here"
      }
    }
  }
}
```

On Windows, use `"command": "cmd"` and
`"args": ["/c", "npx", "-y", "@ycse/nanobanana-mcp@1.1.1"]`.

Setup helper. It asks for the key without showing it, and also replaces a key
that is already saved:
```bash
python3 ~/.claude/skills/seo/extensions/banana/scripts/setup_mcp.py
```
Windows PowerShell:
```powershell
py -3 "$HOME\.claude\skills\seo\extensions\banana\scripts\setup_mcp.py"
```

## Codex

The setup script connects Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[mcp_servers.nanobanana-mcp]
command = "npx"
args = ["-y", "@ycse/nanobanana-mcp@1.1.1"]
env = { GOOGLE_AI_API_KEY = "your-api-key-here" }
startup_timeout_sec = 60
```

`codex mcp list` then shows `nanobanana-mcp`. It hides the values under `env`.

## Verifying Installation

Run the validation script. It checks the Claude Code setup, not the key itself:
```bash
python3 ~/.claude/skills/seo/extensions/banana/scripts/validate_setup.py
```
Windows PowerShell:
```powershell
py -3 "$HOME\.claude\skills\seo\extensions\banana\scripts\validate_setup.py"
```

Or check manually:
1. `ls ~/.claude/skills/seo-image-gen/SKILL.md`:skill file exists
2. `claude mcp list`:MCP configured

## Common Issues

### "MCP tools not available"
- Restart Claude Code after installing the extension
- Verify your API key is valid at [aistudio.google.com](https://aistudio.google.com)
- Check `~/.claude.json` has the nanobanana-mcp entry

### "Rate limited (429)"
- Check current free-tier limits in Google AI Studio
- Wait 60 seconds and retry
- For batch operations, add delays between requests

### "IMAGE_SAFETY" error
- The safety filter flagged your prompt (often a false positive)
- Claude will suggest rephrased alternatives automatically
- Common triggers: certain color descriptions, implied scenarios
- See `references/prompt-adaptation-safety.md` (Safety Filter Rephrase Strategies)

### "Node.js version too old"
- Requires Node.js 20+
- Update via nvm: `nvm install 20 && nvm use 20`
- Or download from [nodejs.org](https://nodejs.org/)

### Generated images not appearing
- Default output directory: `~/Documents/nanobanana_generated/`
- Check the path returned by Claude after generation
- Verify disk space is available

## ImageMagick (Optional)

For post-processing (WebP conversion, cropping, background removal):

```bash
# Ubuntu/Pop!_OS
sudo apt install imagemagick

# Verify
magick --version
```

If `magick` (v7) is not available, the scripts fall back to `convert` (v6).
