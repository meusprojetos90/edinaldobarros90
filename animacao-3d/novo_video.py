"""Cria um vídeo animado 3D (motor do Kit E-se, adaptado à marca Memória da Alma).

Uso: python3 animacao-3d/novo_video.py <slug> <roteiro.json>
  roteiro.json = mesmo formato de modelo/scripts/gerar_voz.py (falas, pausas, motor, voz_heygen)

Faz: copia modelo + motor para animacao-3d/videos/<slug>, gera a voz neural (HeyGen) com o
tempo real de cada palavra, escreve assets/audio/voz.wav, transcript.json, PALAVRAS.txt e ui.json.
Depois: escreva src/cenas.js e rode  node tools/construir.mjs <slug>  /  node tools/renderizar.mjs <slug>
(rodar de dentro de animacao-3d/).
"""
import json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
slug, roteiro = sys.argv[1], os.path.abspath(sys.argv[2])
P = os.path.join(AQUI, "meus-videos", slug)
if os.path.exists(P):
    sys.exit(f"{P} já existe")
shutil.copytree(os.path.join(AQUI, "modelo"), P)
shutil.copytree(os.path.join(AQUI, "motor"), os.path.join(P, "src", "motor"))
os.makedirs(os.path.join(P, "assets", "audio"), exist_ok=True)
os.makedirs(os.path.join(P, "assets", "js"), exist_ok=True)
shutil.copy(roteiro, os.path.join(P, "roteiro.json"))
subprocess.run([sys.executable, os.path.join(RAIZ, "modelo", "scripts", "gerar_voz.py"), os.path.join(P, "roteiro.json")], check=True)
src_wav = os.path.join(P, "assets", "voz.wav")
dst_wav = os.path.join(P, "assets", "audio", "voz.wav")
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", src_wav, "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", dst_wav], check=True)
os.remove(src_wav)
d = json.load(open(os.path.join(P, "assets", "timing.json")))
words = [{"text": w["text"], "start": w["start"], "end": w["end"]} for w in d["words"]]
json.dump({"words": words}, open(os.path.join(P, "assets", "audio", "transcript.json"), "w"), ensure_ascii=False)
open(os.path.join(P, "PALAVRAS.txt"), "w").write("\n".join(f'{w["start"]:.2f}\t{w["text"]}' for w in words) + "\n")
voz = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst_wav]).decode())
total = round(voz + 1.8, 1)
for f in ["index.html", "compositions/film.html", "meta.json"]:
    fp = os.path.join(P, f)
    s = open(fp).read().replace("__TOTAL__", str(total)).replace("__VOZ__", f"{voz:.3f}").replace("__NOME__", slug)
    open(fp, "w").write(s)
ui = json.load(open(os.path.join(P, "ui.json")))
ui["duracao"] = total
json.dump(ui, open(os.path.join(P, "ui.json"), "w"), ensure_ascii=False, indent=2)
print(f"\nProjeto: animacao-3d/meus-videos/{slug} · voz {voz:.1f}s · vídeo {total}s · {len(words)} palavras")
