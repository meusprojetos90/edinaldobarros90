// Memória da Alma — personagens fixos e peças de cenário da marca (sobre o motor do Kit E-se).
import * as THREE from 'three';
import { rng, smooth } from './core.js';
import { makeChar, canvasTex } from './char.js';
import { box, std, glowSprite, softBlob } from './kit.js';

/* ---------- PERSONAGENS (nunca mudar a aparência) ---------- */
export const terapeuta = (o = {}) => makeChar({ outfit: 'blazer', pele: 'clara', glasses: true, barba: '#6B5A4E', hair: 'old', hairc: '#6B5A4E', glow: .12, ...o });
export const voce = (o = {}) => makeChar({ outfit: 'voce', pele: 'clara', cachecol: true, glow: .14, ...o });
export const marina = (o = {}) => makeChar({ outfit: 'azul', pele: 'clara', hair: 'long', hairc: '#5A3420', hairhi: '#7A4A2E', lash: true, glow: .16, ...o });
export const medico = (o = {}) => makeChar({ outfit: 'jaleco', pele: 'clara', hair: 'bob', hairc: '#2E2A2A', glow: .08, ...o });

/* ---------- LUZ ---------- */
export function luzes(c, { sol = '#FFE2B8', forca = 1.6, pos = [-6, 9, 6], ceu = '#B9B4E8', chao = '#3a2a22', hemi = .6, sombra = 14 } = {}) {
  c.add(new THREE.HemisphereLight(ceu, chao, hemi));
  const d = new THREE.DirectionalLight(sol, forca); d.position.set(...pos); d.castShadow = true; d.shadow.mapSize.set(2048, 2048);
  Object.assign(d.shadow.camera, { left: -sombra, right: sombra, top: sombra, bottom: -sombra, far: 80 }); d.shadow.bias = -.0004; c.add(d); return d;
}
/** feixe de luz diagonal (janela/persiana) */
export function feixe(c, x, y, z, w, h, rotZ = -.5, col = '#FFE3B0', op = .22, rotY = 0) {
  const t = canvasTex(64, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, '#ffffff00'); g.fillStyle = gr; g.fillRect(0, 0, 64, 256); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, color: col, transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
  m.position.set(x, y, z); m.rotation.set(0, rotY, rotZ); c.add(m); return m;
}

/* ---------- TEXTURAS ---------- */
export function piso(w, l, base = '#6D4A33', rep = 5) {
  const t = canvasTex(1024, 1024, (x) => { x.fillStyle = base; x.fillRect(0, 0, 1024, 1024); const R = rng(8); for (let i = 0; i < 11; i++) { const px = i * 94; x.fillStyle = `rgba(${R() < .5 ? '255,220,180' : '20,10,5'},${R() * .13})`; x.fillRect(px, 0, 94, 1024); x.fillStyle = '#21140D'; x.fillRect(px, 0, 4, 1024); let y = R() * 300; while (y < 1024) { x.fillRect(px, y, 94, 3); y += 340 + R() * 300; } } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(w / rep, l / rep);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), new THREE.MeshStandardMaterial({ map: t, roughness: .55 })); m.rotation.x = -Math.PI / 2; m.receiveShadow = true; return m;
}
export function papelParede(a = '#2F3B66', b = '#28325A', ponto = '#E0A63F55', rx = 5, ry = 2) {
  const t = canvasTex(512, 512, (x) => { x.fillStyle = a; x.fillRect(0, 0, 512, 512); for (let i = 0; i < 8; i += 2) { x.fillStyle = b; x.fillRect(i * 64, 0, 64, 512); } x.fillStyle = ponto; for (let p = 16; p < 512; p += 64) for (let q = 32; q < 512; q += 64) { x.beginPath(); x.arc(p, q, 4, 0, 7); x.fill(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); return new THREE.MeshStandardMaterial({ map: t, roughness: .95 });
}
function quadroTex(fundo, desenho) { return canvasTex(400, 500, (x) => { x.fillStyle = '#6B4A30'; x.fillRect(0, 0, 400, 500); x.fillStyle = fundo; x.fillRect(26, 26, 348, 448); desenho(x); }); }
export function quadro(c, x, y, z, w, h, fundo, desenho, rotY = 0) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: quadroTex(fundo, desenho), roughness: .7 })); m.position.set(x, y, z); m.rotation.y = rotY; c.add(m); return m; }

