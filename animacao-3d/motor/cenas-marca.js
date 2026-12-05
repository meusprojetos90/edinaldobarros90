// Biblioteca de cenas da série Memória da Alma (modelos A, B e C).
// Cada cena: (t0, t1, o) → plano 3D. A câmera e as ações se ajustam à duração (D = t1 - t0).
// Opções comuns: o.prot = 'mulher' | 'homem' (protagonista), o.tempos = {acao: segundos dentro da cena}.
import * as THREE from 'three';
import { makeShot, aim, keys, smooth } from './core.js';
import { canvasTex } from './char.js';
import { box, std, glowSprite, cut, sky, building } from './kit.js';
import { cobbleTex, smoke } from './kit2.js';
import { marina, terapeuta, voce, medico, luzes, feixe, piso, planta, abajurSal, divan, estante, quadro, salaTerapia, poltrona, mar, areia, guardaSol, sol, navio, chuva, marBravo, memorias, piramide, palmeira, casaMedieval } from './marca.js';

const prot = (o, extra = {}) => (o.prot === 'homem' ? voce(extra) : marina(extra));
const T = (o, k, padrao) => (o.tempos && o.tempos[k] != null ? o.tempos[k] : padrao);
function balaoTex(texto, cor = '#FBF3E2') { return canvasTex(512, 380, (x) => { x.fillStyle = cor; x.strokeStyle = '#1D1A2B'; x.lineWidth = 12; x.beginPath(); x.roundRect(20, 20, 472, 270, 60); x.moveTo(140, 284); x.lineTo(110, 360); x.lineTo(210, 288); x.fill(); x.stroke(); x.fillStyle = cor; x.fillRect(130, 270, 90, 26); x.fillStyle = '#1D1A2B'; x.font = `900 ${texto.length > 3 ? 90 : 150}px Montserrat`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(texto, 256, 160); }); }

/* ======================= MODELO A — HISTÓRIA DE PACIENTE ======================= */

/** A1 · praia ao entardecer, protagonista com medo, longe da água */
export function praia_medo(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#F0A57A', 36), c = s.scene; c.fog = new THREE.Fog('#F2B08A', 18, 70);
  sky(c, -60, 200, 120, [[0, '#5B4A8A'], [.45, '#C9709A'], [.75, '#F39A6A'], [1, '#FFD39A']]); sol(c, 6, 3.5, -55, '#FFD08A', 10);
  luzes(c, { sol: '#FFB27A', forca: 1.5, pos: [8, 5, -14], ceu: '#E7A6C8', chao: '#7A4A3A', hemi: .75 });
  areia(c, 80, 40, '#E8BE8A', 8); const ondas = mar(c, { z: -4, a: '#6E8FB8', b: '#3B4E86' });
  guardaSol(c, 2.8, 1.2); c.add(box(1.6, .02, .9, '#2A2F66', 2.4, .01, 1.8)); const bola = new THREE.Mesh(new THREE.SphereGeometry(.22, 24, 16), std('#E8584F')); bola.position.set(-1.8, .22, .6); bola.castShadow = true; c.add(bola); guardaSol(c, -1.1, 4.2, '#C9709A');
  const m = prot(o); m.place(.4, 1.4, 0); c.add(m.root); m.tint('#FFE2CC'); const tm = T(o, 'medo', D * .4);
  s.update = (t, u) => { ondas(u); m.face(s.camera); m.eye(u < tm ? 'look' : 'wide'); const tr = smooth(tm, tm + .5, u);
    m.pose({ armL: [10 + tr * 10, -60 * tr], armR: [10 + tr * 10, -60 * tr], lean: -3 * tr, head: -4 * tr, bob: Math.sin(u * 30) * .004 * tr });
    aim(s.camera, keys([[0, [-.2, 1.25, 7.2]], [D, [.2, 1.3, 5.4]]], u), [.5, 1.35, -2], .01);
    return { focus: 4.6, range: 3, blur: 16, bloom: .45, bloomT: .9, vig: .45, exposure: 1.02, tint: '#FFF1E6' }; };
  return s; }

