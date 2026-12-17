"""Auditoria em módulos formais. Apenas aritmética inteira e conjuntos finitos."""

from itertools import combinations, product
from math import gcd


def pontos(l):
    return product(range(l), repeat=4)


def escalar(a, b):
    return sum(x * y for x, y in zip(a, b))


def soma(l, u, v, j=1, k=1):
    return tuple((j * a + k * b) % l for a, b in zip(u, v))


def plano(l, u, v):
    return [soma(l, u, v, j, k) for k, j in product(range(l), repeat=2)]


def projetores():
    # Em F16 o bit i representa t^i e t^4 = 1 + t + t^2 + t^3.
    t = (1, 2, 4, 8, 15)
    assert pow(3, 5, 121) == 1
    assert all(gcd(3**i - 1, 121) == 1 for i in range(1, 5))
    colunas = falsos = 0
    for a in (1, 2):
        u, v = (1, 0, a, 0), (0, 1, 0, a)
        for base in ((u,), (u, v)):
            w = set(plano(5, u, v)[:5 ** len(base)])
            ort = [b for b in pontos(5) if all(escalar(b, z) % 5 == 0 for z in base)]
            tamanho = len(w) * 5**4
            assert tamanho * len(ort) == 5**8
            for x in pontos(5):
                h = [0] * 5
                for b in ort:
                    h[-escalar(b, x) % 5] += 1
                suporte = {soma(5, x, y) for y in w}
                assert suporte == w if x in w else suporte.isdisjoint(w)
                valor = sum(n * 3**i for i, n in enumerate(h))
                for m in (121, 11):
                    obtido = valor * pow(5**8, -1, m) % m
                    assert obtido == (pow(tamanho, -1, m) if x in w else 0)
                # A ordem do grupo e a de L_W valem um em característica dois.
                binario = 0
                for n, z in zip(h, t):
                    if n % 2:
                        binario ^= z
                assert binario == int(x in w)
                # Controle com raiz trivial em F11, fora das hipóteses.
                falsos += int(x not in w and sum(h) % 11 != 0)
                colunas += 1
    assert falsos > 0
    print(f"A3-C | l=5 | 4 subespaços | {colunas} colunas residuais × 3 anéis")
    print(f"A3-C | controle com raiz trivial em F11 | {falsos} falsos positivos")


def transporte(l, u):
    assert escalar(u, u) % l == 0 and any(u)
    metade = (l + 1) // 2
    certos = so_origem = 0
    for v in pontos(l):
        q = escalar(v, v) % l
        ortogonal = escalar(u, v) % l == 0
        # Iterar A_1(v) duas vezes por passo. A_s multiplica os expoentes por s.
        fases = []
        for j in range(l):
            y = soma(l, u, v, j, 0)
            fase = 0
            for k in range(l):
                fases.append(fase)
                assert y == soma(l, u, v, j, 2 * k)
                for _ in range(2):
                    fase = (fase - metade * q - escalar(v, y)) % l
                    y = soma(l, y, v)
            assert fase == 0 and y == soma(l, u, v, j, 0)
        for s in range(1, l):
            iguais = [s * f % l == 0 for f in fases]
            assert all(iguais) == (q == 0 and ortogonal)
            assert all(iguais[:l]) == (q == 0)
            certos += int(all(iguais))
            so_origem += int(all(iguais[:l]) and not all(iguais))
        if l == 5 and v == (1, 0, 3, 0):
            # k=s=1 e j=0,1. A diferença das duas coordenadas era zero.
            assert (fases[1], fases[l + 1]) == (0, 1)
            assert (1 - pow(3, fases[l + 1], 11)) % 11 == 9
    assert so_origem > 0
    print(f"A3-E | l={l} | {(l-1)*l**4} pares (s,v) | {certos} coerentes | "
          f"{so_origem} passam só na origem")


def sistematicas(l):
    # Todo plano admite duas colunas pivô. Enumerar B por suas duas linhas.
    linhas = [(x, y) for x, y in product(range(l), repeat=2) if (x*x + y*y + 1) % l == 0]
    vistos = set()
    for i, j in combinations(range(4), 2):
        h, k = sorted({0, 1, 2, 3} - {i, j})
        for a, b in product(linhas, repeat=2):
            if escalar(a, b) % l:
                continue
            u, v = [0]*4, [0]*4
            u[i], u[h], u[k] = 1, *a
            v[j], v[h], v[k] = 1, *b
            w = frozenset(plano(l, u, v))
            if w not in vistos:
                vistos.add(w)
                yield tuple(u), tuple(v), i, j


def componentes(u, v, i, j):
    grupos = [{x} for x in range(4)]
    for linha, pivo in ((u, i), (v, j)):
        for coluna, valor in enumerate(linha):
            if coluna != pivo and valor:
                unidos = set().union(*(g for g in grupos if pivo in g or coluna in g))
                grupos = [g for g in grupos if g.isdisjoint(unidos)] + [unidos]
    return grupos


def estabilizadores(l, planos):
    # Fases de A_d(1)^r em E_0, calculadas sem a fórmula quadrática fechada.
    tab = []
    for d in range(l):
        coluna = [0]
        for r in range(l-1):
            coluna.append((coluna[-1] - d * ((l+1)//2 + r)) % l)
        tab.append(coluna)
    contagem = {}
    for u, v, i, j in planos:
        assert all(escalar(a, b) % l == 0 for a, b in product((u, v), repeat=2))
        grupos = componentes(u, v, i, j)
        previsto = {s for s in pontos(l) if all(len({s[r] for r in g}) == 1 for g in grupos)}
        assert len(previsto) == l ** len(grupos)
        for a, b in ((u, v), (soma(l, u, v), soma(l, u, v, 2, 1))):
            termos = plano(l, a, b)
            assert len(set(termos)) == l*l
            obtido = set()
            for s in pontos(l):
                f, g, h, z = (tab[d] for d in s)
                # Cada termo de cada soma está em uma coordenada distinta.
                if all((f[x] + g[y] + h[w] + z[t]) % l == 0 for x, y, w, t in termos):
                    obtido.add(s)
            assert obtido == previsto
        c = len(grupos)
        contagem[c] = contagem.get(c, 0) + 1
    assert contagem == {5: {2: 12}, 7: {1: 16}, 13: {1: 1, 2: 1}}[l]
    for c, n in sorted(contagem.items()):
        print(f"A3-R | l={l} | c={c} | planos={n} × 2 bases | "
              f"{l**c} de {l**4} diagonais por plano")


if __name__ == "__main__":
    projetores()
    transporte(5, (1, 0, 2, 0))
    transporte(7, (1, 0, 2, 3))
    for primo in (5, 7):
        estabilizadores(primo, sistematicas(primo))
    estabilizadores(13, [((1, 0, 5, 0), (0, 1, 0, 5), 0, 1),
                         ((1, 0, 4, 3), (0, 1, 10, 4), 0, 1)])
