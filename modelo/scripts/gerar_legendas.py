"""Gera compositions/legendas.html a partir de assets/timing.json (padrão da marca).
Uso: python3 gerar_legendas.py <pasta-do-video> [duracao_total]"""
import json, sys, html
pasta = sys.argv[1]; dur = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
topo = int(sys.argv[3]) if len(sys.argv) > 3 else 1110
d = json.load(open(f"{pasta}/assets/timing.json"))
words = d["words"]; dur = dur or d["total"] + 2
grupos, g = [], []
for i, w in enumerate(words):
    g.append(w)
    fim_frase = w["text"][-1] in ".?!,"
    prox = words[i + 1] if i + 1 < len(words) else None
    pausa = prox and prox["start"] - w["end"] >= 0.15
    if len(g) >= 3 or fim_frase or pausa or not prox or (prox and prox["seg"] != w["seg"]):
        grupos.append(g); g = []
divs, js = [], []
for gi, g in enumerate(grupos):
    spans = " ".join(f'<span id="lg-{w["id"]}" class="lg-p">{html.escape(w["text"].upper())}</span>' for w in g)
    divs.append(f'    <div id="lg-g{gi}" class="lg-grupo">{spans}</div>')
    ini = max(0.1, g[0]["start"] - 0.08)
    nxt = grupos[gi + 1][0]["start"] - 0.08 if gi + 1 < len(grupos) else g[-1]["end"] + 0.6
    fim = min(g[-1]["end"] + 0.5, nxt)
    js.append(f'    tl.fromTo("#lg-g{gi}", {{ opacity: 0, scale: 0.86, visibility: "visible" }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: "back.out(3)" }}, {ini:.3f});')
    for w in g:
        js.append(f'    tl.to("#lg-{w["id"]}", {{ color: "#F5C870", scale: 1.08, duration: 0.06 }}, {w["start"]:.3f});')
        js.append(f'    tl.to("#lg-{w["id"]}", {{ color: "#FBF3E2", scale: 1, duration: 0.08 }}, {w["end"]:.3f});')
    js.append(f'    tl.to("#lg-g{gi}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {fim - 0.1:.3f});')
    js.append(f'    tl.set("#lg-g{gi}", {{ opacity: 0, visibility: "hidden" }}, {fim:.3f});')
out = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .lg-grupo {{
      position: absolute; left: 0; right: 0; top: {topo}px; text-align: center; opacity: 0; visibility: hidden;
      font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 66px; line-height: 1.1;
      color: #FBF3E2; -webkit-text-stroke: 14px #16193A; paint-order: stroke fill; overflow: visible;
      padding: 0 120px;
    }}
    .lg-p {{ display: inline-block; text-shadow: 0 6px 0 rgba(22,25,58,0.6); }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="1080" data-height="1920">
{chr(10).join(divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["legendas"] = tl;
  </script>
</template>
'''
open(f"{pasta}/compositions/legendas.html", "w").write(out)
print(len(grupos), "grupos")
