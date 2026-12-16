"""Confere o CSV unificado de j=0 sem usar a implementação C++ nem somar pontos."""

from argparse import ArgumentParser
from collections import Counter
import csv
from io import StringIO
from math import gcd, isqrt
from pathlib import Path

REFERENCIA = Path(__file__).resolve().parents[1] / 'curvas.csv'
LIMITE = 8191


def crivo(limite):
    primos = set(range(2, limite + 1))
    for d in range(2, isqrt(limite) + 1):
        if d in primos:
            primos.difference_update(range(d*d, limite + 1, d))
    return primos


def coorte(p, n, primos):
    if n not in primos:
        return 'composta'
    if n == p:
        return 'anomala'
    if n < p and p % 24 == 7 and n % 24 == 1:
        return 'estrita'
    return 'prima_ampliada'


def contar(p, c, raizes):
    # Cada par {y, -y} determina x³ = y² - c. Suas raízes, quando existem,
    # formam uma única órbita de rotação, com 1 ou 3 elementos.
    orbitas = Counter((2 if y else 1) * raizes[(y*y - c) % p]
                      for y in range((p + 1) // 2))
    return 1 + sum(k*q for k, q in orbitas.items()), orbitas


def contar_extensao(p, raizes):
    # Em Fp², z^((p²-1)/3) = Norma(z)^((p-1)/3). Logo o número de
    # raízes cúbicas de z é o de sua norma em Fp, inclusive para z = 0.
    # Para y = u + iv, a = u², b = v², Norma(y² - 7) = (a-b-7)² + 4ab.
    quadrados = [(u*u % p, 2 if u else 1) for u in range((p + 1) // 2)]
    return 1 + sum(wa * wb * raizes[((a-b-7)**2 + 4*a*b) % p]
                   for a, wa in quadrados for b, wb in quadrados)


def orientar(p, t):
    # p = 3 mod 4. Escolhemos a menor das duas raízes de X² + X + 1.
    r = (pow(-3, (p + 1)//4, p) - 1) * pow(2, -1, p) % p
    beta = min(r, p - 1 - r)
    # Do traço e do diferencial vem (2 beta + 1) B = -t mod p.
    # A norma dá 3B² <= 4p, logo o representante centrado é único.
    b = (-t * pow(2*beta + 1, -1, p) + p//2) % p - p//2
    a = (t + b) // 2
    if not (0 < t*t <= 4*p and (beta*beta + beta + 1) % p == 0
            and 2*a - b == t and a*a - a*b + b*b == p
            and (a + b*beta) % p == 0 and (a + b*beta*beta) % p != 0):
        raise ValueError(f'p={p}, orientação impossível para t={t}')
    return beta, a, b


def grupo(p, s, a, b, n, orbitas):
    d = gcd(a - s, b)
    if (a-s)**2 - (a-s)*b + b*b != n or n % (d*d):
        raise ValueError(f'p={p}, sinal={s}, norma ou divisor inválido')
    previsao = gcd(d, p-1) * gcd(n//d, p-1) - 1
    # Escreva f = pi - s = d(u + v phi), m = N/d². O ideal (f, conjugado(f))
    # é d(u + v phi, 2u-v). O índice pelos menores é d² mdc(m, 2u-v).
    # Como 4m = (2u-v)² + 3v² e mdc(m,v) = 1, o mdc é 1 ou 3.
    # É 3 precisamente quando 3 divide m. Subtraímos o ponto no infinito.
    cegos = d*d * gcd(n//(d*d), 3) - 1
    if cegos != previsao or (cegos == n-1) != ((p-1)**2 % n == 0):
        raise ValueError(f'p={p}, sinal={s}, critérios de coincidência divergentes')
    return n, d, orbitas[2], orbitas[3], orbitas[6], cegos, previsao


def linha(p, primos, contar_fp2):
    raizes = [0] * p
    for x in range(p):
        raizes[x**3 % p] += 1
    n, base = contar(p, 7, raizes)
    nt, torcao = contar(p, -7, raizes)
    t = p + 1 - n
    beta, a, b = orientar(p, t)
    classe = coorte(p, n, primos)
    extensao = ''
    if classe == 'estrita':
        extensao = (p+1)**2 - t*t
        if contar_fp2 and contar_extensao(p, raizes) != extensao:
            raise ValueError(f'p={p}, contagem divergente em Fp²')
    return (p, classe, t, beta, a, b,
            *grupo(p, 1, a, b, n, base), *grupo(p, -1, a, b, nt, torcao), extensao)


def conferir(caminho, contar_fp2=False):
    # O limite de Hasse cobre também as ordens maiores que o último primo.
    primos = crivo(LIMITE + 1 + isqrt(4*LIMITE))
    campos = [p for p in range(131, LIMITE + 1) if p % 12 == 7 and p in primos]
    anteriores = sum(p <= 4095 for p in campos)
    referencia = REFERENCIA.read_bytes()
    dados = caminho.read_bytes()
    if referencia.count(b'\n') != anteriores + 1 or not dados.startswith(referencia):
        raise ValueError('O prefixo até 4095 deve ser idêntico a curvas.csv byte a byte')

    cabecalho, *registros = csv.reader(StringIO(dados.decode('ascii'), newline=''), strict=True)
    if len(registros) != len(campos):
        raise ValueError(f'Esperados {len(campos)} registros, recebidos {len(registros)}')
    estritas = 0
    for p, registro in zip(campos, registros):
        esperado = linha(p, primos, contar_fp2)
        if len(registro) != len(esperado):
            raise ValueError(f'p={p}, número incorreto de colunas')
        for coluna, valor, alvo in zip(cabecalho, registro, esperado, strict=True):
            if valor != str(alvo):
                raise ValueError(f'p={p}, {coluna}, esperado {alvo!r}, recebido {valor!r}')
        estritas += esperado[1] == 'estrita'
    print(f'{len(campos)} campos conferidos, {anteriores} idênticos à referência, '
          f'{len(campos)-anteriores} novos, {estritas} estritos')
    if contar_fp2:
        print(f'{estritas} ordens em Fp² confirmadas por contagem de ordenadas')


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('arquivo', type=Path, help='CSV unificado de 131 a 8191')
    cli.add_argument('--contar-fp2', action='store_true',
                     help='recontar as extensões estritas por ordenadas em Fp²')
    args = cli.parse_args()
    try:
        conferir(args.arquivo, args.contar_fp2)
    except (OSError, ValueError, csv.Error) as erro:
        cli.exit(1, f'Falha na conferência: {erro}\n')


if __name__ == '__main__':
    main()
