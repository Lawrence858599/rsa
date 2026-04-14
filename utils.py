from __future__ import annotations

from typing import Iterable, List


# Verifica se um número é primo.
# Útil para validar `p` e `q` no RSA, já que a segurança depende de primos.
# Exemplo: verificar_primo(13) -> True | verificar_primo(12) -> False
def verificar_primo(numero: int) -> bool:
    if numero < 2:
        return False
    if numero == 2:
        return True
    if numero % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 2
    return True


# Calcula o MDC (Máximo Divisor Comum) usando o algoritmo de Euclides.
# Útil para checar coprimalidade (por exemplo, mdc(e, phi) == 1 no RSA).
# Exemplo: mdc(48, 18) -> 6
def mdc(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


# Implementa o algoritmo de Euclides estendido.
# Retorna (mdc, x, y) tal que: a*x + b*y = mdc(a, b).
# Exemplo: para (30, 12), pode retornar (6, 1, -2), pois 30*1 + 12*(-2) = 6.
def _algoritmo_euclides_estendido(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0

    divisor, x1, y1 = _algoritmo_euclides_estendido(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return divisor, x, y


# Calcula o inverso modular de `valor` no módulo `modulo`.
# No RSA, é usado para obter `d`, onde (e * d) % phi == 1.
# Exemplo: inverso_modular(7, 40) -> 23 (pois 7*23 = 161 e 161 % 40 = 1)
def inverso_modular(valor: int, modulo: int) -> int:
    divisor, x, _ = _algoritmo_euclides_estendido(valor, modulo)
    if divisor != 1:
        raise ValueError("Nao existe inverso modular quando mdc(valor, modulo) != 1.")
    return x % modulo


# Converte texto em lista de blocos numéricos (Unicode) para criptografia.
# Cada caractere vira um inteiro via `ord()`, validando se cada bloco é menor que `n`.
# Exemplo: texto_para_blocos("Oi", 300) -> [79, 105]
def texto_para_blocos(texto: str, n: int) -> List[int]:
    if not texto:
        raise ValueError("A mensagem nao pode ser vazia.")

    blocos = [ord(caractere) for caractere in texto]
    for bloco in blocos:
        if bloco >= n:
            raise ValueError(
                "Cada caractere precisa ter codigo numerico menor que n. "
                "Use um modulo maior ou uma mensagem com caracteres mais simples."
            )
    return blocos


# Converte blocos numéricos descriptografados de volta para texto.
# Cada número vira caractere com `chr()`, validando faixa Unicode.
# Exemplo: blocos_para_texto([79, 105]) -> "Oi"
def blocos_para_texto(blocos: Iterable[int]) -> str:
    caracteres = []
    for bloco in blocos:
        if bloco < 0 or bloco > 0x10FFFF:
            raise ValueError("Bloco descriptografado fora do intervalo valido de Unicode.")
        caracteres.append(chr(bloco))
    return "".join(caracteres)


# Interpreta uma string de blocos criptografados e devolve lista de inteiros.
# Aceita separadores por vírgula e/ou espaço.
# Exemplo: parsear_blocos_criptografados("123, 456 789") -> [123, 456, 789]
def parsear_blocos_criptografados(texto: str) -> List[int]:
    if not texto.strip():
        raise ValueError("Informe ao menos um bloco criptografado.")

    numeros = []
    for parte in texto.replace(",", " ").split():
        numeros.append(int(parte))
    return numeros


# Formata uma sequência de números em string amigável para exibição/salvamento.
# Exemplo: formatar_lista_numeros([123, 456, 789]) -> "123, 456, 789"
def formatar_lista_numeros(numeros: Iterable[int]) -> str:
    return ", ".join(str(numero) for numero in numeros)
