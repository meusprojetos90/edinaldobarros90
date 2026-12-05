import http.server, json, os, re, shutil, subprocess, sys, tempfile, threading, unittest, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import painel

RAIZ = os.path.dirname(AQUI)


def roteiro(**banco):
    return {"titulo": "T", "falas": ["um dois", "tres", "quatro", "cinco?"], "cenas": [{"cena": "pergunta", "fala": 1}],
            "legenda_post": "L", "banco": {"capitulo": 1, "status": "novo", "excluido": False, "mudou": False, **banco}}


VOZES = {l: {"nome": l, "opcoes": [{"id": l + "1", "nome": "a", "previa": ""}, {"id": l + "2", "nome": "b", "previa": ""}]} for l in ("pt", "es")}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = self.tmp.name
        for p in ("animacao-3d/banco", "animacao-3d/roteiros", "entregas/videos"):
            os.makedirs(os.path.join(self.raiz, p))
        self.gravar("a-1", roteiro())
        json.dump(VOZES, open(os.path.join(self.raiz, "animacao-3d/vozes.json"), "w"))

    def tearDown(self):
        self.tmp.cleanup()

    def gravar(self, i, r):
        json.dump(r, open(os.path.join(self.raiz, "animacao-3d/banco", i + ".json"), "w"))

    def ler(self, i="a-1"):
        return painel.listar(self.raiz)[0]


class Roteiros(Base):
    def test_salvar_marca_que_mudou(self):
        painel.salvar(self.raiz, "a-1", "Novo", ["a", "b", "c", "d"], "leg")
        r = self.ler()
        self.assertEqual((r["titulo"], r["falas"], r["legenda"], r["mudou"]), ("Novo", ["a", "b", "c", "d"], "leg", True))

    def test_salvar_recusa_fala_vazia_ou_quantidade_diferente(self):
        for falas in (["a", "", "c", "d"], ["a", "b"]):
            with self.assertRaises(painel.Aviso):
                painel.salvar(self.raiz, "a-1", "x", falas, "")

    def test_longo_salva_mas_nao_aprova_nem_gera(self):
        painel.salvar(self.raiz, "a-1", "x", ["p " * 60, "b", "c", "d"], "")
        with self.assertRaises(painel.Aviso):
            painel.acao(self.raiz, "a-1", "aprovar")
        with self.assertRaises(painel.Aviso):
            painel.preparar(self.raiz, "a-1", "pt")

    def test_aprovar_excluir_restaurar(self):
        for a, campo, valor in (("aprovar", "status", "aprovado"), ("excluir", "excluido", True), ("restaurar", "excluido", False)):
            painel.acao(self.raiz, "a-1", a)
            self.assertEqual(self.ler()[campo], valor)

    def test_id_malicioso(self):
        for i in ("../x", "a/b", "", "nao-existe"):
            with self.assertRaises(painel.Aviso):
                painel.acao(self.raiz, i, "aprovar")

    def test_gerar_exige_aprovacao_e_escreve_roteiro_sem_campo_banco(self):
        with self.assertRaises(painel.Aviso):
            painel.preparar(self.raiz, "a-1", "pt")
        painel.acao(self.raiz, "a-1", "aprovar")
        r = json.load(open(painel.preparar(self.raiz, "a-1", "pt")))
        self.assertNotIn("banco", r)
        self.assertEqual(r["idioma"], "pt")

    def test_espanhol_precisa_de_versao_e_traduz_a_tela(self):
        painel.acao(self.raiz, "a-1", "aprovar")
        with self.assertRaises(painel.Aviso):
            painel.preparar(self.raiz, "a-1", "es")
        r = roteiro(status="aprovado")
        r["cenas"][0]["etiqueta"] = "DO ROMANCE"
        r["es"] = {"titulo": "Hola", "falas": ["uno", "dos", "tres", "cuatro"], "legenda_post": "l"}
        self.gravar("a-1", r)
        destino = painel.preparar(self.raiz, "a-1", "es")
        self.assertTrue(destino.endswith("a-1-es.json"))
        s = json.load(open(destino))
        self.assertEqual((s["idioma"], s["titulo"], s["cenas"][0]["etiqueta"]), ("es", "Hola", "DE LA NOVELA"))
        self.assertNotIn("es", s)
        painel.salvar(self.raiz, "a-1", "Chau", ["a", "b", "c", "d"], "", "es")
        self.assertEqual((self.ler()["titulo"], self.ler()["es"]["titulo"]), ("T", "Chau"))

    def test_video_vai_para_lixeira_e_volta(self):
        open(os.path.join(self.raiz, "entregas/videos/v.mp4"), "wb").write(b"x")
        painel.mover_video(self.raiz, "v.mp4", "excluir")
        self.assertTrue(os.path.exists(os.path.join(self.raiz, "entregas/lixeira/v.mp4")))
        painel.mover_video(self.raiz, "v.mp4", "restaurar")
        self.assertTrue(os.path.exists(os.path.join(self.raiz, "entregas/videos/v.mp4")))
        with self.assertRaises(painel.Aviso):
            painel.mover_video(self.raiz, "../v.mp4", "excluir")

    def test_escolher_voz(self):
        self.assertEqual(painel.voz_do_idioma(os.path.join(self.raiz, "animacao-3d"), "pt"), "pt1")
        painel.escolher_voz(self.raiz, "pt", "pt2")
        self.assertEqual(painel.voz_do_idioma(os.path.join(self.raiz, "animacao-3d"), "pt"), "pt2")
        with self.assertRaises(painel.Aviso):
            painel.escolher_voz(self.raiz, "pt", "es1")

    def test_mensagens_de_erro_simples(self):
        self.assertIn("comprido", painel.explicar("VÍDEO LONGO DEMAIS: 31 s"))
        self.assertIn("Claude", painel.explicar("qualquer coisa"))


