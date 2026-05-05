# RSA Didatico em Python

Este projeto implementa um exemplo didatico de RSA para criptografar e descriptografar mensagens simples no terminal, com foco em entendimento do algoritmo e nao em seguranca real.

## O que o projeto faz

- Gera chaves RSA pequenas para estudo.
- Criptografa mensagens simples caractere por caractere.
- Descriptografa os blocos numericos e recupera a mensagem original.
- Mostra uma demonstracao completa com a mensagem `"ab"`.

## Estrutura

- `main.py`: interface de terminal com menu.
- `rsa_core.py`: geracao de chaves, criptografia, descriptografia e demonstracao.
- `utils.py`: funcoes auxiliares matematicas e de conversao.
- `tests/test_rsa.py`: testes automatizados com `unittest`.

## Como executar

No diretorio do projeto:

```bash
python main.py
```

## Como usar pelo terminal

O menu principal oferece estas opcoes:

1. Gerar chaves RSA
2. Criptografar mensagem
3. Descriptografar mensagem
4. Demonstrar exemplo completo com `"ab"`
5. Sair

Ao gerar chaves, basta pressionar Enter para usar o conjunto padrao didatico:

- `p = 17`
- `q = 23`
- `e = 3`

O programa mostra no terminal:

- `p` e `q`
- `n = p * q`
- `phi(n) = (p - 1) * (q - 1)`
- `e`
- `d`
- chave publica
- chave privada

## Resumo rapido do RSA neste projeto

1. Escolhemos dois primos pequenos, `p` e `q`.
2. Calculamos `n = p * q`.
3. Calculamos `phi(n) = (p - 1) * (q - 1)`.
4. Escolhemos `e` tal que `mdc(e, phi(n)) = 1`.
5. Calculamos `d`, o inverso modular de `e` em `phi(n)`.
6. A chave publica e `(e, n)`.
7. A chave privada e `(d, n)`.
8. Cada caractere da mensagem vira um numero e e criptografado separadamente com `c = m^e mod n`.
9. Na volta, cada bloco e descriptografado com `m = c^d mod n`.

## Sobre a limitacao de blocos pequenos

Este projeto usa numeros pequenos de proposito. Por isso, o modulo `n` tambem e pequeno. Em RSA, cada bloco da mensagem precisa ser menor que `n`. Para evitar erros e manter o exemplo claro, este projeto criptografa caractere por caractere, em vez de juntar varios caracteres no mesmo bloco.

Isso resolve a modelagem didatica pedida no prompt: com um `n` pequeno, juntar a mensagem `"ab"` em um unico numero poderia ultrapassar o modulo. Separando cada caractere em seu proprio bloco, a demonstracao continua correta e simples de entender.

## Aviso importante

Esta implementacao e educacional e insegura para producao. Ela usa primos pequenos, nao usa padding e nao possui protecoes necessarias para uso real.

## Como rodar os testes

```bash
python -m unittest discover -s tests -v
```

## Script extra: brute force didatico (quebra por fatoracao)

Foi adicionado um script separado para demonstrar, de forma educacional, como chaves pequenas de RSA podem ser quebradas por fatoracao de `n`.

- Arquivo: `bruteforce_rsa.py`
- Tecnica: busca de fatores de `n` (trial division) com processos em paralelo.
- Objetivo: mostrar por que RSA com numeros pequenos e inseguro.

Exemplo com os valores padrao do projeto (`n=391`, `e=3`):

```bash
python bruteforce_rsa.py
```

Exemplo recuperando tambem uma mensagem criptografada (`"ab"` -> `79,55`):

```bash
python bruteforce_rsa.py --n 391 --e 3 --blocos "79, 55"
```

Exemplo ajustando paralelismo:

```bash
python bruteforce_rsa.py --n 391 --e 3 --workers 8
```

> Importante: este script e apenas para estudo e demonstracao de vulnerabilidade em parametros pequenos.
