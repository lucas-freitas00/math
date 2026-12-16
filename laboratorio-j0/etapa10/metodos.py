"""Três cadeias para cada potência do painel sintético. Sem dados externos."""
import csv
from itertools import combinations_with_replacement
import sys

MAXIMO = 87


def binaria(s):
    """Esquerda para direita, como em etapa9/compartilhar.cpp."""
    x = 1
    passos = []
    for bit in bin(s)[3:]:
        passos.append((x, x))
        x *= 2
        if bit == "1":
            passos.append((1, x))
            x += 1
    return tuple(passos)


def janela(s):
    """Janela deslizante de três bits. Só os ancestrais do alvo são emitidos."""
    base = {2: (1, 1), 3: (1, 2), 5: (2, 3), 7: (2, 5)}
    bits = bin(s)[2:]
    i = x = 0
    while i < len(bits):
        j = i+1
        if bits[i] == "1":
            j = min(i+3, len(bits))
            while bits[j-1] == "0":
                j -= 1
        d = int(bits[i:j], 2)
        if x == 0:
            x = d
        else:
            for _ in range(j-i):
                base[2*x] = (x, x)
                x *= 2
            if d:
                base[x+d] = (min(x, d), max(x, d))
                x += d
        i = j
    usados = {s}
    for n in sorted(base, reverse=True):
        if n in usados:
            usados.update(base[n])
    return tuple(base[n] for n in sorted(usados-{1}))


def custo(pares):
    m = sum(a != b for a, b in pares)
    return len(pares)+m, m


def pico(s, pares):
    """Conta o destino antes de liberar os operandos. A entrada 1 permanece."""
    fim = {v: i for i, par in enumerate(pares) for v in par}
    vivos = {1}
    topo = ultimo = 1
    for i, (a, b) in enumerate(pares):
        if not (a in vivos and b in vivos and a <= b and ultimo < a+b <= s):
            raise ArithmeticError((s, i, pares))
        ultimo = a+b
        topo = max(topo, len(vivos)+1)
        vivos = {v for v in vivos if v == 1 or fim[v] > i}
        vivos.add(ultimo)
    if ultimo != s or vivos != {1, s}:
        raise ArithmeticError((s, pares))
    return topo


def busca(limite):
    """Melhor caminho em estados de expoentes vivos, ordenados pelo maior."""
    if limite not in (3, 4):
        raise ValueError(limite)
    # tabela[x][estado] guarda custo, número de produtos distintos e instruções.
    tabela = [{} for _ in range(MAXIMO+1)]
    tabela[1][(1,)] = (0, 0, ())
    for x in range(1, MAXIMO+1):
        for vivos, (peso, m, passos) in tabela[x].items():
            for a, b in combinations_with_replacement(vivos, 2):
                y = a+b
                if not x < y <= MAXIMO:
                    continue
                novo = (peso+1+(a != b), m+(a != b), passos+((a, b),))
                destinos = [(1, y)]
                if limite == 4:
                    destinos.extend((1, v, y) for v in vivos if v != 1)
                for estado in destinos:
                    if estado not in tabela[y] or novo < tabela[y][estado]:
                        tabela[y][estado] = novo
    return {x: tabela[x][(1, x) if x > 1 else (1,)][2]
            for x in range(1, MAXIMO+1)}


def gerar():
    tres, quatro = busca(3), busca(4)
    for s in range(1, MAXIMO+1):
        ref = binaria(s)
        if custo(tres[s]) != custo(ref) or pico(s, tres[s]) > 3:
            raise ArithmeticError(("três vetores", s))
        if pico(s, quatro[s]) > 4:
            raise ArithmeticError(("quatro vetores", s))
        compacta = min((tres[s], quatro[s]), key=lambda c: (custo(c), pico(s, c), c))
        for nome, pares in (("binaria", ref), ("janela", janela(s)), ("compacta", compacta)):
            yield s, nome, len(pares), pico(s, pares), ";".join(f"{a}+{b}" for a, b in pares)


if __name__ == "__main__":
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow(("s", "metodo", "passos", "pico", "pares"))
    saida.writerows(gerar())