class Servidor(Base):
    def setUp(self):
        super().setUp()
        open(os.path.join(self.raiz, "entregas/videos/v.mp4"), "wb").write(b"0123456789")
        self.s = painel.criar_servidor(self.raiz, 0)
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.s.server_address[1]}"

    def tearDown(self):
        self.s.shutdown()
        self.s.server_close()
        super().tearDown()

    def pede(self, caminho, cab=None, dados=None):
        req = urllib.request.Request(self.base + caminho, headers=cab or {}, data=None if dados is None else json.dumps(dados).encode())
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def test_pedido_de_fora_e_recusado(self):
        corpo = {"id": "a-1", "acao": "excluir"}
        self.assertEqual(self.pede("/api/acao", dados=corpo)[0], 403)
        self.assertEqual(self.pede("/api/acao", {"X-Painel": "1", "Origin": "http://mau.example"}, corpo)[0], 403)
        self.assertEqual(self.pede("/api/dados", {"Host": "mau.example"})[0], 403)
        self.assertEqual(self.pede("/api/acao", {"X-Painel": "1"}, corpo)[0], 200)

    def test_arquivos(self):
        self.assertEqual(self.pede("/videos/v.mp4", {"Range": "bytes=2-4"}), (206, b"234"))
        self.assertEqual(self.pede("/videos/v.mp4", {"Range": "bytes=-3"}), (206, b"789"))
        for c in ("/videos/../../animacao-3d/banco/a-1.json", "/videos/%2e%2e%2fx.mp4", "/etc/passwd"):
            self.assertEqual(self.pede(c)[0], 404, c)

    def test_paginas_do_menu(self):
        open(os.path.join(self.raiz, "entregas/MODELOS.html"), "w").write("oi")
        self.assertEqual(self.pede("/MODELOS.html"), (200, b"oi"))
        self.assertEqual(self.pede("/INSTALAR.html")[0], 404)
        self.assertEqual(self.pede("/ferramentas/painel.html")[0], 200)

    def test_so_um_video_por_vez(self):
        painel.acao(self.raiz, "a-1", "aprovar")
        self.s.trabalho.update(estado="rodando")
        st, corpo = self.pede("/api/gerar", {"X-Painel": "1"}, {"id": "a-1"})
        self.assertEqual(st, 400)
        self.assertIn("outro vídeo", json.loads(corpo)["erro"])


class Menu(unittest.TestCase):
    def test_menu_entra_depois_do_body(self):
        for c in ("ferramentas/painel.html", "entregas/MODELOS.html", "entregas/COMO-USAR.html", "entregas/ASSISTIR.html"):
            s = open(os.path.join(RAIZ, c), encoding="utf-8").read()
            self.assertIn("menu.js", s, c)
            self.assertTrue(0 <= s.find("<body") < s.find("menu.js"), c)


class Chamada(unittest.TestCase):
    def test_link_na_bio_em_espanhol(self):
        r = {"pill": {"texto": "LINK NA BIO", "fala": 5}, "cenas": []}
        painel.traduzir_fixos(r)
        self.assertEqual(r["pill"]["texto"], "LINK EN LA BIO")


