"""Multiplicação direta na base t^j X_I. Sem truncar os produtos."""
from collections import Counter
from itertools import combinations


def ordem(f):
    return min((j for j, _ in f), default=float("inf"))


def algebra(a, q=1, p=0):
    # Um fator linear tem termos (grau em t, máscara de uma variável ou 0, valor).
    def mult(f, fator):
        g = Counter()
        for d, u, c in fator:
            for (j, v), x in f.items():
                if u & v:
                    for i, z in enumerate(a[u.bit_length() - 1]):
                        g[d+j+q+i, u ^ v] += c*x*z
                else:
                    g[d+j, u ^ v] += c*x
        if p:
            return {k: x % p for k, x in g.items() if x % p}
        return {k: x for k, x in g.items() if x}
    return mult


def polos(a, b, q, p, r, m, H, limite):
    mult = algebra((a, b), q, p)
    M = [(0, 1, 1), (0, 2, 1)]
    B = [(0, 1, -1), (0, 2, 1)] + [(q+i, 0, c) for i, c in enumerate(m)]
    f = {(0, 0): 1}
    for _ in range(r):
        g = Counter(mult(mult(f, M), M))
        g.subtract(mult(f, [(2*q+i, 0, c) for i, c in enumerate(H)]))
        f = {k: x % p for k, x in g.items() if x % p}
    for s in range(1, 2*r+limite+1):
        f = mult(f, B)
        if s > 2*r:
            yield max(0, q*s - ordem(f))


def quedas(a, b, q, p, limite):
    # Recorrência independente módulo t^q. Apenas a previsão usa este corte.
    def vezes(u, v):
        return [sum(u[i]*v[j-i] for i in range(j+1)) % p for j in range(q)]
    a, b = list(a) + [0]*q, list(b) + [0]*q
    s = [2*(x+y) for x, y in zip(a, b)]
    d = [x-y for x, y in zip(a, b)]
    d = vezes(d, d)
    u, v = [0]*q, [1]+[0]*(q-1)
    for _ in range(limite):
        yield next((i for i, x in enumerate(v) if x), q)
        u, v = v, [(x-y) % p for x, y in zip(vezes(s, v), vezes(d, u))]


def duplas():
    totais = Counter()
    for p in (3, 5, 7):
        for x in range(p):
            for y in range(p):
                if x == y:
                    continue
                for q, a, b, r, m, H in (
                    (1, (x,), (y,), 0, (), ()),
                    (2, (x, 0, 1), (y, 1), 2, (1,), (-1, 1)),
                    (5, (x, 1), (y,), 1, (-1, 1), (1, 1)),
                    (11, (x, 1), (y,), 1, (), (1,)),
                ):
                    N = 18
                    obs = list(polos(a, b, q, p, r, m, H, 2*N))
                    ell = None
                    for n, queda in enumerate(quedas(a, b, q, p, N), 1):
                        assert obs[2*n-2] == q*n, (p, q, a, b, n)
                        assert obs[2*n-1] == q*(n+1)-queda, (p, q, a, b, n)
                        totais["C"] += 1
                        totais["sem" if not queda else "total" if queda == q else "parcial"] += 1
                        if x*y and queda and ell is None:
                            ell, primeira = n, queda
                        if x*y and ell and n > ell:
                            h, resto = divmod(n, ell)
                            prev = 0 if resto else primeira
                            while h % p == 0:
                                prev *= p
                                h //= p
                            assert queda == min(q, prev)
                            totais["regra"] += 1
                            totais["aumentos"] += queda > primeira
                    assert not x*y or ell
    print("A1-C", totais["C"], "ímpares")
    print("A1-E quedas", *(f"{k}={totais[k]}" for k in ("sem", "parcial", "total", "regra", "aumentos")))


def grafo(arestas, a, m):
    mult = algebra(a)
    f = {(0, 0): 1}
    for i, j in arestas:
        f = mult(f, [(0, 1 << i, -1), (0, 1 << j, 1)] + m)
    return ordem(f)


def conexos(v):
    pares = list(combinations(range(v), 2))
    for e in range(v-1, len(pares)+1):
        for edges in combinations(pares, e):
            vistos = {0}
            for _ in range(v-1):
                for i, j in edges:
                    if i in vistos or j in vistos:
                        vistos.update((i, j))
            if len(vistos) == v:
                yield edges


def grafos():
    total = Counter()
    for v in range(2, 6):
        extras = [[(0, 1)]*k for k in range(2, 10)] if v == 2 else []
        for arestas in list(conexos(v)) + extras:
            bip = any(all(((s >> i) ^ (s >> j)) & 1 for i, j in arestas)
                      for s in range(1 << (v-1)))
            cota = (len(arestas)-v+1)//2
            uniforme = grafo(arestas, [(1,)]*v, [])
            variado = grafo(arestas, [(i+1, (-1)**i) for i in range(v)], [(1, 0, 1), (2, 0, -1)])
            assert uniforme == (cota if bip else float("inf"))
            assert variado >= cota
            assert not bip or variado == cota
            total["simples" if len(set(arestas)) == len(arestas) else "repetidos"] += 1
            total["bipartidos" if bip else "não_bipartidos"] += 1
            total["não_bipartidos_com_igualdade_variada"] += not bip and variado == cota
    chaves = ("simples", "repetidos", "bipartidos", "não_bipartidos", "não_bipartidos_com_igualdade_variada")
    print("A1-R", *(f"{k}={total[k]}" for k in chaves))


def controles():
    c = next(polos((1,), (1,), 1, 5, 1, (), (), 1))
    e = list(polos((0, 1), (1,), 5, 3, 0, (), (), 18))
    d3, d9 = 20-e[5], 50-e[17]
    r = grafo([(0, 1)]*4, [(1,), (-1,)], [])
    assert (c, d3, d9, r) == (0, 1, 4, 2)
    print(f"Fora das hipóteses C polo={c}, E quedas D3={d3} D9={d9}, R ordem={r}")


duplas()
grafos()
controles()
