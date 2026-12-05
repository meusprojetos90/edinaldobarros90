"""Lista os vídeos prontos (usado pelo painel)."""
import functools, json, os, re, subprocess


def ler(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeError):
        return ""


@functools.lru_cache(maxsize=512)
def medir(caminho, _quando):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", caminho],
                           text=True, capture_output=True, timeout=30)
        return round(float(r.stdout))
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def coletar(raiz):
    pasta = os.path.join(raiz, "entregas", "videos")
    nomes = [n for n in os.listdir(pasta) if n.lower().endswith(".mp4")] if os.path.isdir(pasta) else []
    videos = []
    for nome in nomes:
        slug, caminho = nome[:-4], os.path.join(pasta, nome)
        try:
            roteiro = json.loads(ler(os.path.join(raiz, "animacao-3d", "roteiros", slug + ".json")))
        except ValueError:
            roteiro = {}
        parte = roteiro.get("parte")
        videos.append({"slug": slug, "arquivo": nome, "parte": parte,
                       "titulo": roteiro.get("titulo") or slug.replace("-", " ").capitalize(),
                       "legenda": ler(os.path.join(pasta, slug + "-legenda.txt")).strip(),
                       "duracao": medir(caminho, os.path.getmtime(caminho)), "data": os.path.getmtime(caminho)})

    def serie(v):
        return re.sub(r"-parte-\d+$", "", v["slug"])

    recente = {}
    for v in videos:
        recente[serie(v)] = max(v["data"], recente.get(serie(v), 0))
    return sorted(videos, key=lambda v: (-recente[serie(v)], serie(v), (v["parte"] or {}).get("n", 0)))