class VozesEModelos(unittest.TestCase):
    def test_tudo_numa_pagina_so(self):
        ler = lambda c: open(os.path.join(RAIZ, c), encoding="utf-8").read()
        pagina, painel_ = ler("entregas/MODELOS.html"), ler("ferramentas/painel.html")
        for trecho in ('id="vozes"', 'id="modelos"', "/api/voz", "modelos-previa/a.mp4", "modelos/m5-lista-top3.mp4"):
            self.assertIn(trecho, pagina)
        self.assertNotIn("vozes/wade.mp3", pagina)
        self.assertNotIn('["voz","Escolher a voz"]', painel_)
        self.assertNotIn('["modelos","Modelos"]', painel_)
        self.assertIn("MODELOS.html#", painel_)


class CampoVideo(unittest.TestCase):
    def setUp(self):
        self.raiz = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.raiz, "animacao-3d/banco"))
        json.dump(VOZES, open(os.path.join(self.raiz, "animacao-3d/vozes.json"), "w"))
        self.c = os.path.join(self.raiz, "animacao-3d/banco/a-1.json")
        json.dump(roteiro(), open(self.c, "w"))

    def tearDown(self):
        shutil.rmtree(self.raiz)

    def test_lista_traz_o_video_descrito(self):
        r = painel.listar(self.raiz)[0]
        self.assertIn("VOZ: a", r["video"]["pt"])
        self.assertIn("FALA 1: um dois", r["video"]["pt"])
        for trecho in ("animacao-3d/banco/a-1.json", "pergunta", "pt1"):
            self.assertIn(trecho, r["tecnico"]["pt"])
        self.assertIsNone(r["video"]["es"])

    def test_salvar_pelo_campo_video(self):
        v = painel.listar(self.raiz)[0]["video"]["pt"].replace("FALA 2: tres", "FALA 2: tres mais") + "\nmais praia"
        painel.salvar_video(self.raiz, "a-1", "T", v, "L", "pt")
        r = json.load(open(self.c))
        self.assertEqual((r["falas"][1], r["pedido"]), ("tres mais", "mais praia"))
        with self.assertRaises(painel.Aviso):
            painel.salvar_video(self.raiz, "a-1", "T", "apaguei tudo", "L", "pt")


class Religar(unittest.TestCase):
    def servidor(self, responde):
        class H(http.server.BaseHTTPRequestHandler):
            def log_message(s, *a): pass
            def do_POST(s):
                if responde:
                    s.send_response(responde); s.end_headers()
                if responde != 400:
                    threading.Thread(target=lambda: (s.server.shutdown(), s.server.server_close())).start()
                s.close_connection = True
            def do_GET(s):
                s.send_response(200); s.end_headers(); s.wfile.write(b"{}")
        srv = http.server.HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(lambda: (srv.shutdown(), srv.server_close()))
        return srv.server_address[1]

    def test_antigo_que_some_sem_responder_conta_como_desligado(self):
        self.assertTrue(painel.desligar(self.servidor(None)))

    def test_antigo_que_responde_e_sai(self):
        self.assertTrue(painel.desligar(self.servidor(200)))

    def test_ocupado_continua_ligado(self):
        self.assertFalse(painel.desligar(self.servidor(400)))


class Scripts(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "sem node")
    def test_paginas_sem_erro_de_escrita(self):
        for c in ("ferramentas/painel.html", "entregas/MODELOS.html"):
            for js in re.findall(r"<script>(.*?)</script>", open(os.path.join(RAIZ, c), encoding="utf-8").read(), re.S):
                r = subprocess.run(["node", "--check", "-"], input=js, capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, c + "\n" + r.stderr)


class Banco(unittest.TestCase):
    def test_roteiros_do_livro_sao_validos(self):
        cenas = open(os.path.join(RAIZ, "animacao-3d/motor/cenas-marca.js"), encoding="utf-8").read()
        todos = painel.listar(RAIZ)
        self.assertGreaterEqual(len(todos), 80)
        self.assertEqual(len({r["titulo"] for r in todos}), len(todos))
        for r in todos:
            i = r["id"]
            self.assertRegex(i, r"^[a-z0-9-]+$")
            self.assertTrue(4 <= len(r["falas"]) <= 6, i)
            self.assertLessEqual(r["palavras"], 52, i)
            n = [c["fala"] for c in r["cenas"]]
            self.assertTrue(3 <= len(n) <= 5 and n[0] == 1 and n == sorted(set(n)) and n[-1] <= len(r["falas"]), i)
            for c in r["cenas"]:
                self.assertIn(f"export function {c['cena']}(", cenas, i)
            self.assertTrue(r["falas"][-1].endswith("Link na bio."), i)
            self.assertNotRegex(" ".join(r["falas"] + [r["legenda"]]).lower(), r"\*|cura garantida", i)


if __name__ == "__main__":
    unittest.main()
