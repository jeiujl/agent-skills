# Firecrawl Setup Guide

> **In this library** the `seo-firecrawl` skill is already installed, so its setup script only asks for your key and connects the service. Run it yourself, in your own terminal:
> `bash ~/.claude/skills/seo/extensions/firecrawl/install.sh` (Windows PowerShell: `powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\seo\extensions\firecrawl\install.ps1"`). If you added the skills for Codex only, they are in `~/.agents/skills` instead of `~/.claude/skills`: change that part of the commands on this page. There is no uninstall script here: remove the server with `claude mcp remove firecrawl-mcp`, and remove the skill with this library's installer.

## 1. Get Your API Key

1. Go to [firecrawl.dev/app/sign-up](https://www.firecrawl.dev/signup)
2. Create a free account (500 credits/month included)
3. Navigate to **API Keys** in the dashboard
4. Copy your API key (starts with `fc-`)

## 2. Run the Installer

Run the command at the top of this page. It asks for your API key and connects
the server to Claude Code. For Codex, see the Codex section below.

## 3. Manual MCP Configuration

If the installer fails, add this to `~/.claude.json` manually:

```json
{
  "mcpServers": {
    "firecrawl-mcp": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp@3.11.0"],
      "env": {
        "FIRECRAWL_API_KEY": "fc-your-api-key-here"
      }
    }
  }
}
```

On Windows, use `"command": "cmd"` and `"args": ["/c", "npx", "-y", "firecrawl-mcp@3.11.0"]`.

## 4. Verify Installation

Start Claude Code and try:

```
/seo firecrawl map https://example.com
```

You should see a list of discovered URLs. If you get a "tool not available" error, restart Claude Code to reload MCP servers, and run `claude mcp list` in your terminal to see whether the server starts.

## 5. Understanding Credits

| Operation | Credits Used |
|-----------|-------------|
| `crawl` | 1 per page crawled |
| `scrape` | 1 per page |
| `map` | 0.5 per URL discovered |
| `search` | 1 per result returned |

**Free tier**: 500 credits/month resets on your billing date.

**Tip**: Use `map` first (cheap) to see how many pages a site has, then decide how many to `crawl` (more expensive).

## Codex

The setup script connects Claude Code only. For Codex, add this to
`~/.codex/config.toml` yourself, then restart Codex:

```toml
[mcp_servers.firecrawl-mcp]
command = "npx"
args = ["-y", "firecrawl-mcp@3.11.0"]
env = { FIRECRAWL_API_KEY = "fc-your-api-key-here" }
startup_timeout_sec = 60
```

`codex mcp list` then shows `firecrawl-mcp`. It hides the values under `env`.
