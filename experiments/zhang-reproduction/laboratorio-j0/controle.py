"""Confere a coincidência total nos registros sem usar aritmética de pontos."""

from csv import DictReader
from math import gcd
from pathlib import Path

PASTA = Path(__file__).resolve().parent


def campos():
    """Crivo independente da divisão por tentativa do laboratório."""
    peneira = [True] * 4096
    for d in range(2, 64):
        if peneira[d]:
            for i in range(d*d, 4096, d):
                peneira[i] = False
    return [p for p in range(131, 4096) if peneira[p] and p % 12 == 7]


def ordem(p, constante):
    # Uma raiz se o lado direito zera, duas se é quadrado não nulo.
    n = 1
    for x in range(p):
        simbolo = pow(x**3 + constante, (p-1)//2, p)
        n += {0: 1, 1: 2, p-1: 0}[simbolo]
    return n


def conferir():
    with (PASTA / 'curvas.csv').open(encoding='utf-8', newline='') as arquivo:
        linhas = list(DictReader(arquivo))
    if [int(r['p']) for r in linhas] != campos():
        raise ValueError('Campo ausente, repetido, fora de ordem ou inesperado')

    totais = {'base': [], 'torcao': []}
    parciais = zeros = erros_ciclico = 0
    for r in linhas:
        p = int(r['p'])
        for lado, constante in (('base', 7), ('torcao', -7)):
            n = ordem(p, constante)
            c = int(r[lado + '_cegos'])
            if int(r[lado + '_n']) != n or not 0 <= c < n:
                raise ValueError((p, lado, 'contagem impossível'))
            # Critério de divisibilidade da nota. Só usa p e a nova contagem.
            previsto = (p-1)**2 % n == 0
            if previsto != (c == n-1):
                raise ValueError((p, lado, 'coincidência total', previsto, c))
            if previsto:
                totais[lado].append(p)
            elif c:
                parciais += 1
            else:
                zeros += 1
            # Controle negativo: supor que todo grupo é cíclico.
            erros_ciclico += c != gcd(n, p-1) - 1

    print('Grupos conferidos:', 2*len(linhas))
    for lado, lista in totais.items():
        print(f'Coincidência total ({lado}):', *lista)
    print('Coincidência parcial:', parciais)
    print('Nenhuma coincidência afim:', zeros)
    print('Erros ao supor grupo cíclico:', erros_ciclico)


if __name__ == '__main__':
    conferir()
