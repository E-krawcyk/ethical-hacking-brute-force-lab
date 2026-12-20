import unittest
from analisar_eventos import analisar


def evento(conta, resultado="FALHA", origem="192.0.2.1", servico="SMB"):
    return {"conta": conta, "resultado": resultado, "origem": origem, "servico": servico}


class TestAnalisador(unittest.TestCase):
    def test_concentradas(self):
        self.assertEqual(analisar([evento("lab")] * 5)[0]["classificacao"], "Falhas concentradas")

    def test_distribuidas(self):
        eventos = [evento(f"lab_{i}") for i in range(4)]
        self.assertEqual(analisar(eventos)[0]["classificacao"], "Falhas distribuidas")

    def test_sucesso_nao_e_falha(self):
        resultado = analisar([evento("lab", "SUCESSO")])[0]
        self.assertEqual(resultado["falhas"], 0)
        self.assertEqual(resultado["classificacao"], "Sem alerta")

    def test_origens_separadas(self):
        eventos = [evento("lab", origem=f"192.0.2.{i}") for i in range(1, 5)]
        self.assertTrue(all(x["classificacao"] == "Sem alerta" for x in analisar(eventos)))

    def test_servicos_separados(self):
        eventos = [evento("lab", servico="FTP")] * 3 + [evento("lab", servico="SMB")] * 3
        self.assertTrue(all(x["classificacao"] == "Sem alerta" for x in analisar(eventos)))

    def test_vazio(self):
        self.assertEqual(analisar([]), [])


if __name__ == "__main__":
    unittest.main()