/** A2 · consultório médico: exames normais. o.prancheta = ['Sangue','Coração','Imagem'] */
export function consultorio_medico(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#DCE6E8', 38), c = s.scene; c.fog = new THREE.FogExp2('#DDE6E6', .03);
  luzes(c, { sol: '#FFFFFF', forca: 1.2, pos: [3, 8, 6], ceu: '#EAF2F4', chao: '#8A8F96', hemi: .9 });
  c.add(piso(14, 12, '#B9C2C4', 3)); const w = new THREE.Mesh(new THREE.PlaneGeometry(14, 5.2), new THREE.MeshStandardMaterial({ color: '#CFE0DE', roughness: .95 })); w.position.set(0, 2.6, -2.6); w.receiveShadow = true; c.add(w); c.add(box(14, 1, .06, '#9EC3BE', 0, .5, -2.56));
  const rx = canvasTex(400, 300, (x) => { x.fillStyle = '#10202A'; x.fillRect(0, 0, 400, 300); x.strokeStyle = '#CFEAF2'; x.lineWidth = 10; for (let i = 0; i < 6; i++) { x.beginPath(); x.ellipse(200, 150, 40 + i * 22, 18 + i * 9, 0, Math.PI * .1, Math.PI * .9); x.stroke(); } x.fillStyle = '#CFEAF2'; x.fillRect(190, 30, 20, 240); });
  const neg = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1), new THREE.MeshStandardMaterial({ map: rx, emissiveMap: rx, emissive: '#ffffff', emissiveIntensity: 1.1 })); neg.position.set(-1.4, 2.2, -2.54); c.add(neg); c.add(box(1.4, 1.1, .05, '#E8EEF0', -1.4, 2.2, -2.57));
  quadro(c, 1.6, 2.6, -2.55, .7, .7, '#FBF3E2', (x) => { x.fillStyle = '#E8584F'; x.fillRect(170, 120, 60, 260); x.fillRect(70, 220, 260, 60); });
  c.add(box(1.8, .8, .8, '#F4F6F6', 2.6, .4, -1.8)); c.add(box(1.8, .1, .8, '#9EC3BE', 2.6, .85, -1.8)); estante(c, -3, -2.3); planta(c, 3.6, -.6, .9);
  const es = o.idioma === 'es'; const itens = o.prancheta || (es ? ['Sangre', 'Corazón', 'Imagen'] : ['Sangue', 'Coração', 'Imagem']);
  const pr = canvasTex(256, 340, (x) => { x.fillStyle = '#FFFDF6'; x.fillRect(0, 0, 256, 340); x.fillStyle = '#1D1A2B'; x.font = '900 40px Montserrat'; x.textAlign = 'center'; x.fillText(es ? 'EXÁMENES' : 'EXAMES', 128, 60); itens.slice(0, 3).forEach((l, i) => { x.fillStyle = '#1D1A2B'; x.textAlign = 'left'; x.font = '700 26px Montserrat'; x.fillText(l, 24, 120 + i * 60); x.fillStyle = '#2E9E7E'; x.font = '900 34px Montserrat'; x.fillText('✓', 200, 122 + i * 60); }); x.fillStyle = '#2E9E7E'; x.font = '900 30px Montserrat'; x.textAlign = 'center'; x.fillText('NORMAL', 128, 310); });
  const prancheta = new THREE.Mesh(new THREE.PlaneGeometry(.42, .56), new THREE.MeshStandardMaterial({ map: pr, roughness: .8 })); c.add(prancheta);
  const doc = medico(); doc.place(.55, -.4, 0); c.add(doc.root); doc.tint('#FFFFFF');
  const m = prot(o); m.place(-.55, -.1, 0); c.add(m.root); m.tint('#FFF6EE'); const tn = T(o, 'nada', D * .5);
  s.update = (t, u) => { doc.face(s.camera); m.face(s.camera); doc.eye(u < D * .45 ? 'down' : 'look'); doc.pose({ armL: [18, -95], armR: [14, -70], head: -4 });
    prancheta.position.set(.42, 1.1, -.15); prancheta.lookAt(s.camera.position); prancheta.rotateZ(.05);
    const nada = smooth(tn, tn + .45, u); m.eye('sad'); m.pose({ armL: [12 + nada * 40, -10 - nada * 70], armR: [12 + nada * 40, -10 - nada * 70], head: 5 - nada * 8, lean: 2 });
    aim(s.camera, keys([[0, [1.0, 1.35, 6.2]], [D, [-.4, 1.3, 5.4]]], u), [0, 1.15, -.3], 0);
    return { focus: 5.6, range: 2.5, blur: 14, bloom: .35, bloomT: .95, vig: .38, exposure: 1.02, sat: .92 }; };
  return s; }

