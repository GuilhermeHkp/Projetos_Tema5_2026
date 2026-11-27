import unittest

from services.descricao_padrao import descricao_padrao, descricao_por_nome


class DescricaoPadraoTests(unittest.TestCase):
    def test_chave_phillips(self):
        self.assertEqual(descricao_padrao("chave_phillips_19cm", "ferramenta"),
                         "tamanho=grande, formato=alongado, ponta em cruz")

    def test_chave_fenda(self):
        self.assertEqual(descricao_padrao("chave_fenda_15cm", "ferramenta"),
                         "tamanho=grande, formato=alongado, ponta chata")

    def test_chave_inglesa(self):
        self.assertEqual(descricao_padrao("chave_inglesa_15cm", "ferramenta"),
                         "tamanho=grande, formato=alongado, com mandíbula ajustável")

    def test_prego(self):
        self.assertEqual(descricao_padrao("prego_3cm", "fixador"),
                         "tamanho=médio, formato=cilíndrico, com ponta e cabeça")

    def test_parafusos_por_tamanho(self):
        self.assertEqual(descricao_padrao("parafuso_1_5cm"), "tamanho=pequeno, formato=cilíndrico, com rosca")
        self.assertEqual(descricao_padrao("parafuso_3_5cm"), "tamanho=médio, formato=cilíndrico, com rosca")
        self.assertEqual(descricao_padrao("parafuso_6cm"), "tamanho=grande, formato=cilíndrico, com rosca")

    def test_porca(self):
        self.assertEqual(descricao_padrao("porca_1cm", "fixador"),
                         "tamanho=pequeno, formato=sextavado")

    def test_sem_cor_score_nem_medida_de_imagem(self):
        for raw in ["chave_inglesa_15cm", "porca_1cm", "prego_3cm", "parafuso_3_5cm"]:
            d = descricao_padrao(raw)
            for proibido in ("cor", "score", "comprimento", "tipo="):
                self.assertNotIn(proibido, d)

    def test_classe_desconhecida_fica_vazia(self):
        self.assertEqual(descricao_padrao("Caneta", "escrita"), "")

    def test_por_nome(self):
        self.assertEqual(descricao_por_nome("Chave Phillips 21cm"),
                         "tamanho=grande, formato=alongado, ponta em cruz")
        self.assertEqual(descricao_por_nome("Chave Phillips"),
                         "formato=alongado, ponta em cruz")
        self.assertEqual(descricao_por_nome("Caneta"), "")


class NomesPhillipsTests(unittest.TestCase):
    def test_duas_chaves_phillips_tem_nomes_diferentes(self):
        import re
        src = open("services/ml_service.py", encoding="utf-8").read()
        nomes = dict(re.findall(r'"(chave_phillips_\d+cm)": \("([^"]+)"', src))
        self.assertEqual(nomes, {"chave_phillips_19cm": "Chave Phillips 19cm",
                                 "chave_phillips_21cm": "Chave Phillips 21cm"})


if __name__ == "__main__":
    unittest.main()
