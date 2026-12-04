// Builds the Obsidian plugin (dist/) and the test page bundle (harness/galaxy.bundle.js).
import * as esbuild from 'esbuild';
import { copyFileSync, mkdirSync } from 'node:fs';

mkdirSync('dist', { recursive: true });
await esbuild.build({
  entryPoints: ['src/main.js'],
  bundle: true,
  format: 'cjs',
  platform: 'browser',
  target: 'es2020',
  external: ['obsidian', 'electron'],
  minify: true,
  legalComments: 'eof',
  outfile: 'dist/main.js',
  banner: { js: '/* Brain Galaxy: an Obsidian plugin. Source: tools/brain-galaxy in jeiujl/agent-skills. Bundles three.js (MIT). */' },
});
copyFileSync('manifest.json', 'dist/manifest.json');
copyFileSync('styles.css', 'dist/styles.css');
await esbuild.build({
  entryPoints: ['harness/entry.js'],
  bundle: true,
  format: 'iife',
  platform: 'browser',
  target: 'es2020',
  outfile: 'harness/galaxy.bundle.js',
});
console.log('built dist/ and harness/galaxy.bundle.js');