/** A3 · sala de terapia: deitado(a) no divã, fecha os olhos, memórias douradas sobem */
export function sala_regressao(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1E2038', 38), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .02);
  luzes(c, { sol: '#FFD6A6', forca: 1.4, pos: [-4, 6, 5], ceu: '#B4A6E6', chao: '#4a3a2e', hemi: .9 });
  salaTerapia(c); divan(c, -.3, -.9); abajurSal(c, 1.9, .75, -1.6, 3); c.add(box(.6, .75, .5, '#6E4A32', 1.9, .375, -1.6));
  const g = new THREE.Group(); const m = prot(o); g.add(m.root); g.rotation.z = Math.PI / 2; g.position.set(.72, .74, -.5); c.add(g); m.tint('#FFE3C6');
  const tp = terapeuta(); tp.place(1.25, -.1, 0); c.add(tp.root); tp.tint('#FFE3C6'); const pr = box(.32, .42, .02, '#FFFDF6', 0, 0, 0); c.add(pr);
  const brilho = memorias(c, [-.35, 1.05, -.8]); const tf = T(o, 'fecha', D * .48);
  s.update = (t, u) => { tp.face(s.camera); tp.eye(u < D * .4 ? 'look' : 'happy'); tp.pose({ armL: [16, -100], armR: [30, -20], head: 6 }); pr.position.set(1.08, 1.08, -.02); pr.rotation.set(-.3, .2, .15);
    m.eye(u < tf ? 'open' : 'shut'); m.pose({ armL: [4, -40], armR: [4, -40] }); brilho(u, smooth(tf + .3, tf + 1, u));
    aim(s.camera, keys([[0, [.5, 1.7, 6.0]], [D, [-.1, 1.45, 4.3]]], u), keys([[0, [.45, 1.15, -.6]], [D, [-.4, .95, -.6]]], u), -.01);
    return { focus: keys([[0, 5.7], [D, 4.5]], u), range: 2.6, blur: 14, bloom: .45, bloomT: .9, vig: .45, exposure: 1.05, flash: o.flashFim === false ? 0 : smooth(D - .3, D, u) * .9 }; };
  return s; }

/** A4 · lembrança: navio na tempestade (tons frios). o.raio = segundo do relâmpago */
export function navio_tempestade(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1B2533', 40), c = s.scene; c.fog = new THREE.FogExp2('#2A3646', .018);
  sky(c, -80, 260, 160, [[0, '#0E141E'], [.5, '#22303F'], [1, '#4A5866']]); luzes(c, { sol: '#C7D6EA', forca: 1.1, pos: [-5, 10, 4], ceu: '#6A7E96', chao: '#1A222C', hemi: .6 });
  const ondas = marBravo(c); const { g, vela } = navio(c); const ch = chuva(c, 700, [14, 12, 16], [0, 6, 2]);
  const m = prot(o, { outfit: 'sepia', glow: .2 }); m.place(.3, 2.2, 0); g.add(m.root); m.tint('#D9E2F0');
  const raio = new THREE.PointLight('#E6EEFF', 0, 60); raio.position.set(6, 14, -10); c.add(raio); const tr = T(o, 'raio', D * .62);
  s.update = (t, u) => { ondas(u); ch(u); m.face(s.camera); const rol = Math.sin(u * 1.3) * .06, sobe = Math.sin(u * 1.1) * .25; g.rotation.z = rol; g.position.y = sobe; vela.rotation.y = Math.sin(u * 2) * .08;
    m.eye(u < tr ? 'wide' : 'small'); m.pose({ armL: [60, -30], armR: [30, -80], lean: -rol * 50, head: Math.sin(u * 3) * 3, legL: [8, 4], legR: [6, 0] });
    const rl = (u > tr && u < tr + .15) || (u > tr + .3 && u < tr + .4) ? 1 : 0; raio.intensity = rl * 40;
    aim(s.camera, keys([[0, [1.4, 2.0, 7.6]], [D, [.6, 2.1, 5.8]]], u), [.2, 1.5 + sobe, 1], rol * .6);
    return { focus: 5, range: 3, blur: 14, bloom: .4, bloomT: .85, vig: .6, exposure: .82 + rl * .5, sat: .75, tint: '#C9D6EA', flash: rl * .25 }; };
  return s; }

