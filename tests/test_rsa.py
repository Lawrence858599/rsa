import unittest

from rsa_core import criptografar, demonstrar_exemplo_completo, descriptografar, gerar_chaves


class TestRSADidatico(unittest.TestCase):
    def setUp(self) -> None:
        self.par_de_chaves = gerar_chaves(p=17, q=23, e=3)

    def test_geracao_de_chaves(self) -> None:
        self.assertEqual(self.par_de_chaves.n, 391)
        self.assertEqual(self.par_de_chaves.phi, 352)
        self.assertEqual((self.par_de_chaves.e * self.par_de_chaves.d) % self.par_de_chaves.phi, 1)

    def test_criptografia_de_ab(self) -> None:
        blocos_criptografados = criptografar("ab", self.par_de_chaves.chave_publica)
        self.assertEqual(blocos_criptografados, [79, 55])

    def test_descriptografia_retorna_mensagem_original(self) -> None:
        blocos_criptografados = criptografar("ab", self.par_de_chaves.chave_publica)
        mensagem = descriptografar(blocos_criptografados, self.par_de_chaves.chave_privada)
        self.assertEqual(mensagem, "ab")

    def test_demonstracao_completa(self) -> None:
        demonstracao = demonstrar_exemplo_completo()
        self.assertEqual(demonstracao["mensagem_original"], "ab")
        self.assertEqual(demonstracao["mensagem_recuperada"], "ab")


if __name__ == "__main__":
    unittest.main()
