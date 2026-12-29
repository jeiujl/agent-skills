---
name: gods-eye-view
description: >
  God's Eye View: a live 3D globe of public signals (aircraft, military flights, ships, satellites, public
  cameras, earthquakes, fires, weather, radio, launches) that runs locally and works as an MCP server, so
  Claude can fly the globe, switch layers and answer questions from live data ("show San Diego with military
  flights on", "how many flights are over Texas right now?"). Use when the user asks for a God's eye view,
  a live world map, or what is happening in a place right now, or wants God's Eye View installed or
  connected. Source: github.com/bilawalsidhu/gods-eye-view (MIT).
metadata:
  homepage: https://godseyeview.ai
  repo: https://github.com/bilawalsidhu/gods-eye-view
  commit: 6d4230ff04d8e0c28d47a152dcdbf09d16268f84
  license: MIT
---

# God's Eye View

**Needs:** Node.js 24.14+ or Pinokio, then the local app on port 4173. Ship and fire layers also need free keys. See Install it below.

A live 3D globe that fuses public signals: flight transponders (including military traffic), ship beacons, satellite orbits, seismographs, fires, weather, public cameras, radio and rocket launches. By Bilawal Sidhu, MIT licence. God's Eye View is a trademark of Metaversity LLC. It runs on the user's own computer; there is no hosted version yet (waitlist at godseyeview.ai/online).

Before acting, say "using the gods-eye-view skill".

## Is it running?

Check `http://localhost:4173`. If it answers, skip to "Use it". If the `gods-eye-view` MCP tools are available in this session, use them directly.

## Install it (once)

Pick one:

1. **No terminal:** Pinokio 8.2 or later, then open https://pinokio.co/apps/github-com-bilawalsidhu-gods-eye-view and click Install, then Start.
2. **Terminal** (needs git and Node.js 24.14+ or 26.x; Node 25 is end-of-life):

   ```bash
   git clone https://github.com/bilawalsidhu/gods-eye-view.git
   cd gods-eye-view
   git checkout 6d4230ff04d8e0c28d47a152dcdbf09d16268f84   # the commit this library reviewed
   npm ci
   npm run doctor        # checks Node and the setup
   npm run dev           # http://localhost:4173, keep it running
   ```

No account or API key is needed for flights, military traffic, satellites, earthquakes, cameras, radio and launches. Optional keys (Cesium ion, Google Maps for photorealistic 3D, OpenAI or Gemini for voice and chat) are added in the app's **POWER UP** and **Provider Settings** panels. Ask the user to type keys there themselves; never ask them to paste a key into the chat, and never print one.

## Connect it to Claude Code or Codex (MCP)

With the app running, from the checkout folder:

```bash
npm run build:panel   # the in-conversation globe for desktop clients; rerun after updates
claude mcp add gods-eye-view -- node "$(pwd)/server/mcp/stdio.js" --api-base http://localhost:4173
# Codex: codex mcp add gods-eye-view -- node "$(pwd)/server/mcp/stdio.js" --api-base http://localhost:4173
```

Then fully restart the client and start a new chat. Claude Code and the Codex CLI answer with data and a link; Claude Desktop (a chat, not the Code tab), Codex and ChatGPT desktop show the live globe in the conversation. Claude Desktop setup and troubleshooting: `docs/MCP_SETUP.md` in the checkout.

## Use it

- Start from the place or question, then turn on only the layers that answer it. Examples: "Take me to Toronto", "Turn on flights and military traffic", "Which ships are headed to Oakland?", "What is the biggest fire near Los Angeles?", "When does the ISS pass over next?"
- Say what each answer is based on. Traffic is simulated along real roads; camera poses and launch trajectories are rough estimates; feeds can lag or drop out.
- Keep it local. The dev server spends the user's API keys for anyone who can reach it, so never start it with `HOST=0.0.0.0` or publish the Docker port beyond `127.0.0.1` unless the user asks and understands that.

## Limits

- Public data only, for awareness. Do not use it to follow, identify or locate a private person, and do not combine cameras, licence-plate-reader locations or other layers to track someone.
- Respect the data providers' terms (camera owners, OpenSky, AISStream and others), and don't present public-data inference as authoritative intelligence.
- Military and restricted layers are public metadata. Do not help plan anything that would endanger people or breach restricted areas.
- Not for navigation, safety-of-life or emergency decisions: use official sources.