/** A5 · praia de dia: entra no mar sorrindo */
export function praia_feliz(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#9ED4F0', 38), c = s.scene; c.fog = new THREE.Fog('#BFE3F4', 25, 90);
  sky(c, -60, 200, 120, [[0, '#4FA6DA'], [.6, '#8CCCEB'], [1, '#E3F4F8']]); sol(c, -14, 22, -58, '#FFF4D0', 8); luzes(c, { sol: '#FFF3DC', forca: 1.8, pos: [-6, 12, 8], ceu: '#BFE3F4', chao: '#C9A877', hemi: .9 });
  areia(c, 80, 40, '#F0D6A2', 8); const ondas = mar(c, { z: 1.2, a: '#43B3C9', b: '#1F7FA8' }); guardaSol(c, -2.6, 3.4); guardaSol(c, 3.2, 4, '#2A2F66');
  const m = prot(o); m.place(0, .6, 0); c.add(m.root); m.tint('#EFE8DE'); const esp = memorias(c, [0, .05, .7], 24, '#FFFFFF');
  s.update = (t, u) => { ondas(u); m.face(s.camera); esp(u * 1.6, .7); m.eye(u < .6 ? 'open' : 'happy'); if (u < .9) m.walk(t, .8, .7); else m.cheer(t, 0, .8);
    aim(s.camera, keys([[0, [.3, 1.2, 4.2]], [D, [.6, 2.2, 8.2]]], u), [0, 1.3, 0], 0);
    return { focus: keys([[0, 3.6], [D, 7.6]], u), range: 3.5, blur: 12, bloom: .25, bloomT: 1.05, vig: .32, exposure: 1.0, sat: 1.08 }; };
  return s; }

/* ======================= MODELO B — PERGUNTA NO CONSULTÓRIO ======================= */

/** B1 · o "Você" chega com a dúvida; o Terapeuta na mesa. o.simbolo = '?' */
export function pergunta(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1E2038', 38), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .02);
  luzes(c, { sol: '#FFD6A6', forca: 1.3, pos: [-4, 6, 5], ceu: '#B4A6E6', chao: '#4a3a2e', hemi: .85 }); salaTerapia(c);
  c.add(box(1.6, .78, .8, '#6E4A32', .9, .39, -1.2)); abajurSal(c, 1.4, .78, -1.3, 3); c.add(box(.4, .06, .3, '#2A2F66', .6, .81, -1.1));
  const tp = terapeuta(); tp.place(.9, -1.75, 0); c.add(tp.root); tp.tint('#FFE6CC'); const v = o.prot === 'mulher' ? marina() : voce(); v.place(-.55, .3, 0); c.add(v.root); v.tint('#FFE6CC');
  const q = cut(balaoTex(o.simbolo || '?'), .7, .52); c.add(q); const tq = T(o, 'balao', D * .45);
  s.update = (t, u) => { tp.face(s.camera); v.face(s.camera); tp.eye(u < tq ? 'down' : 'look'); tp.pose({ armL: [10, -40], armR: [10, -40], head: u < tq ? 0 : 6 });
    v.eye(u < tq - .5 ? 'open' : 'look'); const er = smooth(tq - .6, tq - .2, u); v.pose({ armR: [20 + er * 120, -20 * er], armL: [8, 4], head: -4 * er });
    const pop = smooth(tq, tq + .25, u); q.scale.setScalar(Math.max(.001, pop)); q.position.set(-.15, 2.25 + Math.sin(u * 2.4) * .03, .32); q.lookAt(s.camera.position);
    aim(s.camera, keys([[0, [-1.7, 1.5, 5.8]], [D, [-.9, 1.45, 4.6]]], u), [.1, 1.25, -.6], .008);
    return { focus: 4.9, range: 2.4, blur: 14, bloom: .4, bloomT: .9, vig: .45, exposure: 1.02 }; };
  return s; }

/** B2 · o Terapeuta responde e aponta: a porta de luz se abre. o.tempos.abre */
export function porta_luz(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1E2038', 36), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .02);
  luzes(c, { sol: '#FFD6A6', forca: 1.2, pos: [-4, 6, 5], ceu: '#B4A6E6', chao: '#4a3a2e', hemi: .8 }); salaTerapia(c);
  const g = new THREE.Group(); g.add(box(1.25, 2.3, .12, '#4E3220', 0, 1.15, -.02)); const luz = new THREE.Mesh(new THREE.PlaneGeometry(1.05, 2.15), new THREE.MeshBasicMaterial({ color: '#FFE6A8' })); luz.position.set(0, 1.1, .045); g.add(luz); const folha = new THREE.Group(); folha.position.set(-.52, 0, .06); folha.add(box(1.04, 2.14, .06, '#8A5A33', .52, 1.09, 0)); g.add(folha); const gl = glowSprite('#FFD27A', 3, 0); gl.position.set(0, 1.1, .3); g.add(gl); const pl = new THREE.PointLight('#FFD27A', 0, 6); pl.position.set(0, 1.2, .6); g.add(pl); g.position.set(.9, 0, -2.5); c.add(g);
  const tp = terapeuta(); tp.place(-.45, -.6, 0); c.add(tp.root); tp.tint('#FFE6CC'); const ta = T(o, 'abre', D * .6); const nega = o.nega !== false;
  s.update = (t, u) => { tp.face(s.camera); const nao = nega && u > .1 && u < .8 ? Math.sin((u - .1) * 18) * 7 : 0; tp.eye(nega && u < .9 ? 'flat' : 'happy');
    const ap = smooth(ta - .35, ta, u); tp.pose({ head: nao - ap * 6, armR: [10 + ap * 75, -10 * ap], armL: [10, -30], lean: -ap * 3 });
    const abre = smooth(ta, ta + .75, u); folha.rotation.y = -abre * 1.7; gl.material.opacity = abre * .9; pl.intensity = abre * 4;
    aim(s.camera, keys([[0, [-.6, 1.6, 3.2]], [D, [-.1, 1.5, 4.6]]], u), keys([[0, [-.45, 1.55, -.6]], [D, [.3, 1.3, -1.6]]], u), 0);
    return { focus: keys([[0, 3.8], [D, 5.4]], u), range: 2.2, blur: 15, bloom: .45 + abre * .2, bloomT: .88, vig: .45, exposure: 1.0 }; };
  return s; }

