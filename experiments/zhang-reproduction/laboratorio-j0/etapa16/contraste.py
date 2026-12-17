"""Verificação exaustiva de A6 em dimensão três, independente da divisão em Lean."""
from collections import Counter
from itertools import product


def vetores(n):
    # Vetores não nulos até escala. O primeiro coeficiente não nulo é 1.
    for i in range(n):
        for cauda in product(range(3), repeat=n-i-1):
            yield (0,)*i + (1,) + cauda


def suportes(grau):
    base = [(1, x, y, z, x*x, x*y, x*z, y*y, y*z, z*z)
            for x, y, z in product(range(3), repeat=3)]
    n = {1: 4, 2: 10}[grau]
    contagem = Counter()
    for v in vetores(n):
        bits = 0
        for i, linha in enumerate(base):
            if sum(a*b for a, b in zip(v, linha)) % 3:
                bits |= 1 << i
        contagem[bits] += 1
    exigir(sum(contagem.values()) == (3**n-1)//2 and not contagem[0])
    exigir(min(map(int.bit_count, contagem)) == (3-grau)*9)
    return contagem


def exigir(ok):
    if not ok:
        raise ArithmeticError("Divergência na grade de 27 nós")


def conferir(mascaras, erros, e):
    n = ocultam = 0
    for m, qtd in mascaras.items():
        zeros = ((1 << 27)-1) ^ m
        n += qtd
        # O erro deve desaparecer em todas as posições ativas da máscara.
        candidatos = [v for v in erros if m & v == 0]
        exigir(bool(candidatos) == (zeros.bit_count() == e*9))
        if candidatos:
            # Cada bit ligado indica uma amostra que distingue todo erro possível.
            exigir(candidatos == [zeros] and erros[zeros] == 1)
            ocultam += qtd
    exigir(ocultam == 39)
    print(f"e={e} d={3-e} máscaras={n} erros testados por máscara={sum(erros.values())}"
          f" máscaras com erro invisível={ocultam} classes por máscara extrema=1")


if __name__ == "__main__":
    lineares, quadraticos = suportes(1), suportes(2)
    conferir(lineares, quadraticos, 1)
    conferir(quadraticos, lineares, 2)
