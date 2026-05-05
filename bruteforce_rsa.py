from __future__ import annotations

import argparse
import multiprocessing as mp
import time
from math import isqrt

from rsa_core import ChavePrivada, descriptografar
from utils import inverso_modular, mdc, parsear_blocos_criptografados, verificar_primo


def _buscar_fator_worker(
    n: int,
    inicio: int,
    passo: int,
    limite: int,
    fator_encontrado: mp.Value,
    evento_parada: mp.Event,
) -> None:
    candidato = inicio
    while candidato <= limite and not evento_parada.is_set():
        if n % candidato == 0:
            with fator_encontrado.get_lock():
                if fator_encontrado.value == 0:
                    fator_encontrado.value = candidato
            evento_parada.set()
            return
        candidato += passo


def fatorar_n_paralelo(n: int, workers: int | None = None) -> tuple[int, int]:
    if n <= 1:
        raise ValueError("n precisa ser maior que 1.")
    if n % 2 == 0:
        return 2, n // 2

    limite = isqrt(n)
    if limite < 3:
        raise ValueError("n parece ser primo ou pequeno demais para fatoracao didatica.")

    max_workers = mp.cpu_count()
    workers = max_workers if workers is None else workers
    if workers <= 0:
        raise ValueError("workers precisa ser maior que zero.")

    total_candidatos = ((limite - 3) // 2) + 1
    workers = max(1, min(workers, total_candidatos))

    fator_encontrado = mp.Value("q", 0)
    evento_parada = mp.Event()
    passo = 2 * workers

    processos: list[mp.Process] = []
    for indice in range(workers):
        inicio = 3 + (2 * indice)
        if inicio > limite:
            break
        processo = mp.Process(
            target=_buscar_fator_worker,
            args=(n, inicio, passo, limite, fator_encontrado, evento_parada),
            daemon=True,
        )
        processos.append(processo)
        processo.start()

    for processo in processos:
        processo.join()

    p = fator_encontrado.value
    if p == 0:
        raise ValueError("Falha ao fatorar n. O modulo pode ser primo ou grande demais para este brute force.")

    q = n // p
    return min(p, q), max(p, q)


def recuperar_chave_privada(n: int, e: int, workers: int | None = None) -> tuple[int, int, int]:
    p, q = fatorar_n_paralelo(n, workers=workers)
    phi = (p - 1) * (q - 1)

    if mdc(e, phi) != 1:
        raise ValueError("Nao foi possivel calcular d: e nao e coprimo com phi(n).")

    d = inverso_modular(e, phi)
    return p, q, d


def validar_parametros_publicos(n: int, e: int) -> None:
    if n <= 1:
        raise ValueError("n precisa ser maior que 1.")
    if e <= 1:
        raise ValueError("e precisa ser maior que 1.")

    if verificar_primo(n):
        if e > n:
            raise ValueError(
                "n informado parece primo e e > n. Voce provavelmente inverteu os parametros. "
                "Exemplo correto: --n 3233 --e 17"
            )
        raise ValueError(
            "n informado parece primo. Em RSA, n deve ser composto (produto de dois primos)."
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Brute force didatico para quebrar RSA pequeno via fatoracao de n com paralelismo. "
            "Uso educacional apenas."
        )
    )
    parser.add_argument("--n", type=int, default=391, help="Modulo publico n. Padrao: 391")
    parser.add_argument("--e", type=int, default=3, help="Expoente publico e. Padrao: 3")
    parser.add_argument(
        "--blocos",
        type=str,
        default="",
        help="Blocos criptografados separados por virgula/espaco para testar a quebra.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=mp.cpu_count(),
        help="Numero de processos em paralelo. Padrao: numero de CPUs.",
    )

    args = parser.parse_args()

    print("=== Brute force RSA didatico (paralelo) ===")
    print("Aviso: este script e apenas para estudo em chaves pequenas.")
    print(f"Chave publica alvo: (e={args.e}, n={args.n})")
    print(f"Workers: {args.workers}")

    try:
        validar_parametros_publicos(n=args.n, e=args.e)

        inicio = time.perf_counter()
        p, q, d = recuperar_chave_privada(n=args.n, e=args.e, workers=args.workers)
        duracao = time.perf_counter() - inicio

        print("\nQuebra concluida:")
        print(f"p = {p}")
        print(f"q = {q}")
        print(f"d = {d}")
        print(f"Tempo: {duracao:.6f}s")

        if args.blocos.strip():
            blocos = parsear_blocos_criptografados(args.blocos)
            mensagem = descriptografar(blocos, ChavePrivada(d=d, n=args.n))
            print(f"Blocos criptografados: {blocos}")
            print(f"Mensagem recuperada: {mensagem}")
    except ValueError as erro:
        print(f"Erro: {erro}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