/** B3 · do outro lado da porta: os dois caminham até a luz da origem */
export function caminho_origem(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#120F28', 40), c = s.scene; c.fog = new THREE.FogExp2('#1A1636', .035); c.add(new THREE.HemisphereLight('#8C7BC4', '#120F28', .8));
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(10, 80), new THREE.MeshStandardMaterial({ color: '#2A2F66', roughness: .6 })); chao.rotation.x = -Math.PI / 2; chao.position.z = -30; chao.receiveShadow = true; c.add(chao);
  for (let i = 0; i < 20; i++) { const p = box(1.4, .06, 1.2, '#E0A63F', 0, .03, -2 - i * 2.2); p.material.emissive = new THREE.Color('#7A4A10'); c.add(p); }
  const cores = ['#C9709A', '#4F9D8A', '#8C7BC4', '#E8584F', '#6E8FB8', '#E0A63F'];
  for (let i = 0; i < 14; i++) { const l = i % 2 ? 1 : -1; const q = quadro(c, l * (1.6 + (i % 3) * .3), 1.4 + (i % 3) * .5, -3 - i * 2.4, .8, 1, cores[i % 6], (x) => { x.fillStyle = '#FBF3E2'; x.beginPath(); x.arc(200, 210, 60, 0, 7); x.fill(); x.fillRect(150, 260, 100, 140); }, -l * .4); q.material.emissive = new THREE.Color('#2a1a10'); }
  const orbe = glowSprite('#FFE2A0', 6, .95); orbe.position.set(0, 1.4, -40); c.add(orbe); const ol = new THREE.PointLight('#FFD27A', 30, 40, 1.4); ol.position.set(0, 2, -36); c.add(ol);
  const d = new THREE.DirectionalLight('#FFD9A0', .9); d.position.set(0, 6, -30); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); Object.assign(d.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, far: 60 }); c.add(d);
  const v = o.prot === 'mulher' ? marina() : voce(); c.add(v.root); v.tint('#FFE9C8'); const tp = terapeuta(); c.add(tp.root); tp.tint('#FFE9C8'); const br = memorias(c, [0, .2, -8], 60);
  s.update = (t, u) => { const z = -1 - u * 1.4; v.place(-.4, z, 0); tp.place(.45, z - .2, 0); v.face(s.camera); tp.face(s.camera); v.walk(t, .9, .8); tp.walk(t + .3, .9, .7); v.eye(u < D * .7 ? 'look' : 'wide'); tp.eye('happy'); br(u);
    orbe.scale.setScalar(6 + smooth(D * .65, D, u) * 4); aim(s.camera, [Math.sin(u * .3) * .2, 1.5, z + 5.4], [0, 1.3, z - 6], Math.sin(u * .4) * .01);
    return { focus: 5.4, range: 3, blur: 16, bloom: .45, bloomT: .9, bloomR: .7, vig: .55, exposure: .95 }; };
  return s; }

