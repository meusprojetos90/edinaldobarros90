import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagina


class Pagina(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = self.tmp.name
        os.makedirs(os.path.join(self.raiz, "entregas", "videos"))
        os.makedirs(os.path.join(self.raiz, "animacao-3d", "roteiros"))

    def tearDown(self):
        self.tmp.cleanup()

    def video(self, slug, quando, roteiro=None, legenda=None):
        p = os.path.join(self.raiz, "entregas", "videos", slug + ".mp4")
        open(p, "wb").write(b"quebrado")
        os.utime(p, (quando, quando))
        if roteiro:
            json.dump(roteiro, open(os.path.join(self.raiz, "animacao-3d", "roteiros", slug + ".json"), "w", encoding="utf-8"))
        if legenda:
            open(p[:-4] + "-legenda.txt", "w", encoding="utf-8").write(legenda)

    def test_sem_videos(self):
        self.assertEqual(pagina.coletar(self.raiz), [])

    def test_sem_roteiro_sem_legenda_e_mp4_quebrado(self):
        self.video("medo-de-agua", 1000)
        v = pagina.coletar(self.raiz)[0]
        self.assertEqual((v["titulo"], v["legenda"], v["duracao"]), ("Medo de agua", "", None))

    def test_roteiro_invalido_nao_derruba(self):
        self.video("y", 1000)
        open(os.path.join(self.raiz, "animacao-3d", "roteiros", "y.json"), "w").write("{")
        self.assertEqual(pagina.coletar(self.raiz)[0]["titulo"], "Y")

    def test_ordem_series_novas_primeiro_partes_em_ordem(self):
        self.video("velho", 1000)
        self.video("s-parte-2", 3000, {"titulo": "S2", "parte": {"n": 2, "de": 2}})
        self.video("s-parte-1", 2000, {"titulo": "S1", "parte": {"n": 1, "de": 2}})
        self.video("novo", 2500)
        self.assertEqual([v["slug"] for v in pagina.coletar(self.raiz)], ["s-parte-1", "s-parte-2", "novo", "velho"])


if __name__ == "__main__":
    unittest.main()
