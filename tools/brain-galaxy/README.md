# Brain Galaxy

An Obsidian plugin that shows a vault as a 3D galaxy. A black hole in the middle is your Home note. Each project (or, if you prefer, each top-level folder) becomes a labelled constellation around it, each note becomes a star coloured by its kind, and links become faint light between stars.

Built for the central brain vault (see `tools/centralbrain` and the `brain-*` skills), but it works with any vault.

## What you get

- **Galaxy view.** Notes with more links shine brighter, and notes marked `status: active` get a boost. Drag to orbit, scroll to zoom, click a star to open its note. Click a constellation name to fly to it, or click **Home** to open your home note.
- **Grouped by project.** A project's note and every note whose `project` property points at it (its repos, sessions, prompts, code, outputs, issues) form one constellation on the outer ring. Notes with no project, such as tools, lessons and businesses, group by folder on an inner ring, close to every project that uses them. The layers button, or the setting, switches to one constellation per folder.
- **Colour by kind of note.** Each top folder has its own colour (projects green, code cyan, outputs lime, issues red, lessons orange...), the same colours as the central brain's Obsidian graph. The colour key in the corner names them; click one to show only that kind, click again for all.
- **Readable links in a dense vault.** Links inside a constellation are drawn one by one and get dimmer as there are more of them. Links between constellations are bundled into one soft arc per pair, as bright as the pair is connected. Hover a star to see each of its own links.
- **Side panel:**
  - a greeting with the date and how recently the brain changed;
  - a search box ("Find a star…") that dims everything else, then flies to and opens the first match when you press Enter;
  - today's daily note and `Now`;
  - your five most recent active projects and four latest sessions;
  - counts of open to-dos and security to-dos;
  - a clock.
- **Toolbar:** reset view, zoom out, zoom in, show or hide links, group by project or by folder, pause or resume the slow drift.
- **Live updates.** The view refreshes a few seconds after notes change, including changes the Git plugin pulls in.
- **Light on resources.** Rendering pauses while the tab is hidden, and the view respects "reduce motion".

The plugin only reads notes. The one exception is Today's note: it runs the core Daily notes command, or creates `01 Daily/YYYY-MM-DD.md` if that plugin is off.

## Install

**The central brain already ships it.** The vault has the plugin in `.obsidian/plugins/brain-galaxy/` and lists it in `community-plugins.json`. After the Git plugin pulls, restart Obsidian. If Restricted mode is on, turn it off under Settings → Community plugins, then enable Brain Galaxy.

**Any other vault:**
1. Copy `dist/main.js`, `dist/manifest.json` and `dist/styles.css` into `<vault>/.obsidian/plugins/brain-galaxy/`.
2. Enable it under Settings → Community plugins.

## Open it

The view opens by itself when Obsidian starts; you can turn that off in settings. You can also open it with the orbit icon in the left ribbon, or with Ctrl+P → "Brain Galaxy: Open Brain Galaxy".

## Settings

| Setting | Default | What it does |
| --- | --- | --- |
| Your name | (empty) | Used in the greeting |
| Open on startup | on | Opens the galaxy when Obsidian starts |
| Drift | on | Slowly turns the galaxy while you're not moving it |
| Group stars by | Project | Project: one constellation per project, shared notes by folder. Kind of note: one constellation per folder |
| Show raw sources | off | Includes `05 Raw` (imported chats, clippings) as stars |
| Home note | `70 Maps/Home.md` | The note the black hole opens |

`80 Templates` is never shown.

## Develop

```
npm install
npm run build        # writes dist/ (the plugin) and harness/galaxy.bundle.js
```

`src/galaxy.js` is the renderer (three.js, with bloom). It knows nothing about Obsidian. `src/main.js` is the Obsidian side: it builds the note list from the metadata cache and wraps the renderer in a view.

There are two test pages in `harness/`. Both read `harness/data.json`, which holds vault content and is git-ignored. Make it with:

```
node harness/vault-data.mjs /path/to/vault harness/data.json
python3 -m http.server 8765       # from this folder
```

- `http://127.0.0.1:8765/harness/index.html` loads the renderer on its own.
- `http://127.0.0.1:8765/harness/plugin.html` loads the built `dist/main.js` against a small fake of Obsidian's API. Use it to check loading, open on startup, settings, refresh and opening notes without Obsidian.

Bump `version` in `manifest.json` whenever you rebuild, then copy `dist/` into the vault again.

three.js is MIT-licensed and bundled into `dist/main.js`.
