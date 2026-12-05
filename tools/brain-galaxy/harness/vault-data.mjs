// node harness/vault-data.mjs VAULT OUT.json: the same data the plugin builds, read straight from
// the files (simple frontmatter + [[link]] parsing), for the test page. Output holds vault content:
// write it outside the repo.
import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative, basename } from 'node:path';

const [vault, out] = process.argv.slice(2);
const files = [];
(function walk(d) {
  for (const n of readdirSync(d)) {
    if (n.startsWith('.')) continue;
    const p = join(d, n);
    if (statSync(p).isDirectory()) walk(p);
    else if (n.endsWith('.md')) files.push(relative(vault, p).split('\\').join('/'));
  }
})(vault);
const byName = new Map(files.map((f) => [basename(f, '.md').toLowerCase(), f]));
const field = (fm, k) => { const m = new RegExp(`^${k}:\\s*(.*)$`, 'm').exec(fm); return m ? m[1].replace(/^["']|["']$/g, '').trim() : ''; };
const notes = files.filter((f) => !f.startsWith('80 Templates/') && !f.startsWith('05 Raw/')).map((f) => {
  const text = readFileSync(join(vault, f), 'utf8');
  const fmm = /^---\n([\s\S]*?)\n---/.exec(text);
  const fm = fmm ? fmm[1] : '';
  const links = new Set();
  for (const m of text.matchAll(/\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]/g)) {
    const t = byName.get(basename(m[1].trim()).toLowerCase());
    if (t && t !== f) links.add(t);
  }
  const pm = /\[\[([^\]|#]+)/.exec(field(fm, 'project'));
  const project = (pm && byName.get(basename(pm[1].trim()).toLowerCase())) || '';
  const date = (field(fm, 'last_active') || field(fm, 'updated') || field(fm, 'created')).slice(0, 10);
  const open = (text.match(/^\s*- \[ \] .*$/gm) || []);
  const i = f.indexOf('/');
  return {
    path: f, title: field(fm, 'title') || basename(f, '.md'), folder: i < 0 ? '' : f.slice(0, i),
    type: field(fm, 'type'), status: field(fm, 'status'), summary: field(fm, 'summary'), date,
    mtime: statSync(join(vault, f)).mtimeMs, aliases: [], project, openTasks: open.length,
    securityTasks: open.filter((l) => /security:/i.test(l)).length, links: [...links],
  };
});
writeFileSync(out, JSON.stringify({ notes, homePath: '70 Maps/Home.md' }));
console.log(`${notes.length} notes -> ${out}`);
