// Brain Galaxy for Obsidian: wraps the renderer in galaxy.js as a view, feeds it the vault, and
// keeps it up to date as notes change.
import { Plugin, ItemView, PluginSettingTab, Setting, Notice, TFile, setIcon, normalizePath } from 'obsidian';
import { createGalaxy } from './galaxy.js';

const VIEW_TYPE = 'brain-galaxy';
const DEFAULTS = { userName: '', openOnStartup: true, autoRotate: true, showRaw: false, homePath: '70 Maps/Home.md', groupBy: 'project' };

function topFolder(path) {
  const i = path.indexOf('/');
  return i < 0 ? '' : path.slice(0, i);
}
function asList(v) {
  if (v == null) return [];
  return Array.isArray(v) ? v.map(String) : [String(v)];
}
// the note a `project: "[[Name]]"` property points at, as a vault path ('' if none)
function projectPath(app, fm, file) {
  let v = fm.project;
  if (Array.isArray(v)) v = v[0];
  if (!v) return '';
  const m = /\[\[([^\]|#]+)/.exec(String(v));
  const name = (m ? m[1] : String(v)).trim();
  const dest = name && app.metadataCache.getFirstLinkpathDest(name, file.path);
  return dest ? dest.path : '';
}
function asDate(v) {
  if (!v) return '';
  const s = String(v);
  return /^\d{4}-\d\d-\d\d/.test(s) ? s.slice(0, 10) : '';
}

async function vaultData(app, settings) {
  const files = app.vault.getMarkdownFiles().filter((f) => {
    const top = topFolder(f.path);
    if (top === '80 Templates') return false;
    if (top === '05 Raw' && !settings.showRaw) return false;
    return true;
  });
  const resolved = app.metadataCache.resolvedLinks || {};
  const notes = [];
  for (const f of files) {
    const cache = app.metadataCache.getFileCache(f) || {};
    const fm = cache.frontmatter || {};
    const open = (cache.listItems || []).filter((li) => li.task === ' ');
    let security = 0;
    if (open.length && topFolder(f.path) !== '70 Maps') {
      try {
        const text = await app.vault.cachedRead(f);
        const lines = text.split('\n');
        for (const li of open) {
          const line = lines[li.position.start.line] || '';
          if (/security:/i.test(line)) security++;
        }
      } catch (e) { /* unreadable: count none */ }
    }
    notes.push({
      path: f.path,
      title: String(fm.title || f.basename),
      folder: topFolder(f.path),
      type: fm.type ? String(fm.type) : '',
      status: fm.status ? String(fm.status) : '',
      summary: fm.summary ? String(fm.summary) : '',
      date: asDate(fm.last_active) || asDate(fm.updated) || asDate(fm.started) || asDate(fm.created),
      mtime: f.stat ? f.stat.mtime : 0,
      aliases: asList(fm.aliases),
      project: projectPath(app, fm, f),
      openTasks: open.length,
      securityTasks: security,
      links: Object.keys(resolved[f.path] || {}).filter((p) => p.endsWith('.md')),
    });
  }
  return { notes, homePath: settings.homePath };
}

class GalaxyView extends ItemView {
  constructor(leaf, plugin) {
    super(leaf);
    this.plugin = plugin;
    this.galaxy = null;
    this.timer = 0;
  }
  getViewType() { return VIEW_TYPE; }
  getDisplayText() { return 'Brain Galaxy'; }
  getIcon() { return 'orbit'; }

  async onOpen() {
    const host = this.contentEl;
    host.empty();
    host.addClass('brain-galaxy-host');
    const data = await vaultData(this.app, this.plugin.settings);
    if (!this.contentEl.isConnected) return;
    try {
      this.galaxy = createGalaxy(host, data, {
        options: {
          userName: this.plugin.settings.userName,
          autoRotate: this.plugin.settings.autoRotate,
          groupBy: this.plugin.settings.groupBy,
          reducedMotion: window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches,
        },
        icon: (el, name) => setIcon(el, name),
        openNote: (path) => this.app.workspace.openLinkText(path, '', true),
        openDaily: () => this.plugin.openDaily(),
        onOptionsChange: async (o) => {
          if (o.groupBy && o.groupBy !== this.plugin.settings.groupBy) { this.plugin.settings.groupBy = o.groupBy; await this.plugin.saveData(this.plugin.settings); }
        },
      });
    } catch (e) {
      console.error('Brain Galaxy', e);
      host.createEl('p', { text: 'Brain Galaxy needs WebGL, which is off or unavailable here.', cls: 'bg-error' });
    }
  }

  refreshSoon() {
    if (!this.galaxy) return;
    window.clearTimeout(this.timer);
    this.timer = window.setTimeout(async () => {
      if (!this.galaxy) return;
      this.galaxy.update(await vaultData(this.app, this.plugin.settings));
    }, 2500);
  }

  async onClose() {
    window.clearTimeout(this.timer);
    if (this.galaxy) this.galaxy.destroy();
    this.galaxy = null;
  }
}

class GalaxySettings extends PluginSettingTab {
  constructor(app, plugin) {
    super(app, plugin);
    this.plugin = plugin;
  }
  display() {
    const { containerEl } = this;
    containerEl.empty();
    const p = this.plugin;
    new Setting(containerEl).setName('Your name').setDesc('Used in the greeting.')
      .addText((t) => t.setValue(p.settings.userName).onChange(async (v) => { p.settings.userName = v.trim(); await p.saveSettings(); }));
    new Setting(containerEl).setName('Open on startup').setDesc('Show the galaxy when Obsidian opens.')
      .addToggle((t) => t.setValue(p.settings.openOnStartup).onChange(async (v) => { p.settings.openOnStartup = v; await p.saveSettings(); }));
    new Setting(containerEl).setName('Drift').setDesc('Slowly turn the galaxy when you are not moving it.')
      .addToggle((t) => t.setValue(p.settings.autoRotate).onChange(async (v) => { p.settings.autoRotate = v; await p.saveSettings(); }));
    new Setting(containerEl).setName('Group stars by').setDesc('Project: each project is a constellation holding its sessions, code, outputs and issues. Kind of note: one constellation per folder. The layers button in the view switches too.')
      .addDropdown((d) => d.addOption('project', 'Project').addOption('folder', 'Kind of note (folder)').setValue(p.settings.groupBy)
        .onChange(async (v) => { p.settings.groupBy = v; await p.saveSettings(); }));
    new Setting(containerEl).setName('Show raw sources').setDesc('Include the files in 05 Raw (imported chats, clippings) as stars.')
      .addToggle((t) => t.setValue(p.settings.showRaw).onChange(async (v) => { p.settings.showRaw = v; await p.saveSettings(); }));
    new Setting(containerEl).setName('Home note').setDesc('The note the black hole in the middle opens.')
      .addText((t) => t.setValue(p.settings.homePath).onChange(async (v) => { p.settings.homePath = normalizePath(v.trim() || DEFAULTS.homePath); await p.saveSettings(); }));
  }
}

export default class BrainGalaxyPlugin extends Plugin {
  async onload() {
    this.settings = Object.assign({}, DEFAULTS, await this.loadData());
    this.registerView(VIEW_TYPE, (leaf) => new GalaxyView(leaf, this));
    this.addRibbonIcon('orbit', 'Open Brain Galaxy', () => this.activate());
    this.addCommand({ id: 'open', name: 'Open Brain Galaxy', callback: () => this.activate() });
    this.addSettingTab(new GalaxySettings(this.app, this));
    const refresh = () => this.galaxyViews().forEach((v) => v.refreshSoon());
    this.registerEvent(this.app.metadataCache.on('resolved', refresh));
    this.registerEvent(this.app.vault.on('delete', refresh));
    this.registerEvent(this.app.vault.on('rename', refresh));
    this.app.workspace.onLayoutReady(() => {
      if (this.settings.openOnStartup && !this.app.workspace.getLeavesOfType(VIEW_TYPE).length) this.activate();
    });
  }

  galaxyViews() {
    return this.app.workspace.getLeavesOfType(VIEW_TYPE).map((l) => l.view).filter((v) => v instanceof GalaxyView);
  }

  async activate() {
    const { workspace } = this.app;
    const existing = workspace.getLeavesOfType(VIEW_TYPE)[0];
    if (existing) { workspace.revealLeaf(existing); return; }
    let leaf = workspace.getLeaf(false);
    // Reuse an empty tab; never replace a note the user has open.
    if (!leaf || (leaf.view && leaf.view.getViewType() !== 'empty')) leaf = workspace.getLeaf('tab');
    await leaf.setViewState({ type: VIEW_TYPE, active: true });
    workspace.revealLeaf(leaf);
  }

  async openDaily() {
    const cmd = this.app.commands && this.app.commands.commands && this.app.commands.commands['daily-notes'];
    if (cmd) { this.app.commands.executeCommandById('daily-notes'); return; }
    const d = new Date();
    const name = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
    const path = normalizePath(`01 Daily/${name}.md`);
    let file = this.app.vault.getAbstractFileByPath(path);
    try {
      if (!file) {
        if (!this.app.vault.getAbstractFileByPath('01 Daily')) await this.app.vault.createFolder('01 Daily');
        file = await this.app.vault.create(path, `---\ntype: daily\ntitle: ${name}\ncreated: ${name}\nupdated: ${name}\n---\n# ${name}\n\n`);
      }
      if (file instanceof TFile) await this.app.workspace.getLeaf('tab').openFile(file);
    } catch (e) {
      new Notice(`Couldn't open today's note: ${e.message || e}`);
    }
  }

  async saveSettings() {
    await this.saveData(this.settings);
    for (const v of this.galaxyViews()) {
      if (v.galaxy) v.galaxy.setOptions({ userName: this.settings.userName, autoRotate: this.settings.autoRotate, groupBy: this.settings.groupBy });
      v.refreshSoon();
    }
  }

  onunload() {
    // Views are closed by Obsidian; their onClose frees the WebGL context.
  }
}
