import unittest
from Modelos import SistemaAcademico


class TestSistemaAcademico(unittest.TestCase):
    def setUp(self) -> None:
        self.sistema = SistemaAcademico()
        self.sistema.cadastrarEstudante("001", "Ana Silva")

    def test_calculo_media_e_situacao(self) -> None:
        self.sistema.registrarNota(8.0, "001")
        self.sistema.registrarNota(6.0, "001")
        aluno = self.sistema.buscar_por_matricula("001")
        self.assertEqual(aluno.calcularMedia(), 7.0)
        self.assertEqual(aluno.situacao(), "Aprovado")

    def test_sem_notas(self) -> None:
        aluno = self.sistema.buscar_por_matricula("001")
        self.assertEqual(aluno.calcularMedia(), 0)
        self.assertEqual(aluno.situacao(), "Sem notas")

    def test_nota_invalida(self) -> None:
        with self.assertRaises(ValueError):
            self.sistema.registrarNota(11.0, "001")

    def test_matricula_duplicada(self) -> None:
        with self.assertRaises(ValueError):
            self.sistema.cadastrarEstudante("001", "Carlos")

    def test_busca_inexistente(self) -> None:
        with self.assertRaises(LookupError):
            self.sistema.buscar_por_matricula("999")


if __name__ == "__main__":
    unittest.main()