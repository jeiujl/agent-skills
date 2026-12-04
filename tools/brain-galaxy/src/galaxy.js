// Brain Galaxy: a 3D view of an Obsidian vault. Folders become constellations around a black hole
// ("Home"), notes become stars sized by their links, and links become faint light between them.
// Host-agnostic: the Obsidian plugin (main.js) and the test page both call createGalaxy().
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const FOLDER_ORDER = ['10 Projects', '20 Repos', '25 Code', '30 Sessions', '31 Prompts', '32 Outputs', '34 Issues', '36 Lessons',
  '40 Businesses and Clients', '50 Tools and Stack',
  '55 Knowledge', '60 Guides', '70 Maps', '00 Inbox', '01 Daily', '05 Raw', ''];

// ---------------------------------------------------------------------------------------------
// Small helpers
function hash(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
  return h >>> 0;
}
function rng(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function gauss(r) {
  const u = Math.max(r(), 1e-9), v = r();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}
function el(tag, cls, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
}
export function groupLabel(folder) {
  return folder ? folder.replace(/^\d+\s+/, '') : 'Start here';
}
function ago(ms) {
  if (!ms) return '';
  const s = (Date.now() - ms) / 1000;
  if (s < 90) return 'just now';
  if (s < 3600) return `${Math.round(s / 60)} min ago`;
  if (s < 86400) return `${Math.round(s / 3600)} h ago`;
  const d = Math.round(s / 86400);
  return d === 1 ? 'yesterday' : `${d} days ago`;
}
function shortDate(str) {
  if (!str) return '';
  const m = /^(\d{4})-(\d\d)-(\d\d)/.exec(String(str));
  if (!m) return '';
  const d = new Date(+m[1], +m[2] - 1, +m[3]);
  return d.toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
}

// Soft round sprite / cloud textures drawn on a canvas.
function glowTexture(size = 128, inner = 0.0, ring = 0) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  const r = size / 2;
  if (ring) {
    const grad = g.createRadialGradient(r, r, 0, r, r, r);
    const w = 0.05;
    grad.addColorStop(0, 'rgba(255,255,255,0)');
    grad.addColorStop(Math.max(0, ring - w * 2.2), 'rgba(255,255,255,0)');
    grad.addColorStop(ring - w * 0.35, 'rgba(255,255,255,0.95)');
    grad.addColorStop(ring, 'rgba(255,255,255,1)');
    grad.addColorStop(Math.min(1, ring + w * 0.8), 'rgba(255,255,255,0.25)');
    grad.addColorStop(Math.min(1, ring + w * 3), 'rgba(255,255,255,0)');
    grad.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = grad;
  } else {
    const grad = g.createRadialGradient(r, r, r * inner, r, r, r);
    grad.addColorStop(0, 'rgba(255,255,255,1)');
    grad.addColorStop(0.25, 'rgba(255,255,255,0.35)');
    grad.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = grad;
  }
  g.fillRect(0, 0, size, size);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}
