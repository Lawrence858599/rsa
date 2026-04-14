from __future__ import annotations

from rsa_core import ChavePrivada, ChavePublica, ParDeChavesRSA, criptografar, demonstrar_exemplo_completo, descriptografar, gerar_chaves
from utils import formatar_lista_numeros, parsear_blocos_criptografados


def exibir_menu() -> None:
    print("\n=== RSA Didatico ===")
    print("1 - Gerar chaves RSA")
    print("2 - Criptografar mensagem")
    print("3 - Descriptografar mensagem")
    print('4 - Demonstrar exemplo completo com "ab"')
    print("5 - Sair")


def ler_inteiro_ou_vazio(rotulo: str) -> int | None:
    texto = input(rotulo).strip()
    if not texto:
        return None
    return int(texto)


def solicitar_geracao_de_chaves() -> ParDeChavesRSA:
    print("\nGeracao didatica de chaves.")
    print("Pressione Enter para usar o exemplo padrao: p=17, q=23, e=3.")
    print("Se quiser, informe p e q manualmente. e e opcional.")

    p = ler_inteiro_ou_vazio("p: ")
    q = ler_inteiro_ou_vazio("q: ")
    e = ler_inteiro_ou_vazio("e: ")

    if (p is None) != (q is None):
        raise ValueError("Informe p e q juntos, ou deixe ambos vazios.")

    if p is None and q is None:
        return gerar_chaves()
    return gerar_chaves(p=p, q=q, e=e)


def mostrar_chaves(par_de_chaves: ParDeChavesRSA) -> None:
    print("\nValores calculados:")
    print(f"p = {par_de_chaves.p}")
    print(f"q = {par_de_chaves.q}")
    print(f"n = p * q = {par_de_chaves.n}")
    print(f"phi(n) = (p - 1) * (q - 1) = {par_de_chaves.phi}")
    print(f"e = {par_de_chaves.e}")
    print(f"d = {par_de_chaves.d}")
    print(f"Chave publica: (e={par_de_chaves.e}, n={par_de_chaves.n})")
    print(f"Chave privada: (d={par_de_chaves.d}, n={par_de_chaves.n})")


def garantir_chaves_atuais(par_de_chaves: ParDeChavesRSA | None) -> ParDeChavesRSA:
    if par_de_chaves is None:
        print("\nNenhuma chave gerada ainda. Usando o conjunto padrao didatico.")
        par_de_chaves = gerar_chaves()
        mostrar_chaves(par_de_chaves)
    return par_de_chaves


def opcao_criptografar(chave_publica: ChavePublica) -> None:
    mensagem = input("\nMensagem para criptografar: ").strip()
    blocos_criptografados = criptografar(mensagem, chave_publica)
    print(f"Mensagem original: {mensagem}")
    print(f"Representacao numerica: {formatar_lista_numeros(ord(caractere) for caractere in mensagem)}")
    print(f"Mensagem criptografada: {formatar_lista_numeros(blocos_criptografados)}")


def opcao_descriptografar(chave_privada: ChavePrivada) -> None:
    texto = input("\nInforme os blocos criptografados separados por virgula ou espaco: ")
    blocos_criptografados = parsear_blocos_criptografados(texto)
    mensagem = descriptografar(blocos_criptografados, chave_privada)
    print(f"Blocos criptografados: {formatar_lista_numeros(blocos_criptografados)}")
    print(f"Mensagem descriptografada: {mensagem}")


def executar_demonstracao() -> None:
    exemplo = demonstrar_exemplo_completo()

    print("\n=== Demonstracao completa com 'ab' ===")
    print("Implementacao educacional: nao use este RSA em producao.")
    print(f"Escolha de p e q: p={exemplo['p']}, q={exemplo['q']}")
    print(f"Calculo de n = p * q = {exemplo['n']}")
    print(f"Calculo de phi(n) = (p - 1) * (q - 1) = {exemplo['phi']}")
    print(f"Escolha de e = {exemplo['e']}")
    print(f"Calculo de d = inverso modular de e em phi(n) = {exemplo['d']}")
    print(
        "Chave publica = "
        f"(e={exemplo['chave_publica'].e}, n={exemplo['chave_publica'].n})"
    )
    print(
        "Chave privada = "
        f"(d={exemplo['chave_privada'].d}, n={exemplo['chave_privada'].n})"
    )
    print(f"Mensagem original: {exemplo['mensagem_original']}")
    print(f"Representacao numerica: {formatar_lista_numeros(exemplo['blocos_originais'])}")
    print(f"Mensagem criptografada: {formatar_lista_numeros(exemplo['blocos_criptografados'])}")
    print(f"Mensagem descriptografada: {exemplo['mensagem_recuperada']}")
    print(
        "Observacao: como o modulo n e pequeno, cada caractere e tratado como um bloco "
        "separado e precisa ter valor numerico menor que n."
    )


def main() -> None:
    par_de_chaves: ParDeChavesRSA | None = None

    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        try:
            if opcao == "1":
                par_de_chaves = solicitar_geracao_de_chaves()
                mostrar_chaves(par_de_chaves)
            elif opcao == "2":
                par_de_chaves = garantir_chaves_atuais(par_de_chaves)
                opcao_criptografar(par_de_chaves.chave_publica)
            elif opcao == "3":
                par_de_chaves = garantir_chaves_atuais(par_de_chaves)
                opcao_descriptografar(par_de_chaves.chave_privada)
            elif opcao == "4":
                executar_demonstracao()
            elif opcao == "5":
                print("Encerrando.")
                break
            else:
                print("Opcao invalida. Escolha um numero de 1 a 5.")
        except ValueError as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