/** B4 · o Terapeuta acena e pede perguntas nos comentários (balão '...') */
export function chamada_comentarios(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1E2038', 36), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .02);
  luzes(c, { sol: '#FFD6A6', forca: 1.3, pos: [-4, 6, 5], ceu: '#B4A6E6', chao: '#4a3a2e', hemi: .85 }); salaTerapia(c); poltrona(c, 1.6, -1.2, '#7A5638', -.4); abajurSal(c, 2.4, .75, -1.7, 3); c.add(box(.5, .75, .45, '#6E4A32', 2.4, .375, -1.7));
  const tp = terapeuta(); tp.place(0, -.2, 0); c.add(tp.root); tp.tint('#FFE6CC'); const b = cut(balaoTex('...', '#F5C870'), .62, .46); c.add(b);
  s.update = (t, u) => { tp.face(s.camera); tp.eye('happy'); const ac = Math.sin(u * 7) * 18 * smooth(.2, .5, u) * (1 - smooth(1.6, 2, u)); const ap = smooth(1.2, 1.6, u);
    tp.pose({ armR: [120 + ac, -30], armL: [10 + ap * 35, -10 - ap * 20], head: Math.sin(u * 2) * 3 });
    b.scale.setScalar(Math.max(.001, smooth(1.1, 1.4, u))); b.position.set(.3, 2.02 + Math.sin(u * 2.5) * .04, .3); b.lookAt(s.camera.position);
    aim(s.camera, keys([[0, [.2, 1.6, 4.2]], [D, [.05, 1.55, 3.6]]], u), [0, 1.55, -.2], 0);
    return { focus: 3.8, range: 2, blur: 16, bloom: .4, bloomT: .9, vig: .45, exposure: 1.02 }; };
  return s; }

/* ======================= MODELO C — LINHA DO TEMPO DA ALMA ======================= */

/** C1 · Egito antigo ao entardecer */
export function egito(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#F2A86A', 36), c = s.scene; c.fog = new THREE.Fog('#F0B07A', 20, 110);
  sky(c, -90, 300, 180, [[0, '#6A4A8A'], [.5, '#E0889A'], [.8, '#F5A86A'], [1, '#FFD9A0']]); sol(c, -10, 6, -85, '#FFD08A', 12);
  luzes(c, { sol: '#FFB070', forca: 1.7, pos: [-10, 6, -12], ceu: '#F0B8C8', chao: '#8A5A3A', hemi: .8, sombra: 18 });
  areia(c, 200, 140, '#E6B977', 10); piramide(c, -9, -40, 22); piramide(c, 10, -55, 26, '#D2A260'); piramide(c, 24, -38, 12, '#DDB170'); palmeira(c, 3.2, -2.4, 1.1); palmeira(c, -3.5, -6, 1.3); palmeira(c, 4.8, -9, 1);
  for (let i = 0; i < 3; i++) c.add(box(.5, .7, .5, '#C9A06A', -2 + i * .6, .35, 1.2));
  const v = voce({ outfit: 'tunica' }); c.add(v.root); v.tint('#FFE2C6');
  s.update = (t, u) => { v.face(s.camera); v.eye(u < D * .5 ? 'look' : 'happy'); if (u < D * .6) v.walk(t, .7, .6); else v.pose({ armR: [40, -10], armL: [8, 4] }); v.place(0, -Math.min(u, D * .6) * .25, 0);
    aim(s.camera, keys([[0, [.6, 2.6, 9]], [D, [.2, 1.6, 4.2]]], u), [0, 1.6, -4], -.01);
    return { focus: keys([[0, 9], [D, 4.6]], u), range: 4, blur: 12, bloom: .45, bloomT: .95, vig: .45, exposure: 1.0, tint: '#FFF0E0' }; };
  return s; }

/** C2 · vila medieval à noite */
export function medieval(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#141228', 38), c = s.scene; c.fog = new THREE.FogExp2('#2A2240', .03);
  sky(c, -80, 260, 160, [[0, '#0E1030'], [.6, '#2A2252'], [1, '#5B3460']]); const lua = glowSprite('#DDE3FF', 8, .9); lua.position.set(-6, 14, -60); c.add(lua); luzes(c, { sol: '#A9A8E8', forca: .9, pos: [-8, 14, 6], ceu: '#6E6AA8', chao: '#2a1f28', hemi: .7 });
  const ch = new THREE.Mesh(new THREE.PlaneGeometry(14, 60), new THREE.MeshStandardMaterial({ map: cobbleTex('#6E6260', 10, 20), roughness: .9 })); ch.rotation.x = -Math.PI / 2; ch.position.z = -20; ch.receiveShadow = true; c.add(ch);
  for (let i = 0; i < 6; i++) { casaMedieval(c, -4.2, -2 - i * 4.6, 3.6, 4 + (i % 2), i + 1, Math.PI / 2); casaMedieval(c, 4.2, -4 - i * 4.6, 3.6, 4.5 - (i % 2) * .5, i + 4, -Math.PI / 2); }
  for (let k = 0; k < 4; k++) { const tc = new THREE.PointLight('#FF9A4A', 4, 7, 1.6); tc.position.set(k % 2 ? 2.3 : -2.3, 2.4, -3 - k * 5); c.add(tc); const fg = glowSprite('#FFB060', 1.2, .9); fg.position.copy(tc.position); c.add(fg); }
  const v = voce({ outfit: 'sepia' }); c.add(v.root); v.tint('#E6D8E8');
  s.update = (t, u) => { v.place(0, -1 - u * .8, 0); v.face(s.camera); v.walk(t, .9, .8); v.eye('look'); aim(s.camera, [.4 - u / D * .2, 1.7 - u / D * .1, 3.6 - u * .5], [0, 1.4, -6], .01);
    return { focus: 3.6, range: 2.5, blur: 16, bloom: .5, bloomT: .85, vig: .55, exposure: .95 }; };
  return s; }

