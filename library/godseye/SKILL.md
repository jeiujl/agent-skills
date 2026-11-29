---
name: godseye
description: >
  Open Godseye, a live 3D "God's eye view" globe of public data: aircraft, satellites, public traffic and
  city cameras, earthquakes, storms, wildfires, weather, air quality, ports and airspace. Use when the user
  asks for a God's eye view, a live world map, or wants to see what is happening in a place right now
  (flights over a city, storms, fires, quakes, traffic cameras). Opens the hosted app, or runs it locally
  from github.com/VrushankPatel/godseye with the user's own optional keys.
metadata:
  homepage: https://github.com/VrushankPatel/godseye
  commit: eb4b8db218cba9cc4aa1ac700676e8d5bff7b3ef
  license: Apache-2.0
---

# Godseye

A live 3D globe built from public feeds (OpenSky and ADS-B for aircraft, CelesTrak for satellites, USGS for earthquakes, NASA EONET and FIRMS for hazards and fires, NOAA for weather and space weather, public municipal and tourist cameras). By Vrushank Patel, Apache-2.0.

Before acting, say "using the godseye skill".

## Open it

1. **Fastest, nothing to install:** open https://godseye-x.web.app/ in the browser. If you can drive a browser (agent-browser, Claude in Chrome), open it there and use the layer toggles; otherwise give the user the link and say which layers to switch on.
2. **Run it locally** (needs git and Node.js 22, the version the project builds with), only when the user asks or the hosted app is down:

   ```bash
   git clone https://github.com/VrushankPatel/godseye.git
   cd godseye
   git checkout eb4b8db218cba9cc4aa1ac700676e8d5bff7b3ef   # the commit this library reviewed
   npm ci
   npm run dev                                              # opens on http://localhost:5173 (this computer only)
   ```

   Optional keys (Google 3D tiles, Mapbox, YouTube, Guardian, AISstream ships) go in `scripts/local-secrets.sh`, copied from `scripts/local-secrets.example.sh`, then `./scripts/with-local-secrets.sh npm run dev`. Every key is optional: without them those layers stay off. Ask the user to type keys into that file themselves; never ask them to paste a key into the chat, and never print one.

   Prefer `npm run dev`. `npm run serve` starts the optional Node proxy (`server/index.mjs`), which listens on all network interfaces: only run it on a trusted network, and stop it when done.

## Use it

- Start from the place or event the user cares about: search or fly to the city, then turn on only the layers that answer the question (too many layers slow it down).
- Describe what the layers show and their source. Feeds can lag, drop out or be wrong (aircraft positions, camera availability); say so instead of guessing.
- Some requests are routed through public CORS proxies (allorigins, r.jina.ai), so those services can see which feeds are requested. Mention this if the user cares about privacy.

## Limits

- Public data only, for awareness. Do not use it to follow, identify or locate a private person, and do not combine camera feeds with other data to track someone.
- Camera feeds belong to their owners (cities, tourist sites, YouTube channels); view them, don't record or republish them.
- Military and restricted-airspace layers are public metadata. Do not help plan anything that would endanger people or breach restricted areas.
- Not for navigation, safety-of-life or emergency decisions: use official sources (Environment Canada, NAV CANADA, local emergency services).
