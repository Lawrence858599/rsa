import unittest

from bruteforce_rsa import fatorar_n_paralelo, recuperar_chave_privada, validar_parametros_publicos
from rsa_core import ChavePrivada, descriptografar, criptografar, gerar_chaves


class TestBruteforceRSADidatico(unittest.TestCase):
    def test_fatoracao_paralela_de_n(self) -> None:
        p, q = fatorar_n_paralelo(391, workers=2)
        self.assertEqual((p, q), (17, 23))

    def test_recuperacao_de_d_a_partir_da_chave_publica(self) -> None:
        p, q, d = recuperar_chave_privada(n=391, e=3, workers=2)
        self.assertEqual((p, q), (17, 23))
        self.assertEqual(d, 235)

    def test_quebra_recupera_mensagem_original(self) -> None:
        par = gerar_chaves(p=17, q=23, e=3)
        blocos = criptografar("ab", par.chave_publica)

        _, _, d = recuperar_chave_privada(n=par.n, e=par.e, workers=2)
        mensagem = descriptografar(blocos, ChavePrivada(d=d, n=par.n))

        self.assertEqual(mensagem, "ab")

    def test_validacao_detecta_n_primo(self) -> None:
        with self.assertRaisesRegex(ValueError, "n informado parece primo"):
            validar_parametros_publicos(n=17, e=3)

    def test_validacao_detecta_parametros_invertidos(self) -> None:
        with self.assertRaisesRegex(ValueError, "provavelmente inverteu os parametros"):
            validar_parametros_publicos(n=17, e=3233)


if __name__ == "__main__":
    unittest.main()