/* ---------- MÓVEIS ---------- */
export function planta(c, x, z, s = 1) { const g = new THREE.Group(); const vaso = new THREE.Mesh(new THREE.CylinderGeometry(.22 * s, .16 * s, .4 * s, 20), std('#C0703F')); vaso.position.y = .2 * s; vaso.castShadow = true; g.add(vaso); const R = rng(Math.floor(x * 10 + z)); for (let i = 0; i < 9; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(.22 * s, 10, 8), std(['#3B6636', '#4E7F3F', '#2E5A2C'][i % 3])); f.scale.set(.5, 1.4, .25); f.position.set((R() - .5) * .4 * s, (.55 + R() * .5) * s, (R() - .5) * .3 * s); f.rotation.set(R() - .5, R() * 3, (R() - .5) * 1.4); f.castShadow = true; g.add(f); } g.position.set(x, 0, z); c.add(g); return g; }
export function abajurSal(c, x, y, z, forca = 2.4) { const g = new THREE.Group(); const p = new THREE.Mesh(new THREE.DodecahedronGeometry(.16, 0), new THREE.MeshStandardMaterial({ color: '#F2A65A', emissive: '#FF9A4A', emissiveIntensity: 1.4, roughness: .4 })); p.scale.set(1, 1.35, 1); p.position.set(x, y + .2, z); g.add(p); g.add(box(.22, .06, .22, '#5E3B20', x, y + .03, z)); const l = new THREE.PointLight('#FFB06A', forca, 6, 1.6); l.position.set(x, y + .3, z + .1); g.add(l); const gl = glowSprite('#FFB06A', 1.2, .55); gl.position.set(x, y + .22, z + .02); g.add(gl); c.add(g); return g; }
export function divan(c, x, z, col = '#C9A87A') { const g = new THREE.Group(); g.add(box(2.1, .42, .8, col, 0, .42, 0)); g.add(box(2.1, .12, .8, '#B58F60', 0, .2, 0)); const enc = box(.45, .55, .8, col, -.95, .78, 0); enc.rotation.z = .35; g.add(enc); for (const sx of [-.95, .95]) g.add(box(.08, .2, .08, '#3a2a1e', sx, .08, .3)); g.position.set(x, 0, z); c.add(g); return g; }
export function poltrona(c, x, z, col = '#7A5638', rotY = 0) { const g = new THREE.Group(); g.add(box(.9, .45, .85, col, 0, .45, 0)); g.add(box(.9, .9, .2, col, 0, .9, -.35)); g.add(box(.16, .35, .85, '#6A4830', -.45, .75, 0)); g.add(box(.16, .35, .85, '#6A4830', .45, .75, 0)); g.position.set(x, 0, z); g.rotation.y = rotY; c.add(g); return g; }
export function estante(c, x, z, rotY = 0) { const g = new THREE.Group(); g.add(box(1.4, 2.2, .35, '#5E3B24', 0, 1.1, 0)); const R = rng(x * 7 + 3); for (let s = 0; s < 4; s++) { g.add(box(1.3, .04, .32, '#7A4F30', 0, .35 + s * .5, .02)); let bx = -.6; while (bx < .55) { const w = .05 + R() * .07, h = .25 + R() * .15; g.add(box(w, h, .22, ['#C64236', '#36AEA2', '#E0A63F', '#2A2F66', '#8C7BC4', '#F2EBD9'][Math.floor(R() * 6)], bx + w / 2, .37 + s * .5 + h / 2, .03)); bx += w + .01; } } g.position.set(x, 0, z); g.rotation.y = rotY; c.add(g); return g; }
export function janela(c, x, y, z, w, h, rotY = 0, ceu = ['#F5C870', '#E78A5A']) { const t = canvasTex(256, 320, (g) => { const gr = g.createLinearGradient(0, 0, 0, 320); gr.addColorStop(0, ceu[0]); gr.addColorStop(1, ceu[1]); g.fillStyle = gr; g.fillRect(0, 0, 256, 320); g.fillStyle = '#F4EBDD'; g.fillRect(124, 0, 8, 320); g.fillRect(0, 150, 256, 8); g.fillStyle = '#D69A6A'; g.fillRect(0, 0, 40, 320); g.fillRect(216, 0, 40, 320); }); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: '#ffffff', emissiveIntensity: .9 })); m.position.set(x, y, z); m.rotation.y = rotY; c.add(m); c.add(box(w + .14, .08, .2, '#F4EBDD', x, y - h / 2, z + .06)); return m; }

