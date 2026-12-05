"""Voz escolhida para cada idioma (lista em vozes.json, escolha em voz-escolhida.json)."""
import json, os


def _ler(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def vozes(pasta):
    return _ler(os.path.join(pasta, "vozes.json"))


def voz_do_idioma(pasta, idioma):
    ids = [v["id"] for v in vozes(pasta)[idioma]["opcoes"]]
    escolhida = _ler(os.path.join(pasta, "voz-escolhida.json")).get(idioma)
    return escolhida if escolhida in ids else ids[0]
