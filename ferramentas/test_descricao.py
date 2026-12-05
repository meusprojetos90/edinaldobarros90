import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import descricao

R = {"titulo": "T", "falas": ["Um dois.", "Três.", "Quatro.", "Fim. Link na bio."],
     "cenas": [{"cena": "janela_pergunta", "fala": 1, "opcoes": {"prot": "mulher"}, "etiqueta": "DO ROMANCE"},
               {"cena": "medieval", "fala": 3, "opcoes": {"prot": "mulher"}}],
     "pill": {"texto": "LINK NA BIO", "fala": 4}, "destaques": ["dois"], "historia": "Era uma vez.",
     "banco": {"capitulo": 5}}


class Descricao(unittest.TestCase):
    def test_descreve_o_video_inteiro(self):
        t = descricao.descrever(R, "Murilo (homem)", "pt")
        for trecho in ("TIPO DE VÍDEO", "1080×1920", "VOZ: Murilo (homem)", "Português (Brasil)", "capítulo 5", "Era uma vez.",
                       "CENA 1", "CENA 2", "Marina", "DO ROMANCE", "FALA 4: Fim. Link na bio.", "LINK NA BIO", "dois", descricao.MUDAR):
            self.assertIn(trecho, t)
        self.assertLess(t.index("FALA 2:"), t.index("CENA 2"))

    def test_le_de_volta_as_falas_e_o_pedido(self):
        t = descricao.descrever(R, "M", "pt")
        self.assertEqual(descricao.ler(t, t), (R["falas"], ""))
        novo = t.replace("FALA 2: Três.", "FALA 2:  Três vezes. ") + "\nquero voz de mulher\ne mais praia"
        self.assertEqual(descricao.ler(novo, t), (["Um dois.", "Três vezes.", "Quatro.", "Fim. Link na bio."], "quero voz de mulher\ne mais praia"))

    def test_pedido_salvo_volta_no_texto(self):
        t = descricao.descrever({**R, "pedido": "trocar a praia"}, "M", "pt")
        self.assertEqual(descricao.ler(t, t)[1], "trocar a praia")

    def test_nao_perde_mudanca_escrita_no_lugar_errado(self):
        t = descricao.descrever(R, "M", "pt")
        for ruim in (t.replace("VOZ: M", "VOZ: mulher"), t.replace("FALA 3: Quatro.\n", ""), t.replace(descricao.MUDAR, "")):
            with self.assertRaises(ValueError):
                descricao.ler(ruim, t)


if __name__ == "__main__":
    unittest.main()