/** sala de terapia completa (parede índigo, piso de madeira, estante, quadro, planta, abajur, janela com feixe) */
export function salaTerapia(c) {
  c.add(piso(14, 12)); const w = new THREE.Mesh(new THREE.PlaneGeometry(14, 5.2), papelParede()); w.position.set(0, 2.6, -2.6); w.receiveShadow = true; c.add(w);
  const sw = new THREE.Mesh(new THREE.PlaneGeometry(10, 5.2), papelParede()); sw.rotation.y = Math.PI / 2; sw.position.set(-3.4, 2.6, 2); sw.receiveShadow = true; c.add(sw);
  c.add(box(14, .9, .06, '#E9E2D2', 0, .45, -2.56)); c.add(box(14, .08, .1, '#FFF8EA', 0, .92, -2.55));
  janela(c, -3.37, 2.2, -.6, 1.4, 1.8, Math.PI / 2); feixe(c, -1.6, 1.4, -.6, 1.3, 5, -.9, '#FFD9A0', .16, Math.PI / 2);
  estante(c, 2.4, -2.35); planta(c, -2.6, -1.9, 1.2); planta(c, 3.6, -.6, .9);
  quadro(c, -.6, 2.6, -2.55, .9, 1.1, '#E9D3AC', (x) => { x.strokeStyle = '#E0A63F'; x.lineWidth = 10; x.beginPath(); for (let a = 0; a < 18; a += .1) { const r = 8 + a * 8; x.lineTo(200 + Math.cos(a) * r, 250 + Math.sin(a) * r); } x.stroke(); });
  quadro(c, .6, 2.75, -2.55, .6, .75, '#2A2F66', (x) => { x.fillStyle = '#F5C870'; x.beginPath(); x.arc(200, 220, 70, 0, 7); x.fill(); x.fillStyle = '#FBF3E2'; for (let i = 0; i < 30; i++) { x.fillRect(60 + (i * 97) % 280, 60 + (i * 53) % 380, 4, 4); } });
  const tap = new THREE.Mesh(new THREE.PlaneGeometry(4.4, 3), new THREE.MeshStandardMaterial({ map: canvasTex(512, 360, (x) => { x.fillStyle = '#7A3F3A'; x.fillRect(0, 0, 512, 360); x.strokeStyle = '#E0A63F'; x.lineWidth = 8; x.strokeRect(20, 20, 472, 320); x.fillStyle = '#8E4C44'; x.fillRect(50, 50, 412, 260); }), roughness: 1 })); tap.rotation.x = -Math.PI / 2; tap.position.set(0, .012, .6); tap.receiveShadow = true; c.add(tap);
}

