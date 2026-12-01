/* Bonecos da marca "Memória da Alma" — Edinaldo Barros.
   Dois personagens fixos, sempre iguais em todo vídeo:
   - "voce": o espectador (cachecol dourado)
   - "terapeuta": o Edinaldo (óculos, barba curta, blazer bege)
   Origem (0,0) = entre os pés. Altura ~ 420 unidades.
   Partes com id para animar: <id>-cabeca, <id>-bracoE, <id>-bracoD, <id>-corpo,
   humores empilhados: <id>-humor-<nome> (só um com opacity 1). */
(function () {
  const INK = "#1D1A2B";
  const HEAD = "#FFFDF6";
  const HUMORES = {
    neutro: { olhos: "pontos", boca: "M-22 18 Q0 26 22 18", sob: "M-34 -38 L-14 -38 M14 -38 L34 -38" },
    curioso: { olhos: "pontos", boca: "M-14 22 Q0 16 14 22", sob: "M-34 -38 L-14 -38 M14 -46 Q24 -56 36 -48" },
    triste: { olhos: "pontos", boca: "M-22 28 Q0 12 22 28", sob: "M-34 -32 L-14 -42 M14 -42 L34 -32" },
    surpreso: { olhos: "grandes", boca: "O", sob: "M-34 -48 Q-24 -54 -14 -48 M14 -48 Q24 -54 34 -48" },
    feliz: { olhos: "arcos", boca: "M-26 12 Q0 40 26 12 Z", sob: "M-34 -40 Q-24 -46 -14 -40 M14 -40 Q24 -46 34 -40" },
    pensativo: { olhos: "lado", boca: "M-16 22 L16 18", sob: "M-34 -36 L-14 -36 M14 -42 L34 -38" },
    sereno: { olhos: "fechados", boca: "M-18 18 Q0 28 18 18", sob: "M-34 -34 L-14 -34 M14 -34 L34 -34" },
  };
  function olhos(tipo) {
    if (tipo === "grandes") return `<circle cx="-22" cy="-12" r="11" fill="${INK}"/><circle cx="22" cy="-12" r="11" fill="${INK}"/><circle cx="-19" cy="-15" r="3.5" fill="#fff"/><circle cx="25" cy="-15" r="3.5" fill="#fff"/>`;
    if (tipo === "arcos") return `<path d="M-32 -10 Q-22 -22 -12 -10 M12 -10 Q22 -22 32 -10" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    if (tipo === "fechados") return `<path d="M-32 -12 Q-22 -4 -12 -12 M12 -12 Q22 -4 32 -12" stroke="${INK}" stroke-width="6" fill="none" stroke-linecap="round"/>`;
    if (tipo === "lado") return `<circle cx="-14" cy="-14" r="8" fill="${INK}"/><circle cx="30" cy="-14" r="8" fill="${INK}"/>`;
    return `<circle cx="-22" cy="-12" r="8.5" fill="${INK}"/><circle cx="22" cy="-12" r="8.5" fill="${INK}"/>`;
  }
  function rosto(id, nome, h, ativo) {
    const boca = h.boca === "O"
      ? `<ellipse cx="0" cy="26" rx="11" ry="15" fill="${INK}"/>`
      : `<path d="${h.boca}" stroke="${INK}" stroke-width="6" fill="${h.boca.endsWith("Z") ? INK : "none"}" stroke-linecap="round" stroke-linejoin="round"/>`;
    return `<g id="${id}-humor-${nome}" opacity="${ativo ? 1 : 0}">${olhos(h.olhos)}<path d="${h.sob}" stroke="${INK}" stroke-width="5.5" fill="none" stroke-linecap="round"/>${boca}</g>`;
  }
  function braco(id, lado, ang) {
    const s = lado === "E" ? -1 : 1;
    return `<g id="${id}-braco${lado}" data-ang="${ang}"><path d="M0 0 L${s * 52} 62 L${s * 70} 128" stroke="${INK}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${s * 70}" cy="128" r="11" fill="${HEAD}" stroke="${INK}" stroke-width="5"/></g>`;
  }
  window.Boneco = {
    INK,
    svg(id, { tipo = "voce", humor = "neutro" } = {}) {
      const terap = tipo === "terapeuta";
      const roupa = terap
        ? `<path d="M-46 -268 L46 -268 L58 -120 L-58 -120 Z" fill="#C9A87A" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M0 -268 L-18 -210 L0 -150 L18 -210 Z" fill="#F4EBDD" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`
        : "";
      const acessorioCabeca = terap
        ? `<g><circle cx="-24" cy="-12" r="20" fill="none" stroke="${INK}" stroke-width="5"/><circle cx="24" cy="-12" r="20" fill="none" stroke="${INK}" stroke-width="5"/><path d="M-4 -12 L4 -12" stroke="${INK}" stroke-width="5"/>
             <path d="M-52 24 Q-46 70 0 76 Q46 70 52 24 Q30 48 0 46 Q-30 48 -52 24 Z" fill="#6B5A4E" stroke="${INK}" stroke-width="5"/>
             <path d="M-66 -30 Q-74 -60 -52 -70 M66 -30 Q74 -60 52 -70" stroke="#6B5A4E" stroke-width="12" fill="none" stroke-linecap="round"/></g>`
        : "";
      const cachecol = terap
        ? ""
        : `<path d="M-36 -274 Q0 -256 36 -274 L38 -250 Q0 -232 -38 -250 Z" fill="#E0A63F" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M14 -252 L26 -190 L4 -186 L0 -248 Z" fill="#E0A63F" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>`;
      const rostos = Object.entries(HUMORES).map(([n, h]) => rosto(id, n, h, n === humor)).join("");
      return `<g id="${id}">
        <g id="${id}-pernas"><path d="M0 -120 L-44 0 M0 -120 L44 0" stroke="${INK}" stroke-width="11" stroke-linecap="round"/>
          <path d="M-44 0 L-70 0 M44 0 L70 0" stroke="${INK}" stroke-width="11" stroke-linecap="round"/></g>
        <g id="${id}-corpo"><path d="M0 -280 L0 -120" stroke="${INK}" stroke-width="11" stroke-linecap="round"/>${roupa}
          <g transform="translate(0 -262)">${braco(id, "E", 0)}</g><g transform="translate(0 -262)">${braco(id, "D", 0)}</g>${cachecol}
          <g id="${id}-cabeca" transform="translate(0 -350)"><circle r="78" fill="${HEAD}" stroke="${INK}" stroke-width="7"/>${acessorioCabeca}${rostos}</g>
        </g></g>`;
    },
    /* troca de humor com "take": antecipação (squash) -> novo rosto -> assentamento */
    humor(tl, id, de, para, t) {
      tl.to(`#${id}-cabeca`, { scaleY: 0.9, scaleX: 1.06, svgOrigin: "0 -280", duration: 0.1, ease: "power2.in" }, t);
      tl.to(`#${id}-humor-${de}`, { opacity: 0, duration: 0.06 }, t + 0.08);
      tl.to(`#${id}-humor-${para}`, { opacity: 1, duration: 0.06 }, t + 0.1);
      tl.to(`#${id}-cabeca`, { scaleY: 1, scaleX: 1, svgOrigin: "0 -280", duration: 0.35, ease: "back.out(3)" }, t + 0.12);
    },
    /* respiração/idle determinístico */
    respira(tl, id, dur, t0 = 0) {
      const n = Math.max(1, Math.floor(dur / 1.6));
      for (let i = 0; i < n; i++) {
        tl.to(`#${id}-corpo`, { scaleY: 1.015, svgOrigin: "0 -120", duration: 0.8, ease: "sine.inOut" }, t0 + i * 1.6);
        tl.to(`#${id}-corpo`, { scaleY: 1, svgOrigin: "0 -120", duration: 0.8, ease: "sine.inOut" }, t0 + i * 1.6 + 0.8);
      }
    },
  };
})();
