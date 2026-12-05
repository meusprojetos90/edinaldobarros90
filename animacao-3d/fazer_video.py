"""Faz um vídeo animado da série Memória da Alma a partir de um roteiro aprovado.

Uso (de qualquer pasta):
  python3 animacao-3d/fazer_video.py animacao-3d/roteiros/<slug>.json            # previa + video final
  python3 animacao-3d/fazer_video.py animacao-3d/roteiros/<slug>.json --previa   # so a folha de previa (sem render)
  python3 animacao-3d/fazer_video.py ... --nova-voz                              # regera a voz

Roteiro (JSON):
{
  "titulo": "Medo de água",
  "idioma": "pt",                      # "pt" (Português do Brasil) ou "es" (espanhol)
  "modelo": "A",                       # A = historia de paciente, B = pergunta no consultorio, C = linha do tempo
  "falas": ["Frase 1.", "Frase 2.", ...],          # 70 a 130 palavras no total
  "cenas": [ {"cena": "praia_medo", "fala": 1, "opcoes": {"prot": "mulher"}, "etiqueta": "HISTÓRIA ILUSTRATIVA"}, ... ],
  "destaques": ["pavor", "água"],      # palavras da legenda em dourado
  "pill": {"texto": "COMENTA AQUI", "fala": 5},   # opcional
  "legenda_post": "texto para a legenda do Instagram",
  "parte": {"n": 1, "de": 3}            # opcional: põe "PARTE 1 DE 3" e "CONTINUA NA PARTE 2" sozinho
}
LIMITE: cada vídeo tem no máximo 29 s (≈ 55 palavras). Texto maior → várias partes:
  python3 animacao-3d/fazer_video.py roteiros/x-parte-1.json roteiros/x-parte-2.json roteiros/x-parte-3.json
Cada cena começa na primeira palavra da sua fala e vai até a próxima cena.
Cenas disponíveis: ver animacao-3d/CENAS.md
"""
import json, os, re, shutil, subprocess, sys
from vozes import voz_do_idioma

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
PREVIA, NOVA_VOZ, SO_VOZ = "--previa" in sys.argv, "--nova-voz" in sys.argv, "--so-voz" in sys.argv
MAX_SEG = 29.0          # duração máxima de cada vídeo (Reels curto). Passou disso: dividir em partes.
MAX_PALAVRAS = 55       # ≈ 27 s de fala na voz neural
def abrir_pagina():     # abre o painel nos vídeos prontos; se falhar, o vídeo continua valendo
    subprocess.run([sys.executable, os.path.join(RAIZ, "ferramentas", "painel.py"), "--abrir", "--aba=prontos"])

if len(args) > 1:       # várias partes: faz uma por vez, na ordem
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    for a in args:
        print(f"\n===== {os.path.basename(a)} =====")
        if subprocess.run([sys.executable, os.path.abspath(__file__), a, *flags, "--sem-pagina"]).returncode != 0:
            sys.exit(f"Parou em {a}")
    if not PREVIA and not SO_VOZ:
        abrir_pagina()
    sys.exit(0)
rp = os.path.abspath(args[0])
R = json.load(open(rp))
slug = os.path.splitext(os.path.basename(rp))[0]
assert re.match(r"^[a-z0-9-]+$", slug), "nome do arquivo do roteiro: só minúsculas, números e hífen"
P = os.path.join(AQUI, "meus-videos", slug)

def run(cmd, cwd=None, quiet=False):
    r = subprocess.run(cmd, cwd=cwd, text=True, capture_output=quiet)
    if r.returncode != 0:
        print((r.stdout or "") + (r.stderr or ""))
        sys.exit(f"Falhou: {' '.join(cmd)}")
    return r

# 0) cada vídeo tem no máximo 29 s: confere o tamanho do texto antes de gastar voz
n_pal = sum(len(f.split()) for f in R["falas"])
if n_pal > MAX_PALAVRAS:
    sys.exit(f"TEXTO LONGO DEMAIS: {n_pal} palavras (máximo {MAX_PALAVRAS} por vídeo, ≈ 29 s). Divida em partes: <nome>-parte-1.json, <nome>-parte-2.json... com \"parte\": {{\"n\": 1, \"de\": 2}}.")

