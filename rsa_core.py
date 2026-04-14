from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from utils import blocos_para_texto, inverso_modular, mdc, texto_para_blocos, verificar_primo


@dataclass(frozen=True)
class ChavePublica:
    e: int
    n: int


@dataclass(frozen=True)
class ChavePrivada:
    d: int
    n: int


@dataclass(frozen=True)
class ParDeChavesRSA:
    p: int
    q: int
    n: int
    phi: int
    e: int
    d: int

    # Retorna a chave pública (e, n) pronta para uso na criptografia.
    # Exemplo: par.chave_publica -> ChavePublica(e=3, n=391)
    @property
    def chave_publica(self) -> ChavePublica:
        return ChavePublica(e=self.e, n=self.n)

    # Retorna a chave privada (d, n) pronta para uso na descriptografia.
    # Exemplo: par.chave_privada -> ChavePrivada(d=235, n=391)
    @property
    def chave_privada(self) -> ChavePrivada:
        return ChavePrivada(d=self.d, n=self.n)


# Gera o par de chaves RSA a partir de `p`, `q` e opcionalmente `e`.
# Valida primalidade, calcula `n`, `phi` e encontra `d` como inverso modular de `e` em `phi`.
# Exemplo: gerar_chaves(17, 23, 3) -> ParDeChavesRSA(..., n=391, phi=352, e=3, d=235)
def gerar_chaves(p: int = 17, q: int = 23, e: int | None = 3) -> ParDeChavesRSA:
    if not verificar_primo(p) or not verificar_primo(q):
        raise ValueError("p e q precisam ser numeros primos.")
    if p == q:
        raise ValueError("p e q precisam ser primos diferentes.")

    n = p * q
    phi = (p - 1) * (q - 1)

    if e is None:
        e = _escolher_e(phi)

    if e <= 1 or e >= phi:
        raise ValueError("e precisa estar entre 1 e phi(n).")
    if mdc(e, phi) != 1:
        raise ValueError("e precisa ser coprimo com phi(n).")

    d = inverso_modular(e, phi)
    return ParDeChavesRSA(p=p, q=q, n=n, phi=phi, e=e, d=d)


# Criptografa uma mensagem texto usando a chave pública.
# Converte texto em blocos numéricos e aplica RSA: c = m^e mod n.
# Exemplo: criptografar("ab", ChavePublica(e=3, n=391)) -> [74, 388]
def criptografar(mensagem: str, chave_publica: ChavePublica) -> list[int]:
    blocos = texto_para_blocos(mensagem, chave_publica.n)
    return [pow(bloco, chave_publica.e, chave_publica.n) for bloco in blocos]


# Descriptografa blocos criptografados usando a chave privada.
# Aplica RSA: m = c^d mod n e reconstrói o texto original.
# Exemplo: descriptografar([74, 388], ChavePrivada(d=235, n=391)) -> "ab"
def descriptografar(blocos_criptografados: Iterable[int], chave_privada: ChavePrivada) -> str:
    blocos_decifrados = [pow(bloco, chave_privada.d, chave_privada.n) for bloco in blocos_criptografados]
    return blocos_para_texto(blocos_decifrados)


# Executa um fluxo completo de demonstração do RSA (geração, criptografia e descriptografia).
# Retorna um dicionário com valores intermediários para estudo/depuração.
# Exemplo: demonstrar_exemplo_completo("ab", 17, 23, 3) -> {"mensagem_recuperada": "ab", ...}
def demonstrar_exemplo_completo(
    mensagem: str = "ab",
    p: int = 17,
    q: int = 23,
    e: int = 3,
) -> dict[str, object]:
    par_de_chaves = gerar_chaves(p=p, q=q, e=e)
    blocos = texto_para_blocos(mensagem, par_de_chaves.n)
    blocos_criptografados = criptografar(mensagem, par_de_chaves.chave_publica)
    mensagem_recuperada = descriptografar(blocos_criptografados, par_de_chaves.chave_privada)

    return {
        "mensagem_original": mensagem,
        "blocos_originais": blocos,
        "blocos_criptografados": blocos_criptografados,
        "mensagem_recuperada": mensagem_recuperada,
        "p": par_de_chaves.p,
        "q": par_de_chaves.q,
        "n": par_de_chaves.n,
        "phi": par_de_chaves.phi,
        "e": par_de_chaves.e,
        "d": par_de_chaves.d,
        "chave_publica": par_de_chaves.chave_publica,
        "chave_privada": par_de_chaves.chave_privada,
    }


# Escolhe automaticamente um expoente público `e` válido para um dado `phi`.
# Primeiro tenta candidatos comuns (3, 5, 17, 257) e depois busca ímpares coprimos.
# Exemplo: _escolher_e(352) -> 3
def _escolher_e(phi: int) -> int:
    for candidato in (3, 5, 17, 257):
        if candidato < phi and mdc(candidato, phi) == 1:
            return candidato

    candidato = 3
    while candidato < phi:
        if mdc(candidato, phi) == 1:
            return candidato
        candidato += 2

    raise ValueError("Nao foi possivel encontrar um valor valido para e.")
