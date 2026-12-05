"""Painel do Edinaldo: revisar, aprovar e gerar vídeos pelo navegador. Funciona no Mac e no Windows.

  python3 ferramentas/painel.py --abrir      # liga o painel (se preciso) e abre no navegador
  python3 ferramentas/painel.py --servir N   # (uso interno) roda o servidor na porta N
"""
import json, os, re, shutil, subprocess, sys, threading, time, urllib.error, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

import descricao
import pagina

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "animacao-3d"))
from vozes import voz_do_idioma, vozes

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
PORTAS = range(8777, 8787)
MAX_PALAVRAS = 55
APP = "painel-edinaldo"


class Aviso(Exception):
    """Mensagem simples para mostrar ao Edinaldo."""


def versao():
    return str(max(os.path.getmtime(os.path.join(AQUI, f)) for f in ("painel.py", "pagina.py", "descricao.py", "../animacao-3d/vozes.py")))


def caminho_roteiro(raiz, i):
    c = os.path.join(raiz, "animacao-3d", "banco", f"{i}.json")
    if not isinstance(i, str) or not re.fullmatch(r"[a-z0-9-]+", i) or not os.path.isfile(c):
        raise Aviso("Não encontrei esse roteiro.")
    return c


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def gravar(caminho, dados):
    with open(caminho + ".tmp", "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    os.replace(caminho + ".tmp", caminho)


def contar(falas):
    return sum(len(f.split()) for f in falas)


SUFIXO = {"pt": "", "es": "-es"}


def pasta_motor(raiz):
    return os.path.join(raiz, "animacao-3d")


def saidas(raiz, slug, texto, idioma):
    """O que já existe deste roteiro num idioma: vídeo pronto e narração (só vale se for do texto e da voz atuais)."""
    projeto = os.path.join(pasta_motor(raiz), "meus-videos", slug)
    wav = os.path.join(projeto, "assets", "audio", "voz.wav")
    voz = None
    if texto and os.path.isfile(wav):
        try:
            feito = carregar(os.path.join(projeto, "roteiro.json"))
            if feito.get("falas") == texto["falas"] and feito.get("voz_heygen") == voz_do_idioma(pasta_motor(raiz), idioma):
                voz = int(os.path.getmtime(wav))
        except (OSError, ValueError, KeyError):
            pass
    return {"video": os.path.isfile(os.path.join(raiz, "entregas", "videos", slug + ".mp4")), "voz": voz}


def descrito(raiz, i, inteiro, idioma):
    """O campo "Vídeo" e os dados técnicos de um roteiro num idioma (None se não houver a versão)."""
    r = json.loads(json.dumps(inteiro))
    es = r.pop("es", None)
    if idioma == "es":
        if not es:
            return None, None
        r.update(es)
        traduzir_fixos(r)
    pasta = pasta_motor(raiz)
    voz = voz_do_idioma(pasta, idioma)
    nome = next(v["nome"] for v in vozes(pasta)[idioma]["opcoes"] if v["id"] == voz)
    cenas = "; ".join(f"{c['cena']} na fala {c['fala']}" + (f" {json.dumps(c['opcoes'], ensure_ascii=False)}" if c.get("opcoes") else "") for c in r["cenas"])
    tecnico = "\n".join([f"Arquivo: animacao-3d/banco/{i}.json", f"Idioma: {idioma}", f"Modelo: {r.get('modelo', 'A')}",
                         f"Voz: {nome} (id {voz})", f"Cenas: {cenas}", f"Aviso na tela: {json.dumps(r.get('pill'), ensure_ascii=False)}",
                         f"Destaques: {', '.join(r.get('destaques', []))}"])
    return descricao.descrever(r, nome, idioma), tecnico


def listar(raiz):
    pasta = os.path.join(raiz, "animacao-3d", "banco")
    itens = []
    for nome in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
        if not nome.endswith(".json"):
            continue
        try:
            r = carregar(os.path.join(pasta, nome))
            b = r.get("banco", {})
            i = nome[:-5]
            es = r.get("es")
            textos = {l: descrito(raiz, i, r, l) for l in SUFIXO}
            itens.append({"video": {l: t[0] for l, t in textos.items()}, "tecnico": {l: t[1] for l, t in textos.items()}, "pedido": r.get("pedido", ""),
                          "es": es and {"titulo": es["titulo"], "falas": es["falas"], "legenda": es.get("legenda_post", ""), "palavras": contar(es["falas"])},
                          "saidas": {l: saidas(raiz, i + SUFIXO[l], es if l == "es" else r, l) for l in SUFIXO},
                          "id": nome[:-5], "titulo": r["titulo"], "falas": r["falas"], "cenas": r["cenas"],
                          "legenda": r.get("legenda_post", ""), "palavras": contar(r["falas"]),
                          "capitulo": b.get("capitulo"), "origem": b.get("origem", "romance"),
                          "status": b.get("status", "novo"), "excluido": b.get("excluido", False), "mudou": b.get("mudou", False),
                          "pronto": os.path.isfile(os.path.join(raiz, "entregas", "videos", nome[:-5] + ".mp4"))
                                    or os.path.isfile(os.path.join(raiz, "entregas", "videos", nome[:-5] + "-es.mp4"))})
        except (OSError, ValueError, KeyError, TypeError):
            print(f"roteiro com problema: {nome}", file=sys.stderr)
    return itens


def salvar(raiz, i, titulo, falas, legenda, idioma="pt"):
    c = caminho_roteiro(raiz, i)
    inteiro = carregar(c)
    r = inteiro.get("es") if idioma == "es" else inteiro
    if not r:
        raise Aviso("Este roteiro ainda não tem versão em espanhol.")
    if not (isinstance(falas, list) and len(falas) == len(r["falas"]) and all(isinstance(f, str) and f.strip() and len(f) < 600 for f in falas)):
        raise Aviso("Nenhuma fala pode ficar vazia.")
    if not (isinstance(titulo, str) and titulo.strip() and isinstance(legenda, str)):
        raise Aviso("O título não pode ficar vazio.")
    falas = [" ".join(f.split()) for f in falas]
    b = inteiro.setdefault("banco", {})
    if falas != r["falas"] or titulo.strip() != r["titulo"] or legenda.strip() != r.get("legenda_post", ""):
        b["mudou"] = True
    r.update(titulo=titulo.strip(), falas=falas, legenda_post=legenda.strip())
    gravar(c, inteiro)


def salvar_video(raiz, i, titulo, video, legenda, idioma="pt"):
    """Salva a partir do campo "Vídeo": as linhas FALA e o pedido escrito no fim."""
    c = caminho_roteiro(raiz, i)
    original = descrito(raiz, i, carregar(c), "es" if idioma == "es" else "pt")[0]
    if original is None:
        raise Aviso("Este roteiro ainda não tem versão em espanhol.")
    if not isinstance(video, str) or len(video) > 20000:
        raise Aviso("O campo Vídeo está vazio ou grande demais.")
    try:
        falas, pedido = descricao.ler(video, original)
    except ValueError as e:
        raise Aviso(str(e))
    salvar(raiz, i, titulo, falas, legenda, idioma)
    r = carregar(c)
    r["pedido"] = pedido
    gravar(c, r)


def conferir_tamanho(r):
    n = contar(r["falas"])
    if n > MAX_PALAVRAS:
        raise Aviso(f"O texto está comprido: {n} palavras (o máximo é {MAX_PALAVRAS}). Encurte em \"Ler e editar\".")


def acao(raiz, i, qual):
    c = caminho_roteiro(raiz, i)
    r = carregar(c)
    b = r.setdefault("banco", {})
    if qual == "aprovar":
        conferir_tamanho(r)
        b["status"] = "aprovado"
    elif qual == "desaprovar":
        b["status"] = "novo"
    elif qual in ("excluir", "restaurar"):
        b["excluido"] = qual == "excluir"
    else:
        raise Aviso("Ação desconhecida.")
    gravar(c, r)


def traduzir_fixos(r):
    """Etiquetas e avisos que aparecem escritos na tela."""
    fixos = {"DO ROMANCE": "DE LA NOVELA", "DO LIVRO": "DEL LIBRO", "HISTÓRIA ILUSTRATIVA": "HISTORIA ILUSTRATIVA", "COMENTA AQUI": "COMENTA AQUÍ", "LINK NA BIO": "LINK EN LA BIO"}
    for c in r["cenas"]:
        if c.get("etiqueta"):
            c["etiqueta"] = fixos.get(c["etiqueta"], c["etiqueta"])
    if r.get("pill"):
        r["pill"]["texto"] = fixos.get(r["pill"]["texto"], r["pill"]["texto"])


def preparar(raiz, i, idioma):
    """Confere o roteiro aprovado e grava a cópia (no idioma escolhido) que o fazer_video.py usa."""
    if idioma not in SUFIXO:
        raise Aviso("Escolha Português ou Espanhol.")
    r = carregar(caminho_roteiro(raiz, i))
    if r.get("banco", {}).get("status") != "aprovado":
        raise Aviso("Aprove o roteiro antes de gerar a voz ou o vídeo.")
    es = r.pop("es", None)
    if idioma == "es":
        if not es:
            raise Aviso("Ainda falta a versão em espanhol. Toque em \"Pedir versão em espanhol\".")
        r.update(es)
        traduzir_fixos(r)
    conferir_tamanho(r)
    r.pop("banco", None)
    r.pop("motor", None)
    r.pop("voz_heygen", None)
    r["idioma"] = idioma
    destino = os.path.join(raiz, "animacao-3d", "roteiros", f"{i}{SUFIXO[idioma]}.json")
    gravar(destino, r)
    return destino


def mover_video(raiz, arquivo, qual):
    if not (isinstance(arquivo, str) and re.fullmatch(r"[\w-]+\.mp4", arquivo)) or qual not in ("excluir", "restaurar"):
        raise Aviso("Não encontrei esse vídeo.")
    de, para = [os.path.join(raiz, "entregas", p) for p in ("videos", "lixeira")]
    if qual == "restaurar":
        de, para = para, de
    if not os.path.isfile(os.path.join(de, arquivo)):
        raise Aviso("Não encontrei esse vídeo.")
    if os.path.exists(os.path.join(para, arquivo)):
        raise Aviso("Já existe um vídeo com esse nome. Peça ajuda ao Claude.")
    os.makedirs(para, exist_ok=True)
    for nome in (arquivo, arquivo[:-4] + "-legenda.txt"):
        if os.path.isfile(os.path.join(de, nome)):
            os.replace(os.path.join(de, nome), os.path.join(para, nome))


def escolher_voz(raiz, idioma, voz):
    lista = vozes(pasta_motor(raiz)).get(idioma, {}).get("opcoes", [])
    if voz not in [v["id"] for v in lista]:
        raise Aviso("Não encontrei essa voz.")
    c = os.path.join(pasta_motor(raiz), "voz-escolhida.json")
    try:
        atual = carregar(c)
    except (OSError, ValueError):
        atual = {}
    atual[idioma] = voz
    gravar(c, atual)


def explicar(saida):
    s = saida.lower()
    if "voz com problema" in s:
        return "A voz saiu com defeito duas vezes. Mude um pouco a frase em \"Ler e editar\" e tente de novo."
    if "voz não instalada" in s:
        return "A voz ainda não está instalada neste computador. Toque em \"Copiar pedido de ajuda\" e cole no Claude."
    if "longo demais" in s:
        return "O vídeo ficou comprido. Encurte as falas em \"Ler e editar\" e gere de novo."
    if "heygen" in s and re.search(r"auth|login|401|unauthorized", s):
        return "A voz não está conectada. Toque em \"Copiar pedido de ajuda\" e cole no Claude."
    if re.search(r"quota|credit|limit|429|402", s):
        return "A cota de voz grátis deste mês pode ter acabado. Peça ajuda ao Claude."
    return "Não consegui gerar o vídeo. Toque em \"Copiar pedido de ajuda\" e cole no Claude."


def rodar(raiz, trabalho, i, roteiro, so_voz, refazer):
    cmd = [sys.executable, os.path.join(raiz, "animacao-3d", "fazer_video.py"), roteiro, "--sem-pagina"]
    cmd += (["--so-voz"] if so_voz else []) + (["--nova-voz"] if refazer else [])
    try:
        r = subprocess.run(cmd, text=True, capture_output=True, timeout=1500, encoding="utf-8", errors="replace")
        saida, ok = r.stdout + r.stderr, r.returncode == 0
    except (OSError, subprocess.SubprocessError) as e:
        saida, ok = str(e), False
    if ok and so_voz:
        trabalho.update(estado="ok", mensagem="A voz está pronta. Ouça no roteiro antes de gerar o vídeo.", detalhe="")
    elif ok:
        c = caminho_roteiro(raiz, i)
        dados = carregar(c)
        dados.setdefault("banco", {})["mudou"] = False
        gravar(c, dados)
        trabalho.update(estado="ok", mensagem="Vídeo pronto! Está na aba \"Vídeos prontos\".", detalhe="")
    else:
        print(saida[-4000:], file=sys.stderr)
        trabalho.update(estado="erro", mensagem=explicar(saida), detalhe=saida[-1500:])


class Pedido(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def responder(self, status, corpo, tipo="application/json; charset=utf-8", extra=None):
        if not isinstance(corpo, bytes):
            corpo = json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(status)
        for k, v in {"Content-Type": tipo, "Content-Length": str(len(corpo)), "Cache-Control": "no-store", **(extra or {})}.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(corpo)

    def local(self):
        porta = self.server.server_address[1]
        nomes = {f"127.0.0.1:{porta}", f"localhost:{porta}"}
        origem = self.headers.get("Origin")
        return self.headers.get("Host") in nomes and (not origem or urlsplit(origem).netloc in nomes)

    def do_GET(self):
        if not self.local():
            return self.responder(403, {"erro": "recusado"})
        raiz, c = self.server.raiz, unquote(urlsplit(self.path).path)
        if c in ("/", "/ferramentas/painel.html"):
            with open(os.path.join(AQUI, "painel.html"), "rb") as f:
                return self.responder(200, f.read(), "text/html; charset=utf-8")
        if c == "/api/ping":
            return self.responder(200, {"app": APP, "raiz": RAIZ, "versao": self.server.versao})
        if c == "/api/dados":
            lixo = os.path.join(raiz, "entregas", "lixeira")
            return self.responder(200, {"roteiros": listar(raiz), "videos": pagina.coletar(raiz),
                                        "lixeira": sorted(n for n in os.listdir(lixo) if n.endswith(".mp4")) if os.path.isdir(lixo) else [],
                                        "trabalho": dict(self.server.trabalho), "vozes": vozes(pasta_motor(raiz)),
                                        "escolhidas": {l: voz_do_idioma(pasta_motor(raiz), l) for l in vozes(pasta_motor(raiz))}})
        m = re.fullmatch(r"/(?:entregas/)?(menu\.js|MODELOS\.html|COMO-USAR\.html|ASSISTIR\.html)", c)
        if m:
            return self.arquivo(os.path.join(raiz, "entregas", m[1]), "text/javascript; charset=utf-8" if m[1].endswith(".js") else "text/html; charset=utf-8")
        m = re.fullmatch(r"/voz/([a-z0-9-]+)\.wav", c)
        if m:
            return self.arquivo(os.path.join(pasta_motor(raiz), "meus-videos", m[1], "assets", "audio", "voz.wav"), "audio/wav")
        m = re.fullmatch(r"/(videos|lixeira|modelos-previa|animados|modelos|vozes)/([\w-]+\.(mp4|jpg|mp3))", c)
        if m:
            return self.arquivo(os.path.join(raiz, "entregas", m[1], m[2]), {"mp4": "video/mp4", "jpg": "image/jpeg", "mp3": "audio/mpeg"}[m[3]])
        self.responder(404, {"erro": "não encontrado"})

    def arquivo(self, caminho, tipo):
        if not os.path.isfile(caminho):
            return self.responder(404, {"erro": "não encontrado"})
        total = os.path.getsize(caminho)
        ini, fim, status = 0, total - 1, 200
        m = re.fullmatch(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        if m and (m[1] or m[2]):
            if m[1]:
                ini, fim = int(m[1]), min(int(m[2] or fim), fim)
            else:
                ini = max(0, total - int(m[2]))
            if ini > fim:
                return self.responder(416, b"", tipo, {"Content-Range": f"bytes */{total}"})
            status = 206
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(fim - ini + 1))
        if status == 206:
            self.send_header("Content-Range", f"bytes {ini}-{fim}/{total}")
        self.end_headers()
        try:
            with open(caminho, "rb") as f:
                f.seek(ini)
                falta = fim - ini + 1
                while falta > 0:
                    bloco = f.read(min(falta, 1 << 16))
                    if not bloco:
                        break
                    self.wfile.write(bloco)
                    falta -= len(bloco)
        except (BrokenPipeError, ConnectionResetError):
            pass  # o navegador parou de pedir o vídeo

    def do_POST(self):
        # o cabeçalho X-Painel impede que outros sites abertos no navegador mandem comandos
        if not self.local() or self.headers.get("X-Painel") != "1":
            return self.responder(403, {"erro": "recusado"})
        s = self.server
        try:
            tam = int(self.headers.get("Content-Length") or 0)
            if not 0 <= tam <= 100_000:
                raise Aviso("Texto grande demais.")
            d = json.loads(self.rfile.read(tam) or b"{}")
            c = urlsplit(self.path).path
            with s.trava:
                ocupado = s.trabalho.get("estado") == "rodando"
                if c == "/api/salvar" and "video" in d:
                    salvar_video(s.raiz, d.get("id"), d.get("titulo"), d.get("video"), d.get("legenda"), d.get("idioma", "pt"))
                elif c == "/api/salvar":
                    salvar(s.raiz, d.get("id"), d.get("titulo"), d.get("falas"), d.get("legenda"), d.get("idioma", "pt"))
                elif c == "/api/acao":
                    acao(s.raiz, d.get("id"), d.get("acao"))
                elif c == "/api/video":
                    mover_video(s.raiz, d.get("arquivo"), d.get("acao"))
                elif c == "/api/voz":
                    escolher_voz(s.raiz, d.get("idioma"), d.get("voz"))
                elif c == "/api/gerar":
                    if ocupado:
                        raise Aviso("Já estou fazendo outro vídeo. Espere terminar.")
                    i = d.get("id")
                    idioma, so_voz = d.get("idioma", "pt"), bool(d.get("soVoz"))
                    roteiro = preparar(s.raiz, i, idioma)
                    titulo = carregar(roteiro)["titulo"]
                    s.trabalho.clear()
                    s.trabalho.update(estado="rodando", id=i, titulo=titulo, desde=time.time(), mensagem="", soVoz=so_voz)
                    threading.Thread(target=rodar, args=(s.raiz, s.trabalho, i, roteiro, so_voz, bool(d.get("refazer"))), daemon=True).start()
                elif c == "/api/sair":
                    if ocupado:
                        raise Aviso("Estou fazendo um vídeo.")
                    self.responder(200, {"ok": True})  # responde antes de desligar
                    threading.Thread(target=s.shutdown, daemon=True).start()
                    return
                else:
                    return self.responder(404, {"erro": "não encontrado"})
            self.responder(200, {"ok": True})
        except Aviso as e:
            self.responder(400, {"erro": str(e)})
        except (ValueError, AttributeError, OSError) as e:
            print(repr(e), file=sys.stderr)
            self.responder(400, {"erro": "Não consegui fazer isso. Peça ajuda ao Claude."})


def criar_servidor(raiz, porta):
    s = ThreadingHTTPServer(("127.0.0.1", porta), Pedido)
    s.daemon_threads = True
    s.raiz, s.trabalho, s.trava, s.versao = raiz, {}, threading.Lock(), versao()
    return s


def ping(porta):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{porta}/api/ping", timeout=1) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


def desligar(porta):
    """Pede para o painel antigo sair. Devolve True quando ele realmente saiu (False se está ocupado)."""
    try:
        urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{porta}/api/sair", data=b"{}", headers={"X-Painel": "1"}), timeout=3)
    except urllib.error.HTTPError:
        return False
    except OSError:
        pass  # pode ter fechado antes de responder: quem decide é o ping abaixo
    for _ in range(20):
        if not ping(porta):
            return True
        time.sleep(.25)
    return False


def abrir(aba=""):
    porta = livre = None
    for p in PORTAS:
        r = ping(p)
        if r and r.get("app") == APP and r.get("raiz") == RAIZ:
            if r.get("versao") != versao() and desligar(p):  # painel antigo ligado: religa com a versão nova
                livre = p
                break
            porta = p
            break
    if not porta:
        for p in ([livre] if livre else PORTAS):
            if ping(p):
                continue
            opcoes = {"creationflags": 0x00000008 | 0x00000200} if os.name == "nt" else {"start_new_session": True}
            registro = open(os.path.join(AQUI, "painel.log"), "a")
            filho = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--servir", str(p)], stdin=subprocess.DEVNULL, stdout=registro, stderr=registro, **opcoes)
            for _ in range(40):
                time.sleep(.25)
                if ping(p) or filho.poll() is not None:
                    break
            if ping(p):
                porta = p
                break
    if not porta:
        sys.exit("Não consegui ligar o painel. Peça ajuda ao Claude.")
    url = f"http://127.0.0.1:{porta}/{'#' + aba if aba else ''}"
    print(f"PAINEL: {url}")
    if "--sem-navegador" not in sys.argv:
        webbrowser.open(url)


if __name__ == "__main__":
    if "--servir" in sys.argv:
        criar_servidor(RAIZ, int(sys.argv[sys.argv.index("--servir") + 1])).serve_forever()
    else:
        abrir(next((a[6:] for a in sys.argv if a.startswith("--aba=")), ""))