/* ---------- AMBIENTES EXTERNOS ---------- */
export function mar(c, { z = -6, w = 80, l = 60, a = '#3C8FA8', b = '#1E5B78', espuma = '#F4F8F6' } = {}) {
  const t = canvasTex(512, 512, (x) => { const g = x.createLinearGradient(0, 0, 0, 512); g.addColorStop(0, b); g.addColorStop(1, a); x.fillStyle = g; x.fillRect(0, 0, 512, 512); x.strokeStyle = '#ffffff22'; x.lineWidth = 3; for (let i = 0; i < 40; i++) { x.beginPath(); x.moveTo((i * 71) % 512, (i * 37) % 512); x.lineTo((i * 71) % 512 + 40, (i * 37) % 512); x.stroke(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 4);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), new THREE.MeshStandardMaterial({ map: t, roughness: .25, metalness: .1 })); m.rotation.x = -Math.PI / 2; m.position.set(0, .02, z - l / 2); m.receiveShadow = true; c.add(m);
  const esp = []; for (let i = 0; i < 3; i++) { const e = new THREE.Mesh(new THREE.PlaneGeometry(w, .35), new THREE.MeshBasicMaterial({ color: espuma, transparent: true, opacity: .75, depthWrite: false })); e.rotation.x = -Math.PI / 2; e.position.set(0, .04, z - i * 1.4); c.add(e); esp.push(e); }
  return (u) => esp.forEach((e, i) => { const k = ((u * .35 + i / 3) % 1); e.position.z = z + .6 - k * 4.2; e.material.opacity = .75 * Math.sin(k * Math.PI); });
}
export function areia(c, w = 80, l = 40, col = '#E8C98F', z = 6) { const t = canvasTex(512, 512, (x) => { x.fillStyle = col; x.fillRect(0, 0, 512, 512); const R = rng(4); for (let i = 0; i < 1600; i++) { x.fillStyle = R() < .5 ? '#ffffff22' : '#00000014'; x.fillRect(R() * 512, R() * 512, 2, 2); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(10, 5); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), new THREE.MeshStandardMaterial({ map: t, roughness: 1 })); m.rotation.x = -Math.PI / 2; m.position.set(0, 0, z - l / 2); m.receiveShadow = true; c.add(m); return m; }
export function guardaSol(c, x, z, a = '#E0A63F', b = '#FBF3E2') { const g = new THREE.Group(); g.add(box(.06, 2.3, .06, '#EDE3CF', 0, 1.15, 0)); const t = canvasTex(512, 64, (q) => { for (let i = 0; i < 8; i++) { q.fillStyle = i % 2 ? a : b; q.fillRect(i * 64, 0, 64, 64); } }); const cone = new THREE.Mesh(new THREE.ConeGeometry(1.4, .6, 16, 1, true), new THREE.MeshStandardMaterial({ map: t, side: THREE.DoubleSide })); cone.position.y = 2.4; cone.castShadow = true; g.add(cone); g.position.set(x, 0, z); c.add(g); return g; }
export function sol(c, x, y, z, col = '#FFD08A', s = 9) { const m = new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: col, fog: false })); m.position.set(x, y, z); m.scale.setScalar(s * .35); c.add(m); const g = glowSprite(col, s * 2.2, .7); g.material.fog = false; g.position.set(x, y, z + .5); c.add(g); return m; }
export function piramide(c, x, z, s = 10, col = '#D9AE6A') { const m = new THREE.Mesh(new THREE.ConeGeometry(s * .72, s, 4), new THREE.MeshStandardMaterial({ color: col, roughness: 1, flatShading: true })); m.position.set(x, s / 2, z); m.rotation.y = Math.PI / 4; m.castShadow = m.receiveShadow = true; c.add(m); return m; }
export function palmeira(c, x, z, s = 1) { const g = new THREE.Group(); for (let i = 0; i < 8; i++) { const seg = new THREE.Mesh(new THREE.CylinderGeometry(.11 * s, .13 * s, .45 * s, 8), std(i % 2 ? '#7A5A3A' : '#8C6A44')); seg.position.set(Math.sin(i * .18) * .12 * s, (.22 + i * .44) * s, 0); seg.castShadow = true; g.add(seg); } for (let k = 0; k < 7; k++) { const f = new THREE.Mesh(new THREE.ConeGeometry(.18 * s, 1.8 * s, 4), std(k % 2 ? '#3E7A3A' : '#4F8F45')); f.position.set(0, 3.6 * s, 0); f.rotation.set(1.1, k * .9, 0); f.translateY(.8 * s); f.scale.set(1, 1, .2); f.castShadow = true; g.add(f); } g.position.set(x, 0, z); c.add(g); return g; }
/** casinha medieval de enxaimel com telhado */
export function casaMedieval(c, x, z, w = 4, h = 4.5, seed = 1, rotY = 0, janelaAcesa = true) {
  const R = rng(seed); const t = canvasTex(512, 576, (q) => { q.fillStyle = ['#EADDBF', '#E4D2AE', '#F0E3C8'][seed % 3]; q.fillRect(0, 0, 512, 576); q.fillStyle = '#5A3A24'; q.fillRect(0, 0, 512, 18); q.fillRect(0, 280, 512, 16); q.fillRect(0, 558, 512, 18); for (const px of [0, 160, 340, 494]) q.fillRect(px, 0, 18, 576); q.lineWidth = 14; q.strokeStyle = '#5A3A24'; q.beginPath(); q.moveTo(18, 18); q.lineTo(160, 280); q.moveTo(494, 18); q.lineTo(340, 280); q.stroke(); for (const [wx, wy] of [[200, 80], [200, 360]]) { q.fillStyle = janelaAcesa ? '#F7C97F' : '#3A3A4A'; q.fillRect(wx, wy, 110, 130); q.fillStyle = '#5A3A24'; q.fillRect(wx + 50, wy, 10, 130); q.fillRect(wx, wy + 60, 110, 10); } q.fillStyle = '#6B4229'; q.fillRect(40, 380, 100, 178); });
  const g = new THREE.Group(); const corpo = new THREE.Mesh(new THREE.BoxGeometry(w, h, w * .8), [std('#E4D2AE'), std('#E4D2AE'), std('#5A3A24'), std('#5A3A24'), new THREE.MeshStandardMaterial({ map: t, roughness: .95, emissiveMap: t, emissive: janelaAcesa ? '#553311' : '#000000' }), std('#E4D2AE')]); corpo.position.y = h / 2; corpo.castShadow = corpo.receiveShadow = true; g.add(corpo);
  const tel = new THREE.Mesh(new THREE.CylinderGeometry(.01, w * .78, h * .5, 4, 1), std(['#8A3B2E', '#6E4152', '#7A4A2E'][seed % 3])); tel.rotation.y = Math.PI / 4; tel.scale.set(1, 1, .8); tel.position.y = h + h * .25; tel.castShadow = true; g.add(tel);
  g.position.set(x, 0, z); g.rotation.y = rotY; c.add(g); return g;
}
/** navio (convés visto de perto) */
export function navio(c) { const g = new THREE.Group(); const conves = new THREE.Mesh(new THREE.BoxGeometry(7, .3, 16), std('#7A5233')); conves.position.y = -.15; conves.receiveShadow = true; g.add(conves); const pl = canvasTex(512, 512, (x) => { x.fillStyle = '#7A5233'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#4E3220'; for (let i = 0; i < 512; i += 40) x.fillRect(i, 0, 4, 512); }); pl.wrapS = pl.wrapT = THREE.RepeatWrapping; pl.repeat.set(3, 6); conves.material = new THREE.MeshStandardMaterial({ map: pl, roughness: .8 });
  for (const sx of [-3.4, 3.4]) { g.add(box(.2, 1, 16, '#5E3B24', sx, .5, 0)); for (let k = -7; k < 8; k += 1.2) g.add(box(.12, 1.1, .12, '#4E3220', sx, .55, k)); }
  g.add(box(.28, 12, .28, '#5E3B24', 0, 6, -4)); g.add(box(5, .18, .18, '#5E3B24', 0, 8.5, -4));
  const vela = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 5.2, 8, 8), new THREE.MeshStandardMaterial({ color: '#E9DCC0', side: THREE.DoubleSide, roughness: 1 })); vela.position.set(0, 5.8, -3.8); vela.castShadow = true; g.add(vela);
  for (let i = 0; i < 6; i++) { const cord = new THREE.Mesh(new THREE.CylinderGeometry(.015, .015, 9, 4), std('#2E2218')); cord.position.set(-3.3 + i * 1.3, 4.5, -2); cord.rotation.z = .45 - i * .18; g.add(cord); }
  g.add(box(1.2, .8, .9, '#6B4229', 2.2, .4, 1.8)); g.add(box(1, .5, .8, '#5E3B24', -2.3, .25, 2.6)); c.add(g); return { g, vela };
}
/** chuva determinística: linhas que caem em função de u */
export function chuva(c, n = 500, area = [16, 14, 18], centro = [0, 6, 0], col = '#C9D6E8') {
  const geo = new THREE.BufferGeometry(); const pos = new Float32Array(n * 6); const R = rng(9); const base = [];
  for (let i = 0; i < n; i++) base.push([(R() - .5) * area[0], R() * area[1], (R() - .5) * area[2], .5 + R() * .5]);
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); const m = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: col, transparent: true, opacity: .5 })); c.add(m);
  return (u) => { for (let i = 0; i < n; i++) { const [x, y, z, sp] = base[i]; const yy = ((y - u * 14 * sp) % area[1] + area[1]) % area[1]; const X = centro[0] + x, Y = centro[1] - area[1] / 2 + yy, Z = centro[2] + z; pos.set([X, Y, Z, X - .08, Y + .5, Z], i * 6); } geo.attributes.position.needsUpdate = true; };
}
/** ondas grandes (mar de tempestade) */
export function marBravo(c, col = '#2A3E52') { const geo = new THREE.PlaneGeometry(120, 120, 60, 60); geo.rotateX(-Math.PI / 2); const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: col, roughness: .3, metalness: .2, flatShading: true })); m.position.y = -1.2; m.receiveShadow = true; c.add(m); const p = geo.attributes.position; const base = p.array.slice();
  return (u) => { for (let i = 0; i < p.count; i++) { const x = base[i * 3], z = base[i * 3 + 2]; p.array[i * 3 + 1] = Math.sin(x * .25 + u * 1.6) * .7 + Math.cos(z * .3 + u * 1.1) * .6 + Math.sin((x + z) * .5 + u * 2.2) * .2; } p.needsUpdate = true; geo.computeVertexNormals(); };
}
/** brilho dourado de memória subindo (partículas determinísticas) */
export function memorias(c, centro, n = 40, col = '#F5C870') { const R = rng(21); const ps = []; for (let i = 0; i < n; i++) { const s = glowSprite(col, .12 + R() * .18, 0); c.add(s); ps.push([s, (R() - .5) * 1.2, R() * 1.5, (R() - .5) * .6, .4 + R() * .6]); }
  return (u, forca = 1) => ps.forEach(([s, dx, ph, dz, sp]) => { const k = ((u * sp * .5 + ph) % 1.5) / 1.5; s.position.set(centro[0] + dx + Math.sin(u + ph * 4) * .1, centro[1] + k * 2.2, centro[2] + dz); s.material.opacity = Math.sin(k * Math.PI) * .9 * forca; });
}
export { smooth };