/** C3 · cidade em guerra (sépia) */
export function guerra(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#8A7A62', 38), c = s.scene; c.fog = new THREE.FogExp2('#9A8A70', .035);
  sky(c, -80, 260, 160, [[0, '#5A5040'], [1, '#B8A486']]); luzes(c, { sol: '#F2DEC0', forca: 1.2, pos: [6, 10, 4], ceu: '#C9B898', chao: '#4A3E30', hemi: .8 });
  const g = new THREE.Mesh(new THREE.PlaneGeometry(30, 60), std('#7A6A58')); g.rotation.x = -Math.PI / 2; g.position.z = -20; g.receiveShadow = true; c.add(g);
  let z = 2, i = 0; while (z > -50) { const d = 6 + (i * 37 % 4); c.add(building(300 + i, { x: 9, z: z - d / 2, w: 7, d, floors: 2 + i % 3, side: -1, night: false, col: '#8A7262' })); c.add(building(400 + i, { x: -9, z: z - d / 2, w: 7, d, floors: 3 - i % 2, side: 1, night: false, col: '#7E6A5A' })); z -= d; i++; }
  for (let k = 0; k < 9; k++) c.add(box(.6 + (k % 3) * .3, .3 + (k % 2) * .3, .5, '#6A5A4A', (k % 2 ? 1 : -1) * (1.5 + k * .3), .2, -2 - k * 1.7));
  const f1 = smoke(c, 40, [3, 1, -14], { spread: 3, rise: 8, size: 4, col: '#5A5048', life: 4 }), f2 = smoke(c, 30, [-4, 1, -22], { spread: 3, rise: 9, size: 4, col: '#4A4038', life: 4.5, seed: 7 });
  const v = voce({ outfit: 'terno' }); v.place(0, 0, 0); c.add(v.root); v.tint('#E8DCC8');
  s.update = (t, u) => { f1(u + 3); f2(u + 3); v.face(s.camera); v.eye('sad'); v.pose({ armL: [14, -60], armR: [14, -60], head: Math.sin(u * 2) * 2 });
    aim(s.camera, keys([[0, [-.3, 1.4, 3.4]], [D, [.2, 1.5, 3.0]]], u), [0, 1.5, -4], 0);
    return { focus: 3.2, range: 2.5, blur: 16, bloom: .3, bloomT: .95, vig: .55, exposure: .95, sat: .25, tint: '#F2DCB8' }; };
  return s; }

/** C4 · hoje, no consultório: quadros das épocas giram sobre as cabeças */
export function hoje_memorias(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#1E2038', 38), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .02);
  luzes(c, { sol: '#FFD6A6', forca: 1.3, pos: [-4, 6, 5], ceu: '#B4A6E6', chao: '#4a3a2e', hemi: .85 }); salaTerapia(c); abajurSal(c, 2.2, .75, -1.6, 3); c.add(box(.5, .75, .45, '#6E4A32', 2.2, .375, -1.6));
  const v = o.prot === 'mulher' ? marina() : voce(); v.place(-.35, 0, 0); c.add(v.root); v.tint('#FFE6CC'); const tp = terapeuta(); tp.place(.75, -.5, 0); c.add(tp.root); tp.tint('#FFE6CC');
  const eras = [['#E6B977', (x) => { x.fillStyle = '#D2A260'; x.beginPath(); x.moveTo(80, 380); x.lineTo(200, 150); x.lineTo(320, 380); x.fill(); x.fillStyle = '#FFD08A'; x.beginPath(); x.arc(300, 120, 40, 0, 7); x.fill(); }], ['#2A2252', (x) => { x.fillStyle = '#E4D2AE'; x.fillRect(110, 230, 180, 150); x.fillStyle = '#8A3B2E'; x.beginPath(); x.moveTo(90, 235); x.lineTo(200, 130); x.lineTo(310, 235); x.fill(); x.fillStyle = '#F7C97F'; x.fillRect(180, 280, 40, 50); }], ['#B8A486', (x) => { x.fillStyle = '#6A5A4A'; x.fillRect(70, 200, 90, 180); x.fillRect(230, 160, 100, 220); x.fillStyle = '#5A504888'; x.beginPath(); x.arc(200, 140, 70, 0, 7); x.fill(); }]];
  const qs = eras.map(([f, d]) => quadro(c, 0, 0, 0, .55, .68, f, d)); const br = memorias(c, [-.35, .6, 0], 40);
  s.update = (t, u) => { v.face(s.camera); tp.face(s.camera); v.eye(u < D * .35 ? 'look' : 'happy'); tp.eye(u < D * .4 ? 'look' : 'happy'); tp.pose({ armL: [60 * smooth(D * .4, D * .5, u), -20], armR: [10, -30] }); v.pose({ head: Math.sin(u) * 3 });
    qs.forEach((q, i) => { const a = u * .9 + i * 2.094; q.position.set(.15 + Math.cos(a) * 1.0, 2.45 + Math.sin(a * 1.3) * .12, Math.sin(a) * .4); q.scale.setScalar(Math.max(.001, smooth(.2 + i * .25, .6 + i * .25, u))); q.lookAt(s.camera.position); });
    br(u, smooth(D * .4, D * .55, u)); aim(s.camera, keys([[0, [-.1, 1.7, 5.0]], [D, [.1, 1.65, 4.3]]], u), [.1, 1.6, -.3], 0);
    return { focus: keys([[0, 5.0], [D, 4.3]], u), range: 2.2, blur: 15, bloom: .5, bloomT: .85, vig: .45, exposure: 1.02 }; };
  return s; }

