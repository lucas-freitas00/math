"""Contagem determinística de deslocamentos em percursos prescritos de fita.

Uso: python3 -ISB custos.py
Só há dados sintéticos. Não se executa código de terceiros.
"""

from itertools import permutations
from math import factorial


def extremos(n):
    return tuple(j // 2 if j % 2 == 0 else n - 1 - j // 2 for j in range(n))


def deslocamento(ordem, b, posicao):
    """Cada palavra é lida da esquerda para a direita. Ida e volta à célula 0."""
    atual = total = 0
    for palavra in ordem:
        for k in range(b):
            alvo = posicao[palavra] * b + k
            total += abs(alvo - atual)
            atual = alvo
    return total + atual


def minimo(n, b):
    return 2 * (n * b - 1)


def maximo(n, b):
    return b * (n * n // 2) + (b - 1) * (n + n % 2)


def controles():
    # Em cada coordenada de I, a máscara J é um subconjunto de I.
    for m in range(7):
        pares = sum(1 for i in range(1 << m) for j in range(1 << m) if j & ~i == 0)
        assert pares == 3**m

    # Em todas as palavras de oito bits, inverter qualquer bit muda a paridade.
    inversoes = 0
    for valor in range(256):
        for k in range(8):
            vizinho = valor ^ (1 << k)
            assert valor.bit_count() % 2 != vizinho.bit_count() % 2
            inversoes += 1

    # A enumeração não usa as fórmulas para calcular os movimentos.
    contagem = 0
    larguras = (1, 2, 4, 8)
    for n in range(1, 9):
        identidade = tuple(range(n))
        for b in larguras:
            custos = [deslocamento((0,) + cauda, b, identidade)
                      for cauda in permutations(range(1, n))]
            assert min(custos) == minimo(n, b) == deslocamento(identidade, b, identidade)
            assert max(custos) == maximo(n, b) == deslocamento(extremos(n), b, identidade)
            contagem += len(custos)
    assert contagem == len(larguras) * sum(factorial(k) for k in range(8))
    print(f"mascaras=7 inversoes={inversoes} percursos={contagem}")


def tabela():
    print("palavras bits_por_palavra bits_lidos sequencial alternado remapeado")
    for n, b in ((1, 1), (2, 8), (3, 1), (5, 4), (8, 1), (8, 8),
                 (64, 8), (256, 8), (1024, 8)):
        seq = tuple(range(n))
        alt = extremos(n)
        pos = [None] * n
        for lugar, palavra in enumerate(alt):
            pos[palavra] = lugar
        assert tuple(sorted(alt)) == seq and seq[0] == alt[0] == 0
        curto = deslocamento(seq, b, seq)
        longo = deslocamento(alt, b, seq)
        remapeado = deslocamento(alt, b, pos)
        assert curto == minimo(n, b) == remapeado
        assert longo == maximo(n, b)
        if n >= 4:
            assert longo > curto
        print(n, b, n * b, curto, longo, remapeado)


if __name__ == "__main__":
    controles()
    tabela()
