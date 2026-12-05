"""Gera a narração (voz.wav) e os tempos de cada palavra (timing.json) a partir do roteiro.

Uso:
  python3 modelo/scripts/gerar_voz.py videos/NNN-slug/roteiro.json

roteiro.json:
  { "motor": "heygen",                     # "heygen" (voz neural, padrão) ou "mac" (protótipo)
    "voz_heygen": "a3a4aa242aaf431ea8ec2c4b3bb332fa",   # Wade (masc., narrativa)
    "voz": "Reed (Português (Brasil))", "velocidade": 175,
    "falas": ["Frase 1.", "Frase 2.", ...],
    "pausas": [0.35, 0.3, ...] }          # opcional: pausa depois de cada frase (s)

Saída em <pasta-do-video>/assets/: vo/s1.wav..., voz.wav (−16 LUFS), timing.json
Voz do Mac = protótipo. Para a versão final, grave a voz do Edinaldo (ou ElevenLabs)
frase a frase com os mesmos nomes s1.wav, s2.wav... em assets/vo e rode com --sem-tts.
"""
import json, os, subprocess, sys

roteiro_path = sys.argv[1]
sem_tts = "--sem-tts" in sys.argv
pasta = os.path.dirname(os.path.abspath(roteiro_path))
r = json.load(open(roteiro_path))
falas = r["falas"]
pausas = r.get("pausas") or [0.35] * len(falas)
voz = r.get("voz", "Reed (Português (Brasil))")
motor = r.get("motor", "heygen")
voz_heygen = r.get("voz_heygen", "a3a4aa242aaf431ea8ec2c4b3bb332fa")
HEYGEN_TTS = os.path.expanduser("~/.claude/skills/media-use/audio/scripts/heygen-tts.mjs")
vel = str(r.get("velocidade", 175))
vo = os.path.join(pasta, "assets", "vo")
os.makedirs(vo, exist_ok=True)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

def falar_heygen(texto, wav, wj):
    """Voz neural no idioma do roteiro. Confere o resultado e tenta mais uma vez antes de desistir."""
    cmd = ["node", HEYGEN_TTS, texto, "-o", wav, "--voice", voz_heygen, "--lang", r.get("idioma", "pt"), "--words", wj]
    if not os.path.exists(HEYGEN_TTS):
        sys.exit("VOZ NÃO INSTALADA: rode  npx --yes hyperframes skills update media-use")
    problema = ""
    for tentativa in (1, 2):
        if os.path.exists(wj):
            os.remove(wj)
        p = subprocess.run(cmd, text=True, capture_output=True, encoding="utf-8", errors="replace")
        if p.returncode != 0 and "expired" in (p.stdout + p.stderr).lower():
            subprocess.run("npx --yes hyperframes@0.10.4 auth refresh", shell=True)    # renova o login que venceu
            p = subprocess.run(cmd, text=True, capture_output=True, encoding="utf-8", errors="replace")
        if p.returncode != 0:
            sys.exit("A voz falhou: " + (p.stdout + p.stderr).strip()[-600:])
        problema = problema_na_voz(texto, wav, wj)
        if not problema:
            return json.load(open(wj, encoding="utf-8"))
        print(f"voz com problema ({problema}), tentativa {tentativa}: {texto}")
    sys.exit(f"VOZ COM PROBLEMA ({problema}) na frase: {texto}")

def problema_na_voz(texto, wav, wj):
    if not os.path.exists(wj):
        return "sem o tempo das palavras"
    ditas, escritas, d = json.load(open(wj, encoding="utf-8")), len(texto.split()), dur(wav)
    if len(ditas) < 0.8 * escritas:
        return "faltam palavras"
    if not 0.15 <= d / escritas <= 0.95:
        return "velocidade estranha"
    s = subprocess.run(["ffmpeg", "-nostdin", "-i", wav, "-af", "silencedetect=n=-40dB:d=1.5", "-f", "null", "-"], text=True, capture_output=True).stderr
    inicios = [float(x.split()[0]) for x in s.split("silence_start:")[1:]]
    if any(i < d - 1.6 for i in inicios):
        return "silêncio no meio"
    return ""

t, segs, words, wid = 0.3, [], [], 0
for i, l in enumerate(falas):
    wav = os.path.join(vo, f"s{i+1}.wav")
    palavras_reais = None
    if not sem_tts and motor == "heygen":
        palavras_reais = falar_heygen(l, wav, os.path.join(vo, f"s{i+1}.words.json"))
    elif sem_tts and os.path.exists(os.path.join(vo, f"s{i+1}.words.json")):
        palavras_reais = json.load(open(os.path.join(vo, f"s{i+1}.words.json")))
    if not sem_tts and motor == "mac":
        aiff = os.path.join(vo, f"s{i+1}.aiff")
        subprocess.run(["say", "-v", voz, "-r", vel, "-o", aiff, l], check=True)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", aiff, "-af", trim, "-ar", "44100", wav], check=True)
        os.remove(aiff)
    d = dur(wav)
    segs.append({"id": f"s{i+1}", "start": round(t, 3), "end": round(t + d, 3), "text": l})
    if palavras_reais:
        for w in palavras_reais:
            words.append({"id": f"w{wid}", "text": w["text"], "start": round(t + w["start"], 3), "end": round(t + w["end"], 3), "seg": i})
            wid += 1
        t += d + (pausas[i] if i < len(pausas) else 0.35)
        continue
    ws = l.split()
    peso = [len(w.strip(",.?!")) + 1.5 + (2.2 if w[-1] in ",.?!" else 0) for w in ws]
    tot, c = sum(peso), t
    for w, p in zip(ws, peso):
        dd = d * p / tot
        words.append({"id": f"w{wid}", "text": w, "start": round(c, 3), "end": round(c + dd * 0.92, 3), "seg": i})
        wid += 1
        c += dd
    t += d + (pausas[i] if i < len(pausas) else 0.35)

json.dump({"segments": segs, "words": words, "total": round(t, 3)}, open(os.path.join(pasta, "assets", "timing.json"), "w"), ensure_ascii=False, indent=1)
inp, flt = [], []
for i, s in enumerate(segs):
    inp += ["-i", os.path.join(vo, f"s{i+1}.wav")]
    ms = int(s["start"] * 1000)
    flt.append(f"[{i}]adelay={ms}|{ms}[a{i}]")
flt.append("".join(f"[a{i}]" for i in range(len(segs))) + f"amix=inputs={len(segs)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[o]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[o]", "-ar", "44100", os.path.join(pasta, "assets", "voz.wav")], check=True)
for s in segs:
    print(f'{s["id"]}  {s["start"]:6.2f} → {s["end"]:6.2f}  {s["text"]}')
print(f"total da narração: {t:.2f}s")
