from __future__ import annotations

from typing import Iterable, List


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


def mdc(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def _algoritmo_euclides_estendido(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0

    divisor, x1, y1 = _algoritmo_euclides_estendido(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return divisor, x, y


def inverso_modular(valor: int, modulo: int) -> int:
    divisor, x, _ = _algoritmo_euclides_estendido(valor, modulo)
    if divisor != 1:
        raise ValueError("Nao existe inverso modular quando mdc(valor, modulo) != 1.")
    return x % modulo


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


def blocos_para_texto(blocos: Iterable[int]) -> str:
    caracteres = []
    for bloco in blocos:
        if bloco < 0 or bloco > 0x10FFFF:
            raise ValueError("Bloco descriptografado fora do intervalo valido de Unicode.")
        caracteres.append(chr(bloco))
    return "".join(caracteres)


def parsear_blocos_criptografados(texto: str) -> List[int]:
    if not texto.strip():
        raise ValueError("Informe ao menos um bloco criptografado.")

    numeros = []
    for parte in texto.replace(",", " ").split():
        numeros.append(int(parte))
    return numeros


def formatar_lista_numeros(numeros: Iterable[int]) -> str:
    return ", ".join(str(numero) for numero in numeros)