function cloudTexture(seed, size = 256) {
  const c = document.createElement('canvas');
  c.width = c.height = size;
  const g = c.getContext('2d');
  const r = rng(seed);
  for (let i = 0; i < 70; i++) {
    const x = size * (0.2 + 0.6 * r()), y = size * (0.2 + 0.6 * r());
    const rad = size * (0.05 + 0.22 * r());
    const grad = g.createRadialGradient(x, y, 0, x, y, rad);
    const a = 0.05 + 0.08 * r();
    grad.addColorStop(0, `rgba(255,255,255,${a})`);
    grad.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = grad;
    g.fillRect(0, 0, size, size);
  }
  // fade the edges so the sprite has no visible square
  g.globalCompositeOperation = 'destination-in';
  const edge = g.createRadialGradient(size / 2, size / 2, size * 0.15, size / 2, size / 2, size / 2);
  edge.addColorStop(0, 'rgba(0,0,0,1)');
  edge.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = edge;
  g.fillRect(0, 0, size, size);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

const STAR_VERT = `
attribute float size;
attribute float bright;
attribute float phase;
uniform float uTime;
uniform float uScale;
varying float vBright;
void main() {
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  gl_Position = projectionMatrix * mv;
  float tw = 0.82 + 0.18 * sin(uTime * 1.7 + phase);
  gl_PointSize = clamp(size * uScale / max(-mv.z, 1.0), 1.0, 64.0);
  // fade out anything that drifts right up to the camera, so it never smears into a haze
  vBright = bright * tw * smoothstep(4.0, 32.0, -mv.z);
}`;
// lines that fade out near the camera, so links never streak across the view when you fly in close
const LINE_VERT = `
attribute vec3 lcolor;
varying vec3 vColor;
varying float vDepth;
void main() {
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vDepth = -mv.z;
  vColor = lcolor;
  gl_Position = projectionMatrix * mv;
}`;
const LINE_FRAG = `
uniform float uOpacity;
varying vec3 vColor;
varying float vDepth;
void main() {
  gl_FragColor = vec4(vColor * uOpacity * smoothstep(30.0, 140.0, vDepth), 1.0);
}`;
function fadingLines(positions, colors) {
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(positions), 3));
  geo.setAttribute('lcolor', new THREE.BufferAttribute(new Float32Array(colors), 3));
  const mat = new THREE.ShaderMaterial({
    uniforms: { uOpacity: { value: 1 } }, vertexShader: LINE_VERT, fragmentShader: LINE_FRAG,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
  return new THREE.LineSegments(geo, mat);
}
const STAR_FRAG = `
varying float vBright;
void main() {
  float d = length(gl_PointCoord - 0.5);
  float a = smoothstep(0.5, 0.0, d);
  a = a * a * (0.55 + 0.45 * smoothstep(0.22, 0.0, d));
  gl_FragColor = vec4(vec3(1.0) * vBright, a * vBright);
}`;
const DISK_VERT = `
attribute float radius;
attribute float angle;
attribute float height;
attribute float size;
attribute float bright;
uniform float uTime;
uniform float uScale;
uniform float uInner;
varying float vBright;
void main() {
  float speed = 0.55 * pow(uInner / radius, 1.5);
  float a = angle + uTime * speed;
  vec3 p = vec3(cos(a) * radius, height, sin(a) * radius);
  vec4 mv = modelViewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  gl_PointSize = clamp(size * uScale / max(-mv.z, 1.0), 1.0, 24.0);
  float beam = 0.6 + 0.4 * sin(a + 0.6);
  vBright = bright * beam * smoothstep(4.0, 32.0, -mv.z);
}`;

// ---------------------------------------------------------------------------------------------
// Layout: each folder is a constellation on a ring around the centre; inside it, notes fill a
// flattened ball with the most-linked notes nearest the middle. Deterministic per note path.
export function layoutGalaxy(notes) {
  const folders = [...new Set(notes.map((n) => n.folder))];
  folders.sort((a, b) => {
    const ia = FOLDER_ORDER.indexOf(a), ib = FOLDER_ORDER.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });
  const G = Math.max(folders.length, 1);
  const R = 150 + 7 * G;
  const groups = folders.map((folder, i) => {
    const members = notes.filter((n) => n.folder === folder).sort((a, b) => b.degree - a.degree || a.path.localeCompare(b.path));
    const ang = (i / G) * Math.PI * 2 + 0.35;
    const r = rng(hash('group:' + folder));
    const rad = R * (0.9 + 0.2 * r());
    const anchor = new THREE.Vector3(Math.cos(ang) * rad, (r() - 0.5) * 70, Math.sin(ang) * rad);
    const spread = 9 + 4.2 * Math.sqrt(members.length);
    return { folder, label: groupLabel(folder), anchor, spread, members };
  });
  const golden = Math.PI * (3 - Math.sqrt(5));
  for (const g of groups) {
    const n = g.members.length;
    g.members.forEach((note, k) => {
      const r = rng(hash(note.path));
      const t = (k + 0.5) / n;
      const y = 1 - 2 * t;
      const ring = Math.sqrt(Math.max(0, 1 - y * y));
      const th = golden * k;
      const dir = new THREE.Vector3(Math.cos(th) * ring, y, Math.sin(th) * ring);
      dir.set(dir.x + gauss(r) * 0.25, dir.y + gauss(r) * 0.25, dir.z + gauss(r) * 0.25).normalize();
      const dist = g.spread * (0.18 + 0.82 * Math.cbrt((k + 0.5) / n)) * (0.85 + 0.3 * r());
      note.pos = new THREE.Vector3(g.anchor.x + dir.x * dist, g.anchor.y + dir.y * dist * 0.55, g.anchor.z + dir.z * dist);
    });
  }
  return groups;
}

// ---------------------------------------------------------------------------------------------
export function createGalaxy(container, initialData, host = {}) {
  const opts = Object.assign({ userName: '', autoRotate: true, reducedMotion: false }, host.options || {});
  const icon = host.icon || ((elx, name) => { elx.textContent = ({ 'rotate-ccw': '⟲', minus: '−', plus: '+', 'share-2': '⋰', pause: '❚❚', play: '▶', 'panel-left': '☰' })[name] || '•'; });
  // hidden tabs are display:none (zero size); a minimised window reports visibilityState 'hidden'
  const visible = host.isVisible || (() => container.isConnected && container.offsetWidth > 0 && container.offsetHeight > 0 && document.visibilityState !== 'hidden');

  container.classList.add('brain-galaxy');
  const root = el('div', 'bg-root');
  container.appendChild(root);
  const canvasWrap = el('div', 'bg-canvas');
  root.appendChild(canvasWrap);
  const labelLayer = el('div', 'bg-labels');
  root.appendChild(labelLayer);

  // ---- three.js setup
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  renderer.setClearColor(0x000000, 1);
  canvasWrap.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(50, 1, 0.5, 6000);
  const HOME_VIEW = { pos: new THREE.Vector3(0, 150, 470), target: new THREE.Vector3(0, -12, 0) };
  camera.position.copy(HOME_VIEW.pos);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.rotateSpeed = 0.55;
  controls.zoomSpeed = 0.8;
  controls.minDistance = 40;
  controls.maxDistance = 1400;
  controls.autoRotate = opts.autoRotate && !opts.reducedMotion;
  controls.autoRotateSpeed = 0.18;
  controls.target.copy(HOME_VIEW.target);

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), 0.6, 0, 0.72);
  // keep the glow tight: the widest blur levels would wash the black hole's shadow grey
  bloom.compositeMaterial.uniforms.bloomFactors.value = [1.0, 0.65, 0.3, 0.08, 0.02];
  composer.addPass(bloom);
  composer.addPass(new OutputPass());

  let size = { w: 1, h: 1 };
  const disposables = [];
  const track = (x) => { disposables.push(x); return x; };
  const uniforms = { uTime: { value: 0 }, uScale: { value: 300 } };

  // ---- background: far stars and nebula clouds
  {
    const r = rng(7);
    const N = 5200;
    const pos = new Float32Array(N * 3), size = new Float32Array(N), bright = new Float32Array(N), phase = new Float32Array(N);
    for (let i = 0; i < N; i++) {
      const v = new THREE.Vector3(gauss(r), gauss(r) * 0.8, gauss(r)).normalize().multiplyScalar(1500 + 1100 * r());
      pos.set([v.x, v.y, v.z], i * 3);
      const big = r() < 0.03;
      size[i] = big ? 7 + 6 * r() : 2.2 + 3 * r();
      bright[i] = big ? 0.9 : 0.25 + 0.5 * r();
      phase[i] = r() * 6.28;
    }
    const geo = track(new THREE.BufferGeometry());
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('size', new THREE.BufferAttribute(size, 1));
    geo.setAttribute('bright', new THREE.BufferAttribute(bright, 1));
    geo.setAttribute('phase', new THREE.BufferAttribute(phase, 1));
    const mat = track(new THREE.ShaderMaterial({
      uniforms: { uTime: uniforms.uTime, uScale: { value: 900 } }, vertexShader: STAR_VERT, fragmentShader: STAR_FRAG,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    }));
    scene.add(new THREE.Points(geo, mat));
    for (let i = 0; i < 9; i++) {
      const tex = track(cloudTexture(100 + i));
      const sm = track(new THREE.SpriteMaterial({ map: tex, transparent: true, opacity: 0.012 + 0.014 * r(), depthWrite: false, blending: THREE.AdditiveBlending, color: 0xc8ccd8 }));
      const s = new THREE.Sprite(sm);
      const dir = new THREE.Vector3(gauss(r), gauss(r) * 0.5, gauss(r)).normalize();
      s.position.copy(dir.multiplyScalar(700 + 500 * r()));
      const sc = 900 + 900 * r();
      s.scale.set(sc, sc * (0.5 + 0.4 * r()), 1);
      scene.add(s);
    }
  }

  // ---- the black hole at the centre
  const hole = new THREE.Group();
  scene.add(hole);
  const HOLE_R = 17;
  {
    hole.add(new THREE.Mesh(track(new THREE.SphereGeometry(HOLE_R, 48, 32)), track(new THREE.MeshBasicMaterial({ color: 0x000000 }))));
    const glow = new THREE.Sprite(track(new THREE.SpriteMaterial({ map: track(glowTexture(256, 0.1)), color: 0xd9dce6, transparent: true, opacity: 0.05, depthWrite: false, blending: THREE.AdditiveBlending })));
    glow.scale.set(280, 280, 1);
    glow.renderOrder = -1;
    glow.name = 'glow';
    hole.add(glow);
    // accretion disk
    const r = rng(42);
    const N = 20000, inner = HOLE_R * 1.45, outer = HOLE_R * 5.4;
    const radius = new Float32Array(N), angle = new Float32Array(N), height = new Float32Array(N), size = new Float32Array(N), bright = new Float32Array(N);
    for (let i = 0; i < N; i++) {
      const t = Math.pow(r(), 2.3);
      const rad = inner + (outer - inner) * t;
      radius[i] = rad;
      angle[i] = r() * Math.PI * 2;
      height[i] = gauss(r) * 0.12 * (1 + t * 4);
      size[i] = 0.8 + 1.4 * r() * (1 - t * 0.5);
      bright[i] = Math.min(0.95, 0.05 + 0.85 * Math.pow(inner / rad, 2.2)) * (0.5 + 0.5 * r());
    }
    const geo = track(new THREE.BufferGeometry());
    geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    geo.setAttribute('radius', new THREE.BufferAttribute(radius, 1));
    geo.setAttribute('angle', new THREE.BufferAttribute(angle, 1));
    geo.setAttribute('height', new THREE.BufferAttribute(height, 1));
    geo.setAttribute('size', new THREE.BufferAttribute(size, 1));
    geo.setAttribute('bright', new THREE.BufferAttribute(bright, 1));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), outer * 1.2);
    const mat = track(new THREE.ShaderMaterial({
      uniforms: { uTime: uniforms.uTime, uScale: uniforms.uScale, uInner: { value: inner } }, vertexShader: DISK_VERT, fragmentShader: STAR_FRAG,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    }));
    const disk = new THREE.Points(geo, mat);
    disk.rotation.x = -0.2;
    disk.rotation.z = 0.08;
    hole.add(disk);
    // lensed light: a thin bright ring that always faces the camera, hugging the shadow
    const ring = new THREE.Sprite(track(new THREE.SpriteMaterial({ map: track(glowTexture(512, 0, 0.62)), transparent: true, opacity: 0.6, depthWrite: false, blending: THREE.AdditiveBlending })));
    const ringSize = (HOLE_R * 1.13) / 0.62 * 2;
    ring.scale.set(ringSize, ringSize, 1);
    hole.add(ring);
    // a wider, fainter ring: the far side of the disk bent over the top and bottom
    const halo = new THREE.Sprite(track(new THREE.SpriteMaterial({ map: track(glowTexture(512, 0, 0.62)), color: 0xbfc4d0, transparent: true, opacity: 0.22, depthWrite: false, blending: THREE.AdditiveBlending })));
    const haloSize = (HOLE_R * 1.75) / 0.62 * 2;
    halo.scale.set(haloSize, haloSize * 0.82, 1);
    hole.add(halo);
    // the far side of the disk, bent around the shadow by gravity: a camera-facing ring of light,
    // brightest over the top and under the bottom
    const L = 7000;
    const lpos = new Float32Array(L * 3), lsize = new Float32Array(L), lbright = new Float32Array(L), lphase = new Float32Array(L);
    for (let i = 0; i < L; i++) {
      const th = r() * Math.PI * 2;
      const rad = HOLE_R * (1.22 + Math.pow(r(), 2.2) * 0.75);
      const vert = Math.pow(Math.abs(Math.sin(th)), 0.6);
      lpos.set([Math.cos(th) * rad * 1.04, Math.sin(th) * rad * 0.9, 0], i * 3);
      lsize[i] = 0.9 + 1.5 * r();
      lbright[i] = (0.12 + 0.75 * vert) * Math.pow((HOLE_R * 1.22) / rad, 2.2) * (0.6 + 0.4 * r());
      lphase[i] = r() * 6.28;
    }
    const lgeo = track(new THREE.BufferGeometry());
    lgeo.setAttribute('position', new THREE.BufferAttribute(lpos, 3));
    lgeo.setAttribute('size', new THREE.BufferAttribute(lsize, 1));
    lgeo.setAttribute('bright', new THREE.BufferAttribute(lbright, 1));
    lgeo.setAttribute('phase', new THREE.BufferAttribute(lphase, 1));
    const lens = new THREE.Points(lgeo, track(new THREE.ShaderMaterial({
      uniforms, vertexShader: STAR_VERT, fragmentShader: STAR_FRAG, transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending,
    })));
    lens.name = 'lens';
    lens.renderOrder = 2;
    hole.add(lens);
    // dust around it
    const D = 2600;
    const dpos = new Float32Array(D * 3), dsize = new Float32Array(D), dbright = new Float32Array(D), dphase = new Float32Array(D);
    for (let i = 0; i < D; i++) {
      const v = new THREE.Vector3(gauss(r), gauss(r) * 0.45, gauss(r)).normalize().multiplyScalar(outer * 1.1 + Math.abs(gauss(r)) * 26);
      dpos.set([v.x, v.y, v.z], i * 3);
      dsize[i] = 0.7 + 1.3 * r();
      dbright[i] = 0.05 + 0.18 * r();
      dphase[i] = r() * 6.28;
    }
    const dgeo = track(new THREE.BufferGeometry());
    dgeo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), outer * 4);
    dgeo.setAttribute('position', new THREE.BufferAttribute(dpos, 3));
    dgeo.setAttribute('size', new THREE.BufferAttribute(dsize, 1));
    dgeo.setAttribute('bright', new THREE.BufferAttribute(dbright, 1));
    dgeo.setAttribute('phase', new THREE.BufferAttribute(dphase, 1));
    const dust = new THREE.Points(dgeo, track(new THREE.ShaderMaterial({
      uniforms, vertexShader: STAR_VERT, fragmentShader: STAR_FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    })));
    dust.name = 'dust';
    hole.add(dust);
  }

  // ---- notes, links and constellation labels (rebuilt on every data update)
  let data = null, groups = [], notes = [], byPath = new Map();
  let starPoints = null, linkLines = null, spokeLines = null, hiLines = null;
  let anchorEls = [], noteLabelEls = [];
  const homeLabel = el('button', 'bg-home', 'Home');
  labelLayer.appendChild(homeLabel);
  homeLabel.addEventListener('click', () => { if (data && data.homePath && host.openNote) host.openNote(data.homePath); });

  function clearGraph() {
    for (const obj of [starPoints, linkLines, spokeLines, hiLines]) {
      if (!obj) continue;
      scene.remove(obj);
      obj.geometry.dispose();
      obj.material.dispose();
    }
    starPoints = linkLines = spokeLines = hiLines = null;
    for (const e of [...anchorEls, ...noteLabelEls]) e.el.remove();
    anchorEls = [];
    noteLabelEls = [];
  }

  function buildGraph() {
    clearGraph();
    notes = data.notes.filter((n) => n.path !== data.homePath).map((n) => ({ ...n }));
    byPath = new Map(notes.map((n, i) => [n.path, i]));
    // degree, counting links in both directions (maps excluded: they link to everything)
    const deg = new Array(notes.length).fill(0);
    const edges = [];
    const seen = new Set();
    notes.forEach((n, i) => {
      if (n.folder === '70 Maps') return;
      for (const t of n.links || []) {
        const j = byPath.get(t);
        if (j == null || j === i || notes[j].folder === '70 Maps') continue;
        const key = i < j ? `${i}:${j}` : `${j}:${i}`;
        if (seen.has(key)) continue;
        seen.add(key);
        edges.push([i, j]);
        deg[i]++; deg[j]++;
      }
    });
    notes.forEach((n, i) => { n.degree = deg[i]; });
    groups = layoutGalaxy(notes);

    // stars
    const N = notes.length;
    const pos = new Float32Array(N * 3), size = new Float32Array(N), bright = new Float32Array(N), phase = new Float32Array(N);
    notes.forEach((n, i) => {
      pos.set([n.pos.x, n.pos.y, n.pos.z], i * 3);
      size[i] = 3.2 + 1.9 * Math.sqrt(n.degree) + (n.status === 'active' ? 2.5 : 0);
      n.baseBright = Math.min(1.1, 0.42 + 0.08 * Math.sqrt(n.degree) + (n.status === 'active' ? 0.3 : 0));
      bright[i] = n.baseBright;
      phase[i] = (hash(n.path) % 628) / 100;
    });
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('size', new THREE.BufferAttribute(size, 1));
    geo.setAttribute('bright', new THREE.BufferAttribute(bright, 1));
    geo.setAttribute('phase', new THREE.BufferAttribute(phase, 1));
    starPoints = new THREE.Points(geo, new THREE.ShaderMaterial({
      uniforms, vertexShader: STAR_VERT, fragmentShader: STAR_FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    }));
    scene.add(starPoints);

    // links between notes: brighter inside a constellation, faint between constellations
    const lp = [], lc = [];
    for (const [i, j] of edges) {
      const a = notes[i], b = notes[j];
      const k = a.folder === b.folder ? 0.09 : 0.007;
      lp.push(a.pos.x, a.pos.y, a.pos.z, b.pos.x, b.pos.y, b.pos.z);
      lc.push(k, k, k * 1.08, k, k, k * 1.08);
    }
    linkLines = fadingLines(lp, lc);
    scene.add(linkLines);

    // faint spokes from each constellation's centre to its stars, and from the centres to Home
    const sp = [];
    for (const g of groups) {
      for (const n of g.members) sp.push(g.anchor.x, g.anchor.y, g.anchor.z, n.pos.x, n.pos.y, n.pos.z);
      const inner = g.anchor.clone().setLength(HOLE_R * 6);
      sp.push(g.anchor.x, g.anchor.y, g.anchor.z, inner.x, inner.y, inner.z);
    }
    const spc = [];
    for (let i = 0; i < sp.length; i += 3) spc.push(0.6 * 0.06, 0.63 * 0.06, 0.69 * 0.06);
    spokeLines = fadingLines(sp, spc);
    scene.add(spokeLines);

    const hgeo = new THREE.BufferGeometry();
    hgeo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(6 * 400), 3));
    hgeo.setDrawRange(0, 0);
    hiLines = new THREE.LineSegments(hgeo, new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.4, depthWrite: false, blending: THREE.AdditiveBlending }));
    hiLines.frustumCulled = false;
    scene.add(hiLines);
    notes.forEach((n) => { n.edges = []; });
    edges.forEach(([i, j]) => { notes[i].edges.push(j); notes[j].edges.push(i); });

    // constellation labels
    for (const g of groups) {
      const b = el('button', 'bg-anchor');
      b.appendChild(el('span', 'bg-anchor-ring'));
      const txt = el('span', 'bg-anchor-text');
      txt.appendChild(el('span', 'bg-anchor-name', g.label));
      txt.appendChild(el('span', 'bg-anchor-count', `${g.members.length} ${g.members.length === 1 ? 'note' : 'notes'}`));
      b.appendChild(txt);
      b.addEventListener('click', () => flyTo(g.anchor, Math.max(70, g.spread * 4.2)));
      labelLayer.appendChild(b);
      anchorEls.push({ el: b, pos: g.anchor });
    }
    // names of the brightest stars, shown when the camera is close
    const named = notes.filter((n) => n.status === 'active' || n.degree >= 6).sort((a, b) => b.degree - a.degree).slice(0, 40);
    for (const n of named) {
      const l = el('div', 'bg-note-label', n.title);
      labelLayer.appendChild(l);
      noteLabelEls.push({ el: l, pos: n.pos, note: n });
    }
    applySearch(searchInput.value);
  }

  // ---- side panel
  const panel = el('div', 'bg-panel');
  root.appendChild(panel);
  const panelToggle = el('button', 'bg-panel-toggle');
  panelToggle.setAttribute('aria-label', 'Show or hide the panel');
  icon(panelToggle, 'panel-left');
  root.appendChild(panelToggle);
  let panelOpen = container.clientWidth > 720 || container.clientWidth === 0;
  const setPanel = (open) => { panelOpen = open; root.classList.toggle('bg-panel-closed', !open); applyOffset(); };
  panelToggle.addEventListener('click', () => setPanel(!panelOpen));
  setPanel(panelOpen);
  const searchInput = el('input', 'bg-search');
  searchInput.type = 'search';
  searchInput.placeholder = 'Find a star…';
  searchInput.spellcheck = false;
  let clockEl = null, clockSub = null;

  function greeting() {
    const h = new Date().getHours();
    const part = h < 5 ? 'Good night' : h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening';
    return opts.userName ? `${part}, ${opts.userName}` : part;
  }
  function row(parent, title, sub, onClick, cls) {
    const r = el(onClick ? 'button' : 'div', 'bg-row' + (cls ? ' ' + cls : ''));
    r.appendChild(el('span', 'bg-row-title', title));
    if (sub) r.appendChild(el('span', 'bg-row-sub', sub));
    if (onClick) r.addEventListener('click', onClick);
    parent.appendChild(r);
    return r;
  }
  function section(title, extra) {
    const s = el('div', 'bg-section');
    const h = el('div', 'bg-section-head');
    h.appendChild(el('span', null, title));
    if (extra) h.appendChild(el('span', 'bg-section-extra', extra));
    s.appendChild(h);
    panel.appendChild(s);
    return s;
  }
  function renderPanel() {
    panel.textContent = '';
    const all = data.notes;
    const head = el('div', 'bg-head');
    head.appendChild(el('div', 'bg-greet', greeting()));
    const now = new Date();
    head.appendChild(el('div', 'bg-date', now.toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' })));
    const latest = Math.max(0, ...all.map((n) => n.mtime || 0));
    const dayStart = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime();
    const today = all.filter((n) => (n.mtime || 0) >= dayStart).length;
    head.appendChild(el('div', 'bg-meta', `Brain updated ${ago(latest)} · ${today} ${today === 1 ? 'note' : 'notes'} changed today`));
    panel.appendChild(head);
    panel.appendChild(searchInput);

    const quick = el('div', 'bg-quick');
    row(quick, "Today's note", shortDate(now.toISOString().slice(0, 10)), () => host.openDaily && host.openDaily(), 'bg-row-strong');
    const nowNote = all.find((n) => n.path === '70 Maps/Now.md');
    if (nowNote) row(quick, 'Now', 'what agents read first', () => host.openNote && host.openNote(nowNote.path));
    panel.appendChild(quick);

    const active = all.filter((n) => n.folder === '10 Projects' && n.status === 'active')
      .sort((a, b) => String(b.date || '').localeCompare(String(a.date || ''))).slice(0, 5);
    if (active.length) {
      const s = section('Active projects', String(all.filter((n) => n.folder === '10 Projects' && n.status === 'active').length));
      for (const n of active) row(s, n.title, shortDate(n.date), () => host.openNote && host.openNote(n.path));
    }
    const sessions = all.filter((n) => n.folder === '30 Sessions')
      .sort((a, b) => String(b.date || '').localeCompare(String(a.date || '')) || (b.mtime || 0) - (a.mtime || 0)).slice(0, 4);
    if (sessions.length) {
      const s = section('Recent sessions');
      for (const n of sessions) row(s, n.title.replace(/^\d{4}-\d\d-\d\d\s+/, ''), shortDate(n.date), () => host.openNote && host.openNote(n.path));
    }
    const open = all.reduce((a, n) => a + (n.folder === '70 Maps' ? 0 : n.openTasks || 0), 0);
    const sec = all.reduce((a, n) => a + (n.folder === '70 Maps' ? 0 : n.securityTasks || 0), 0);
    const s = section('Open items');
    const openNote = all.find((n) => n.path === '70 Maps/Open items.md');
    row(s, `${open} to do`, 'across all notes', openNote && host.openNote ? () => host.openNote(openNote.path) : null);
    if (sec) row(s, `${sec} security ${sec === 1 ? 'to-do' : 'to-dos'}`, 'rotate keys', nowNote && host.openNote ? () => host.openNote(nowNote.path) : null, 'bg-row-alert');

    const clock = el('div', 'bg-section bg-clock');
    clockEl = el('div', 'bg-clock-time');
    clockSub = el('div', 'bg-clock-sub');
    clock.appendChild(clockEl);
    clock.appendChild(clockSub);
    panel.appendChild(clock);
    tickClock();

    const links = notes.reduce((a, n) => a + n.edges.length, 0) / 2;
    panel.appendChild(el('div', 'bg-foot', `${all.length} notes · ${links} links · ${groups.length} constellations`));
  }
  function tickClock() {
    if (!clockEl) return;
    const now = new Date();
    clockEl.textContent = now.toLocaleTimeString(undefined, { hour: 'numeric', minute: '2-digit' });
    let city = '';
    try { city = (Intl.DateTimeFormat().resolvedOptions().timeZone || '').split('/').pop().replace(/_/g, ' '); } catch (e) { /* no time zone */ }
    clockSub.textContent = city ? `${city} · ${now.toLocaleDateString(undefined, { weekday: 'short' })}` : '';
  }
  const clockTimer = setInterval(tickClock, 15000);

  // ---- search: matching stars stay bright, the rest dim
  function applySearch(q) {
    if (!starPoints) return;
    const b = starPoints.geometry.getAttribute('bright');
    const query = String(q || '').trim().toLowerCase();
    let first = null;
    notes.forEach((n, i) => {
      const hit = !query || n.title.toLowerCase().includes(query) || (n.aliases || []).some((a) => String(a).toLowerCase().includes(query)) || n.path.toLowerCase().includes(query);
      if (hit && query && !first) first = n;
      b.array[i] = hit ? (query ? Math.max(1.1, n.baseBright) : n.baseBright) : 0.06;
    });
    b.needsUpdate = true;
    linkLines.material.uniforms.uOpacity.value = query ? 0.3 : 1;
    return first;
  }
  searchInput.addEventListener('input', () => applySearch(searchInput.value));
  searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      const n = applySearch(searchInput.value);
      if (n) { flyTo(n.pos, 60); if (host.openNote) host.openNote(n.path); }
    } else if (e.key === 'Escape') { searchInput.value = ''; applySearch(''); }
  });

  // ---- toolbar
  const bar = el('div', 'bg-toolbar');
  root.appendChild(bar);
  function tool(name, label, fn) {
    const b = el('button', 'bg-tool');
    b.setAttribute('aria-label', label);
    b.title = label;
    icon(b, name);
    b.addEventListener('click', fn);
    bar.appendChild(b);
    return b;
  }
  tool('rotate-ccw', 'Back to the overview', () => flyHome());
  tool('minus', 'Zoom out', () => dolly(1.35));
  tool('plus', 'Zoom in', () => dolly(1 / 1.35));
  let linksOn = true;
  const linkBtn = tool('share-2', 'Show or hide links', () => {
    linksOn = !linksOn;
    linkBtn.classList.toggle('is-off', !linksOn);
    if (linkLines) linkLines.visible = linksOn;
    if (spokeLines) spokeLines.visible = linksOn;
  });
  const spinBtn = tool(controls.autoRotate ? 'pause' : 'play', 'Pause or resume the drift', () => {
    controls.autoRotate = !controls.autoRotate;
    spinBtn.textContent = '';
    icon(spinBtn, controls.autoRotate ? 'pause' : 'play');
  });
  root.appendChild(el('div', 'bg-hint', 'Drag to orbit · Scroll to zoom · Click a star to open it'));

  // ---- camera moves
  let flight = null;
  function flyTo(target, distance) {
    const dir = camera.position.clone().sub(controls.target).normalize();
    flight = {
      t0: performance.now(), dur: opts.reducedMotion ? 1 : 1100,
      fromPos: camera.position.clone(), fromTarget: controls.target.clone(),
      toTarget: target.clone(), toPos: target.clone().add(dir.multiplyScalar(distance)),
    };
  }
  function flyHome() {
    flight = { t0: performance.now(), dur: opts.reducedMotion ? 1 : 1200, fromPos: camera.position.clone(), fromTarget: controls.target.clone(), toTarget: HOME_VIEW.target.clone(), toPos: HOME_VIEW.pos.clone() };
  }
  function dolly(f) {
    const off = camera.position.clone().sub(controls.target);
    const len = THREE.MathUtils.clamp(off.length() * f, controls.minDistance, controls.maxDistance);
    flyTo(controls.target, len);
  }

  // ---- hover and click (screen-space picking)
  const tip = el('div', 'bg-tip');
  root.appendChild(tip);
  let hover = -1, down = null;
  const v3 = new THREE.Vector3();
  function project(p) {
    v3.copy(p).project(camera);
    return { x: (v3.x * 0.5 + 0.5) * size.w, y: (-v3.y * 0.5 + 0.5) * size.h, z: v3.z };
  }
  function pick(x, y) {
    let best = -1, bestD = 14 * 14;
    notes.forEach((n, i) => {
      const s = project(n.pos);
      if (s.z > 1) return;
      const d = (s.x - x) ** 2 + (s.y - y) ** 2;
      if (d < bestD) { bestD = d; best = i; }
    });
    return best;
  }
  function setHover(i, x, y) {
    if (i !== hover) {
      hover = i;
      const arr = hiLines.geometry.getAttribute('position');
      let k = 0;
      if (i >= 0) {
        const a = notes[i];
        for (const j of a.edges.slice(0, 400)) {
          const b = notes[j];
          arr.array.set([a.pos.x, a.pos.y, a.pos.z, b.pos.x, b.pos.y, b.pos.z], k * 6);
          k++;
        }
      }
      arr.needsUpdate = true;
      hiLines.geometry.setDrawRange(0, k * 2);
      renderer.domElement.style.cursor = i >= 0 ? 'pointer' : '';
      if (i >= 0) {
        const n = notes[i];
        tip.textContent = '';
        tip.appendChild(el('div', 'bg-tip-title', n.title));
        const meta = [groupLabel(n.folder), n.status, shortDate(n.date), `${n.edges.length} links`].filter(Boolean).join(' · ');
        tip.appendChild(el('div', 'bg-tip-meta', meta));
        if (n.summary) tip.appendChild(el('div', 'bg-tip-sum', n.summary));
      }
      tip.classList.toggle('is-on', i >= 0);
    }
    if (i >= 0) {
      const tw = tip.offsetWidth || 240;
      tip.style.left = `${Math.min(x + 16, size.w - tw - 12)}px`;
      tip.style.top = `${Math.min(y + 16, size.h - (tip.offsetHeight || 80) - 12)}px`;
    }
  }
  const onMove = (e) => {
    const r = renderer.domElement.getBoundingClientRect();
    const x = e.clientX - r.left, y = e.clientY - r.top;
    if (down && e.buttons) { setHover(-1); return; }
    setHover(pick(x, y), x, y);
  };
  const onDown = (e) => { down = { x: e.clientX, y: e.clientY }; flight = null; };
  const onUp = (e) => {
    if (!down) return;
    const moved = Math.hypot(e.clientX - down.x, e.clientY - down.y);
    down = null;
    if (moved > 5) return;
    const r = renderer.domElement.getBoundingClientRect();
    const i = pick(e.clientX - r.left, e.clientY - r.top);
    if (i >= 0 && host.openNote) host.openNote(notes[i].path);
  };
  const onLeave = () => setHover(-1);
  renderer.domElement.addEventListener('pointermove', onMove);
  renderer.domElement.addEventListener('pointerdown', onDown);
  renderer.domElement.addEventListener('pointerup', onUp);
  renderer.domElement.addEventListener('pointerleave', onLeave);

  // ---- sizing and the render loop
  function applyOffset() {
    const w = size.w, h = size.h;
    const shift = panelOpen && w > 900 ? 155 : 0;
    if (shift) camera.setViewOffset(w, h, -shift, 0, w, h);
    else camera.clearViewOffset();
    camera.updateProjectionMatrix();
  }
  function resize() {
    const w = Math.max(container.clientWidth, 1), h = Math.max(container.clientHeight, 1);
    if (w === size.w && h === size.h) return;
    size = { w, h };
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = '100%';
    renderer.domElement.style.height = '100%';
    composer.setSize(w, h);
    bloom.resolution.set(w, h);
    camera.aspect = w / h;
    applyOffset();
    uniforms.uScale.value = h * 0.9;
  }
  const ro = new ResizeObserver(resize);
  ro.observe(container);
  resize();

  function placeLabels() {
    const camDist = camera.position.distanceTo(controls.target);
    const hs = project(new THREE.Vector3(0, -HOLE_R * 2.6, 0));
    homeLabel.style.transform = `translate(${hs.x}px, ${hs.y}px) translate(-50%, 0)`;
    homeLabel.style.display = hs.z < 1 ? '' : 'none';
    for (const a of anchorEls) {
      const s = project(a.pos);
      a.el.style.display = s.z < 1 ? '' : 'none';
      a.el.style.transform = `translate(${s.x}px, ${s.y}px)`;
      const d = camera.position.distanceTo(a.pos);
      a.el.style.opacity = String(THREE.MathUtils.clamp(1.4 - d / 1400, 0.35, 1));
    }
    for (const l of noteLabelEls) {
      const d = camera.position.distanceTo(l.pos);
      const o = THREE.MathUtils.clamp((260 - d) / 140, 0, 0.85);
      if (o <= 0.02) { l.el.style.display = 'none'; continue; }
      const s = project(l.pos);
      if (s.z > 1) { l.el.style.display = 'none'; continue; }
      l.el.style.display = '';
      l.el.style.opacity = String(o);
      l.el.style.transform = `translate(${s.x}px, ${s.y}px) translate(-50%, 9px)`;
    }
    root.classList.toggle('bg-far', camDist > 900);
  }

  let raf = 0, slow = 0, last = performance.now(), alive = true;
  const t0 = performance.now();
  function frame(now) {
    if (!alive) return;
    if (!visible()) { slow = setTimeout(() => { raf = requestAnimationFrame(frame); }, 400); return; }
    raf = requestAnimationFrame(frame);
    const dt = Math.min((now - last) / 1000, 0.1);
    last = now;
    if (!opts.reducedMotion) uniforms.uTime.value = (now - t0) / 1000;
    if (flight) {
      const k = Math.min((now - flight.t0) / flight.dur, 1);
      const e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      camera.position.lerpVectors(flight.fromPos, flight.toPos, e);
      controls.target.lerpVectors(flight.fromTarget, flight.toTarget, e);
      if (k >= 1) flight = null;
    }
    const lens = hole.getObjectByName('lens');
    if (lens) lens.quaternion.copy(camera.quaternion);
    // the soft glow around Home reads as haze from afar but greys out the sky up close: fade it as you fly in
    const glow = hole.getObjectByName('glow');
    if (glow) glow.material.opacity = 0.05 * THREE.MathUtils.smoothstep(camera.position.length(), 120, 420);
    const dust = hole.getObjectByName('dust');
    if (dust && !opts.reducedMotion) dust.rotation.y += dt * 0.02;
    controls.update(dt);
    resize();
    placeLabels();
    composer.render(dt);
  }
  raf = requestAnimationFrame(frame);

  function setData(d) {
    data = d;
    buildGraph();
    renderPanel();
  }
  setData(initialData);

  return {
    update: setData,
    setOptions(o) {
      Object.assign(opts, o || {});
      controls.autoRotate = opts.autoRotate && !opts.reducedMotion;
      spinBtn.textContent = '';
      icon(spinBtn, controls.autoRotate ? 'pause' : 'play');
      renderPanel();
    },
    focus(path) {
      const i = byPath.get(path);
      if (i != null) flyTo(notes[i].pos, 60);
    },
    renderOnce() { resize(); placeLabels(); composer.render(0.016); },
    destroy() {
      alive = false;
      cancelAnimationFrame(raf);
      clearTimeout(slow);
      clearInterval(clockTimer);
      ro.disconnect();
      renderer.domElement.removeEventListener('pointermove', onMove);
      renderer.domElement.removeEventListener('pointerdown', onDown);
      renderer.domElement.removeEventListener('pointerup', onUp);
      renderer.domElement.removeEventListener('pointerleave', onLeave);
      clearGraph();
      controls.dispose();
      for (const x of disposables) { try { x.dispose(); } catch (e) { /* already gone */ } }
      composer.dispose();
      renderer.dispose();
      renderer.forceContextLoss();
      root.remove();
      container.classList.remove('brain-galaxy');
    },
  };
}
