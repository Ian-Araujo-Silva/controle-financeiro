import tempfile
import unittest
from pathlib import Path

from financas import Carteira


class TestCarteira(unittest.TestCase):
    def setUp(self):
        self.c = Carteira()
        self.c.adicionar("Salário", 2000, "trabalho", "2026-11-05")
        self.c.adicionar("Aluguel", -800, "casa", "2026-11-10")
        self.c.adicionar("Mercado", -350.5, "comida", "2026-11-12")
        self.c.adicionar("Lanche", -25, "comida", "2026-12-01")

    def test_saldo_total(self):
        self.assertEqual(self.c.saldo(), 824.5)

    def test_saldo_do_mes(self):
        self.assertEqual(self.c.saldo("2026-11"), 849.5)
        self.assertEqual(self.c.saldo("2026-12"), -25)

    def test_resumo_ordena_do_maior_gasto(self):
        self.assertEqual(list(self.c.resumo_gastos().items()), [("casa", 800), ("comida", 375.5)])

    def test_entradas_nao_entram_no_resumo(self):
        self.assertNotIn("trabalho", self.c.resumo_gastos())

    def test_validacoes(self):
        with self.assertRaises(ValueError):
            self.c.adicionar("", 10)
        with self.assertRaises(ValueError):
            self.c.adicionar("Nada", 0)
        with self.assertRaises(ValueError):
            self.c.adicionar("Data errada", 10, data="05/11/2026")
        with self.assertRaises(IndexError):
            self.c.remover(99)

    def test_salvar_e_carregar(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "dados.json"
            c1 = Carteira(arquivo)
            c1.adicionar("Café", -7.9, "comida", "2026-12-02")
            c1.salvar()
            c2 = Carteira(arquivo)
            self.assertEqual(len(c2.transacoes), 1)
            self.assertEqual(c2.transacoes[0].descricao, "Café")
            self.assertEqual(c2.saldo(), -7.9)


if __name__ == "__main__":
    unittest.main()