/** C5 · pergunta final: na janela, cidade à noite, pensativo */
export function janela_pergunta(t0, t1, o = {}) { const D = t1 - t0;
  const s = makeShot(t0, t1, '#141228', 36), c = s.scene; c.fog = new THREE.FogExp2('#2a2438', .015); luzes(c, { sol: '#C9B8F0', forca: .9, pos: [3, 6, -6], ceu: '#8C7BC4', chao: '#2a1f28', hemi: .7 });
  const cid = canvasTex(1024, 1024, (x) => { const g = x.createLinearGradient(0, 0, 0, 1024); g.addColorStop(0, '#0E1030'); g.addColorStop(.7, '#3A2A62'); g.addColorStop(1, '#7A4A7A'); x.fillStyle = g; x.fillRect(0, 0, 1024, 1024); for (let i = 0; i < 40; i++) { const w = 40 + (i * 53) % 70, h = 200 + (i * 97) % 420, px = (i * 61) % 1024; x.fillStyle = i % 3 ? '#1C1A3A' : '#24224A'; x.fillRect(px, 1024 - h, w, h); for (let a = 1024 - h + 10; a < 1014; a += 22) for (let b = px + 6; b < px + w - 6; b += 14) if ((a * b) % 7 < 2) { x.fillStyle = '#FFD999'; x.fillRect(b, a, 6, 9); } } x.fillStyle = '#FBF3E2'; for (let i = 0; i < 60; i++) x.fillRect((i * 173) % 1024, (i * 89) % 420, 2, 2); });
  const vista = new THREE.Mesh(new THREE.PlaneGeometry(9, 9), new THREE.MeshBasicMaterial({ map: cid, fog: false })); vista.position.set(0, 3, -4); c.add(vista); c.add(box(9, .4, .3, '#F4EBDD', 0, .3, -3.2)); for (const x of [-1.6, 1.6]) c.add(box(.12, 6, .12, '#F4EBDD', x, 3, -3.2)); feixe(c, 0, 2, -2.4, 3, 6, .3, '#B8A8F0', .12);
  const v = o.prot === 'mulher' ? marina() : voce(); v.place(0, -1.2, 0); c.add(v.root); v.tint('#E8DEF4');
  s.update = (t, u) => { v.face(s.camera); v.eye(u < D * .3 ? 'look' : (u < D * .6 ? 'lookl' : 'open')); const p = smooth(.4, .8, u); v.pose({ armR: [40 * p, -120 * p], armL: [8, 4], head: -5 * p });
    aim(s.camera, keys([[0, [.2, 1.55, 2.2]], [D, [0, 1.6, 1.6]]], u), [0, 1.65, -1.2], 0);
    return { focus: keys([[0, 3.3], [D, 2.8]], u), range: 1.4, blur: 18, bloom: .35, bloomT: .95, vig: .5, exposure: .95 }; };
  return s; }

export const CATALOGO = { praia_medo, consultorio_medico, sala_regressao, navio_tempestade, praia_feliz, pergunta, porta_luz, caminho_origem, chamada_comentarios, egito, medieval, guerra, hoje_memorias, janela_pergunta };