# 1) projeto + voz (a voz só é refeita se as falas mudaram ou com --nova-voz)
falas_json = os.path.join(P, "roteiro.json")
IDIOMA = R.get("idioma", "pt")
assert IDIOMA in ("pt", "es"), "idioma: use pt ou es"
# sempre voz neural nativa do idioma (a voz do computador saía ruim e foi retirada)
voz_roteiro = {"motor": "heygen", "idioma": IDIOMA, "voz_heygen": R.get("voz_heygen") or voz_do_idioma(AQUI, IDIOMA), "falas": R["falas"], "pausas": R.get("pausas", [0.3] * len(R["falas"]))}
if os.path.exists(P) and not os.path.exists(os.path.join(P, "assets", "audio", "voz.wav")):
    shutil.rmtree(P)    # a voz falhou na última tentativa: começa o projeto de novo
antigo = json.load(open(falas_json)) if os.path.exists(P) else {}
precisa_voz = NOVA_VOZ or any(antigo.get(k) != voz_roteiro[k] for k in ("falas", "motor", "voz_heygen", "idioma"))
if not os.path.exists(P):
    tmp = os.path.join(AQUI, "roteiros", f".voz-{slug}.json")
    json.dump(voz_roteiro, open(tmp, "w"), ensure_ascii=False)
    run([sys.executable, os.path.join(AQUI, "novo_video.py"), slug, tmp]); os.remove(tmp)
elif precisa_voz:
    json.dump(voz_roteiro, open(falas_json, "w"), ensure_ascii=False, indent=1)
    shutil.rmtree(os.path.join(P, "assets", "vo"), ignore_errors=True)
    os.remove(os.path.join(P, "assets", "audio", "voz.wav"))    # se a voz falhar, a próxima vez recomeça
    run([sys.executable, os.path.join(RAIZ, "modelo", "scripts", "gerar_voz.py"), falas_json])
    src = os.path.join(P, "assets", "voz.wav"); dst = os.path.join(P, "assets", "audio", "voz.wav")
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", src, "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", dst]); os.remove(src)
    d = json.load(open(os.path.join(P, "assets", "timing.json")))
    json.dump({"words": [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in d["words"]]}, open(os.path.join(P, "assets", "audio", "transcript.json"), "w"), ensure_ascii=False)
    voz = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst], quiet=True).stdout)
    total = round(voz + 1.8, 1)
    for f in ["index.html", "compositions/film.html"]:
        fp = os.path.join(P, f); s = open(fp).read()
        s = re.sub(r'data-duration="[\d.]+"( data-width="1080" data-height="1920">)', rf'data-duration="{total}"\1', s)
        s = re.sub(r'(id="(?:film|ui)"[^>]*data-duration=")[\d.]+', rf'\g<1>{total}', s)
        s = re.sub(r'(id="voz"[^>]*data-duration=")[\d.]+', rf'\g<1>{voz:.3f}', s)
        s = re.sub(r'\.set\(\{\}, \{\}, [\d.]+\)', f'.set({{}}, {{}}, {total})', s)
        open(fp, "w").write(s)

if SO_VOZ:
    wav = os.path.join(P, "assets", "audio", "voz.wav")
    s = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], quiet=True).stdout)
    if s + 1.8 > MAX_SEG + .05:
        sys.exit(f"VÍDEO LONGO DEMAIS: {s + 1.8:.1f} s (máximo {MAX_SEG:.0f} s). Encurte as falas.")
    print(f"VOZ: {wav}")
    sys.exit(0)

# motor sempre atualizado (biblioteca de cenas e personagens)
for f in os.listdir(os.path.join(AQUI, "motor")):
    shutil.copy(os.path.join(AQUI, "motor", f), os.path.join(P, "src", "motor", f))

# 2) tempos das cenas pela primeira palavra de cada fala
d = json.load(open(os.path.join(P, "assets", "timing.json")))
voz = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(P, "assets", "audio", "voz.wav")], quiet=True).stdout)
total = round(voz + 1.8, 1)
inicio_fala = {}
for w in d["words"]:
    inicio_fala.setdefault(w["seg"] + 1, w["start"])
