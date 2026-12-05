"""Escreve o campo "Vídeo" do painel (tudo o que vai acontecer, cena por cena) e lê de volta o que foi editado."""
import re

MUDAR = "O QUE EU QUERO MUDAR (escreva embaixo desta linha):"
IDIOMAS = {"pt": "Português (Brasil)", "es": "Español"}
FALA = re.compile(r"^\s*FALA\s*(\d+)\s*:(.*)$", re.I)

# nome da cena, o que aparece, e quem está nela ("prot" = o personagem principal da história)
CENAS = {
    "praia_medo": ("Praia: o medo", "Praia ao entardecer. O personagem fica longe da água e se encolhe de medo.", "prot"),
    "consultorio_medico": ("Consultório do médico", "Médico de jaleco com a prancheta \"EXAMES NORMAL\". O personagem, triste, encolhe os ombros.", "prot e o médico"),
    "sala_regressao": ("Sala de regressão", "Sala de terapia em azul escuro. O personagem deita no divã e fecha os olhos, lembranças douradas sobem.", "prot e o Terapeuta"),
    "navio_tempestade": ("Navio na tempestade", "Lembrança em tons frios: convés de navio, chuva, mar bravo e relâmpago.", "prot"),
    "praia_feliz": ("Praia feliz", "Praia de dia. O personagem entra no mar e comemora.", "prot"),
    "pergunta": ("Uma pergunta", "O personagem chega e levanta a mão, com um balão de interrogação.", "prot e o Terapeuta"),
    "porta_luz": ("Porta de luz", "O Terapeuta aponta e uma porta de luz se abre.", "o Terapeuta"),
    "caminho_origem": ("Caminho das memórias", "Os dois caminham por um corredor de lembranças até uma luz dourada.", "prot e o Terapeuta"),
    "chamada_comentarios": ("Chamada final", "O Terapeuta acena para a câmera, com um balão dourado.", "o Terapeuta"),
    "egito": ("Egito antigo", "Deserto ao entardecer, pirâmides e palmeiras. Caminhada de túnica.", "o \"Você\""),
    "medieval": ("Vila antiga à noite", "Rua de pedra à noite, casas antigas e tochas.", "o \"Você\""),
    "guerra": ("Cidade em guerra", "Cidade em tom sépia, escombros e fumaça, expressão triste.", "o \"Você\""),
    "hoje_memorias": ("Memórias no consultório", "Consultório nos dias de hoje, quadros de outras épocas giram no alto.", "prot e o Terapeuta"),
    "janela_pergunta": ("Pensando à janela", "Close pensativo diante da janela, com a cidade à noite.", "prot"),
}
PROT = {"mulher": "a personagem principal (Marina: cabelo longo e blusa azul)",
        "homem": "o personagem principal (o \"Você\": moletom azul e cachecol dourado)"}


def duracao(falas):
    return min(29, round(sum(len(f.split()) for f in falas) / 3 + 2.5))


def descrever(r, voz, idioma):
    falas, cenas, b = r["falas"], r["cenas"], r.get("banco", {})
    origem = f"capítulo {b['capitulo']} do romance Amor e Missão de Almas" if b.get("capitulo") else "história fora do livro"
    linhas = ["TIPO DE VÍDEO: animação 3D com personagens, vertical 1080×1920 (Reels)",
              f"IDIOMA: {IDIOMAS[idioma]}",
              f"VOZ: {voz}",
              f"DURAÇÃO: cerca de {duracao(falas)} segundos (o máximo é 29)",
              f"ORIGEM: {origem}",
              "", "A HISTÓRIA", r.get("historia") or " ".join(falas),
              "", "COMO O VÍDEO FUNCIONA, CENA POR CENA"]
    for n, c in enumerate(cenas):
        nome, mostra, quem = CENAS.get(c["cena"], (c["cena"], "", "prot"))
        prot = PROT["homem" if c.get("opcoes", {}).get("prot") == "homem" else "mulher"]
        fim = cenas[n + 1]["fala"] - 1 if n + 1 < len(cenas) else len(falas)
        linhas += ["", f"CENA {n + 1}: {nome}", f"Na tela: {mostra}", f"Quem aparece: {quem.replace('prot', prot)}"]
        if c.get("etiqueta"):
            linhas.append(f"Etiqueta no alto: {c['etiqueta']}")
        for k in range(c["fala"], fim + 1):
            linhas.append(f"FALA {k}: {falas[k - 1]}")
            if r.get("pill") and r["pill"]["fala"] == k:
                linhas.append(f"Aviso no alto a partir desta fala: {r['pill']['texto']}")
    linhas += ["", "ACABAMENTO",
               "Legenda grande na tela, de 1 a 3 palavras por vez, acompanhando a voz.",
               f"Palavras em dourado: {', '.join(r.get('destaques', [])) or 'nenhuma'}",
               "A voz lê somente as linhas que começam com FALA. Sem música.",
               "Depois da última fala, a cena continua por cerca de 2 segundos.",
               "", MUDAR]
    if r.get("pedido"):
        linhas.append(r["pedido"])
    return "\n".join(linhas)


def _partes(texto):
    texto = texto.replace("\r", "")
    if MUDAR not in texto:
        raise ValueError(f"Não apague a linha \"{MUDAR}\".")
    corpo, pedido = texto.split(MUDAR, 1)
    falas, resto = [], []
    for linha in corpo.split("\n"):
        m = FALA.match(linha)
        if m:
            falas.append((int(m[1]), " ".join(m[2].split())))
        elif linha.strip():
            resto.append(" ".join(linha.split()))
    return falas, resto, pedido.strip()


def ler(novo, original):
    """Devolve (falas, pedido). Recusa o que seria perdido: só as falas e o pedido são gravados."""
    falas, resto, pedido = _partes(novo)
    antes, fixo, _ = _partes(original)
    if [n for n, _ in falas] != [n for n, _ in antes]:
        raise ValueError("Mantenha uma linha \"FALA\" para cada fala, com o mesmo número.")
    if resto != fixo:
        raise ValueError("Aqui você muda o texto das linhas FALA. Para mudar cena, voz ou outra coisa, escreva no fim, em \"O QUE EU QUERO MUDAR\".")
    return [t for _, t in falas], pedido