cenas = R["cenas"]
ini = [0.0] + [max(0.0, round(inicio_fala[c["fala"]] - 0.15, 2)) for c in cenas[1:]]
fim = ini[1:] + [total]
catalogo = open(os.path.join(AQUI, "motor", "cenas-marca.js")).read()
for c in cenas:
    assert f"export function {c['cena']}(" in catalogo, f"cena desconhecida: {c['cena']} (ver CENAS.md)"
if IDIOMA == "es":
    for c in cenas:
        c.setdefault("opcoes", {})["idioma"] = "es"
linhas = [f"  [(a, b) => C.{c['cena']}(a, b, {json.dumps(c.get('opcoes', {}), ensure_ascii=False)}), {a}, {b if i < len(cenas) - 1 else 999}]," for i, (c, a, b) in enumerate(zip(cenas, ini, fim))]
open(os.path.join(P, "src", "cenas.js"), "w").write(
    f"// Gerado por fazer_video.py a partir de roteiros/{slug}.json — não edite à mão.\n"
    "import { CATALOGO as C } from './motor/cenas-marca.js';\nexport const CENAS = [\n" + "\n".join(linhas) + "\n];\n")

# 3) legendas e elementos
el = []
parte = R.get("parte")
if parte and not cenas[0].get("etiqueta"):
    cenas[0]["etiqueta"] = f"PARTE {parte['n']} DE {parte['de']}"
if parte and parte["n"] < parte["de"] and not R.get("pill"):
    R["pill"] = {"texto": f"{'CONTINÚA EN LA' if IDIOMA == 'es' else 'CONTINUA NA'} PARTE {parte['n'] + 1}", "fala": len(R["falas"])}
for c, a, b in zip(cenas, ini, fim):
    if c.get("etiqueta"):
        el.append({"tipo": "etiqueta", "texto": c["etiqueta"], "inicio": round(a + .2, 2), "fim": round(b, 2), "topo": 230})
if R.get("pill"):
    a = round(inicio_fala[R["pill"]["fala"]], 2)
    el.append({"tipo": "pill", "texto": R["pill"]["texto"], "inicio": a, "fim": total, "topo": 224})
json.dump({"duracao": total, "palavrasPorLegenda": 3, "destaques": [x.lower() for x in R.get("destaques", [])], "trocas": {}, "elementos": el}, open(os.path.join(P, "ui.json"), "w"), ensure_ascii=False, indent=2)

if total > MAX_SEG + .05:
    sys.exit(f"VÍDEO LONGO DEMAIS: {total:.1f} s (máximo {MAX_SEG:.0f} s). Encurte as falas ou divida em partes.")

# 4) montar e gerar a prévia (1 quadro no meio de cada cena)
run(["node", "tools/construir.mjs", slug, "--sem-check"], cwd=AQUI)
meios = ",".join(f"{(a + b) / 2:.2f}" for a, b in zip(ini, fim))
r = run(["npx", "--yes", "hyperframes@0.9.16", "snapshot", "--at", meios], cwd=P, quiet=True)
folha = re.findall(r"(/\S.*contact-sheet[^\s]*\.jpg)", r.stdout)
print("\nCENAS:")
for c, a, b in zip(cenas, ini, fim):
    print(f"  {a:5.1f}s → {b:5.1f}s  {c['cena']}  (fala {c['fala']})")
print(f"PREVIA: {folha[0] if folha else '(sem folha)'}")
if PREVIA:
    sys.exit(0)

# 5) render final + entrega
run(["node", "tools/renderizar.mjs", slug], cwd=AQUI)
os.makedirs(os.path.join(RAIZ, "entregas", "videos"), exist_ok=True)
final = os.path.join(RAIZ, "entregas", "videos", f"{slug}.mp4")
shutil.copy(os.path.join(P, f"{slug}.mp4"), final)
if R.get("legenda_post"):
    open(os.path.join(RAIZ, "entregas", "videos", f"{slug}-legenda.txt"), "w").write(R["legenda_post"].strip() + "\n")
print(f"\nVIDEO: {final}")
if "--sem-pagina" not in sys.argv:
    abrir_pagina()
