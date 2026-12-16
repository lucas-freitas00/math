#!/usr/bin/env python3
"""Interpolação das ordenadas em quatro famílias fixas. Ver interpolacao.md."""
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "etapa5"))
import series

CASOS = (*series.CASOS, (1303, 10, (0, 0, 0, 0, 7), (1, 2, 5)))
ORDENADAS = {
    101: (46, 60, 15),
    257: (103, 99, 5),
    103: (47, 76, 46),
    1303: (201, 620, 461),
}
INDICES = ((2, -1, 0), (3, -1, 0), (1, 1, -1), (2, 1, -1))
# Ordem das expressões U, V, W, U*W e T. O expoente é específico de cada caso.
EXPOENTES = (0, 0, 1, 1, 2)
GRAUS = (4, 8, 17, 21, 34)
K = max(GRAUS) + 2
RAMOS = tuple(product((0, 1), repeat=3))


def polinomios(p):
    """Anel esparso sem truncamento. Cada chave contém os graus em S,Y1,Y2,Y3."""
    class P(dict):
        def __init__(self, d):
            if isinstance(d, int):
                d = {(0, 0, 0, 0): d}
            super().__init__((k, v % p) for k, v in d.items() if v % p)

        def __add__(a, b):
            if isinstance(b, int):
                b = P(b)
            d = dict(a)
            for k, v in b.items():
                d[k] = d.get(k, 0) + v
            return P(d)

        __radd__ = __add__

        def __neg__(a):
            return P({k: -v for k, v in a.items()})

        def __sub__(a, b):
            return a + (-b)

        def __rsub__(a, b):
            return (-a) + b

        def __mul__(a, b):
            if isinstance(b, int):
                return P({k: v*b for k, v in a.items()})
            d = {}
            for i, u in a.items():
                for j, v in b.items():
                    k = tuple(x+y for x, y in zip(i, j))
                    d[k] = d.get(k, 0) + u*v
            return P(d)

        __rmul__ = __mul__

        def __pow__(a, n):
            assert n >= 0
            return prod([a]*n, start=P(1))

    return tuple(P({k: 1}) for k in (
        (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))


def reduzir(f, L, N):
    """Substituir Y_i² por N_i - L_i Y_i até obter a base multilinear."""
    fila, resto = dict(f), {}
    while fila:
        k, v = fila.popitem()
        i = next((i for i in range(1, 4) if k[i] >= 2), None)
        if i is None:
            resto[k] = resto.get(k, 0) + v
            continue
        for queda, pol in ((2, N[i-1]), (1, -L[i-1])):
            for (d, *outros), c in pol.items():
                assert not any(outros)
                h = list(k)
                h[0] += d
                h[i] -= queda
                chave = tuple(h)
                fila[chave] = fila.get(chave, 0) + v*c
    return type(f)(resto)


def quociente(p, aa, xs):
    """Expandir os quatro determinantes à mão antes de reduzir os produtos."""
    S, y1, y2, y3 = polinomios(p)
    a, b, c, d, e = aa
    a1, a2, a3, a4, a6 = 1+(a-1)*S, b*S, c*S, d*S, S+(e-1)*S**2
    X = [u*pow(1-u, -2, p)*(1-S) + x*S for u, x in zip((2, 3, 4), xs)]
    L = [a1*x+a3 for x in X]
    N = [x**3+a2*x*x+a4*x+a6 for x in X]
    x1, x2, x3 = X
    delta, eta = x2-x1, x3-x1
    R = eta*(x3-x2)*prod(l*l+4*n for l, n in zip(L, N))
    D = R*delta
    Z = 2*y1+L[0]
    A = 3*x1*x1+2*a2*x1+a4-a1*y1
    M2, M3 = y1+y2+L[1], y1+y3+L[2]
    U = Z*M2 + delta*A
    V = Z**2*U + delta**2*((3*x1+a2)*Z**2-a1*A*Z-A**2)
    B = delta*M3 + eta*(y2-y1)
    J = Z*((y2-y1)*eta**2+M3*delta**2) + A*(eta*delta**2-delta*eta**2)
    brutos = U, V, R*B, R*U*B, R**2*J
    reduzidos = tuple(reduzir(f, L, N) for f in brutos)
    for fs in (brutos, reduzidos):
        for f, limite in zip(fs, GRAUS):
            assert all(d+2*sum(h) <= limite for d, *h in f)
    assert all(d <= 15 and not any(h) for d, *h in D)
    # Um fator delta desaparece de U*W antes de multiplicar por D.
    C = x1*x1+x1*x2+x2*x2+a2*(x1+x2)+a4-a1*y1
    assert not reduzir((y2-y1)*M2 - delta*C, L, N)
    P = reduzir(U*M3 + eta*(Z*C+A*(y2-y1)), L, N)
    assert D*P == reduzidos[3]
    assert all(d+2*sum(h) <= 6 for d, *h in P)
    return D, reduzidos, P


def projetar(p, f, ys):
    """Só após redução. O tamanho K+1 é usado para comparar com as séries."""
    c = [0]*(K+1)
    for (d, *h), v in f.items():
        assert max(h) <= 1 and d <= K
        c[d] += v * prod(y for y, inclui in zip(ys, h) if inclui)
    return tuple(x % p for x in c)


def expressoes(valores):
    U, V, W, T = valores
    return U, V, W, U*W, T


def pesos(ys, ramos):
    """Os oito pesos de interpolação sem a potência comum de D."""
    pares = []
    for y, par in zip(ys, ramos):
        a, b = (ponto[1] for ponto in par)
        q = (y-b)*(a-b)**-1
        pares.append((q, 1-q))
    return tuple(prod(t) for t in product(*pares))


def comparar(p, corte, aa, xs):
    Dpol, numeradores, P = quociente(p, aa, xs)
    a, escala, t, ramos = series.familia(p, K, aa, xs)
    positivos = [par[0] for par in ramos]
    dif = prod(v[0]-u[0] for u, v in combinations(positivos, 2))

    def discriminante(c1, c3):
        return dif*prod((2*y+c1*x+c3)**2 for x, y, _ in positivos)

    D, fixo = discriminante(a[0], a[2]), discriminante(aa[0], aa[2])
    assert D == projetar(p, Dpol, (0, 0, 0)) and D[0]
    D1 = sum(D) % p
    a1, a2, a3, a4, a6 = aa
    L = [a1*x+a3 for x in xs]
    N = [x**3+a2*x*x+a4*x+a6 for x in xs]
    raiz = ORDENADAS[p]
    assert all((y*y+l*y-n) % p == 0 for y, l, n in zip(raiz, L, N))
    assert D1 == prod(l*l+4*n for l, n in zip(L, N))*prod(
        y-x for x, y in combinations(xs, 2)) % p != 0
    destinos = [(y, (-l-y) % p) for y, l in zip(raiz, L)]

    por_ramo = []
    for pontos in product(*ramos):
        theta = tuple(series.via_theta(v, pontos, escala, t) for v in INDICES)
        det = tuple(series.via_determinante(v, pontos, a, False) for v in INDICES)
        assert theta == det
        por_ramo.append(expressoes(theta))

    F = series.anel(p, 0)
    precoces = [0]*5
    d_fixo = d_fixo_fim = separados = 0
    grau_produto = -1
    sem_limpar = [0]*5
    graus = [-1]*5
    exemplo = None
    for ys in product(*destinos):
        w = pesos(ys, ramos)
        assert len(por_ramo) == len(w) == len(RAMOS) and sum(w) == t**0
        H = [sum(q*h for q, h in zip(w, coluna)) for coluna in zip(*por_ramo)]
        G = [D**e*h for e, h in zip(EXPOENTES, H)]
        pontos = tuple((F(x), F(y), None) for x, y in zip(xs, ys))
        diretos = expressoes(series.via_determinante(
            v, pontos, tuple(map(F, aa)), False) for v in INDICES)
        for i, (e, g, f, direto) in enumerate(zip(EXPOENTES, G, numeradores, diretos)):
            assert g == projetar(p, f, ys), (p, ys, i)
            assert not any(g[GRAUS[i]+1:])
            graus[i] = max(graus[i], max((j for j, c in enumerate(g) if c), default=-1))
            inv = pow(D1, -e, p)
            assert sum(g)*inv % p == direto[0], (p, ys, i)
            curto = sum(g[:corte+1])*inv % p
            precoces[i] += curto != direto[0]
            if e:
                alterado = fixo**e * H[i]
                d_fixo += alterado != g
                d_fixo_fim += sum(alterado)*inv % p != direto[0]
                sem_limpar[i] += sum(H[i]) % p != direto[0]
            if i == 4 and ys == raiz:
                exemplo = (curto, direto[0])
        assert H[3] == projetar(p, P, ys) and not any(H[3][7:])
        assert sum(H[3][:7]) % p == diretos[3][0]
        grau_produto = max(grau_produto, max((j for j, c in enumerate(H[3]) if c), default=-1))
        erro = G[0]*G[2]-G[3]
        separados += any(erro)
        assert sum(erro) % p == 0
    assert d_fixo == 24 and d_fixo_fim and sum(sem_limpar) and separados == 8 and sum(precoces)
    print(f"p={p} D(1)={D1} graus={graus} K_curto={corte} falhas_corte={precoces} "
          f"falhas_D_fixo={d_fixo}/24 falhas_D_fixo_fim={d_fixo_fim}/24 falhas_sem_limpar={sem_limpar} "
          f"produtos_separados_diferentes={separados}/8 grau_UW_sem_D={grau_produto} T_curto_exato={exemplo}")
    return sum(precoces), d_fixo, d_fixo_fim, sum(sem_limpar), separados


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O para manter as verificações.")
    resultados = [comparar(*caso) for caso in CASOS]
    m = len(CASOS)*len(RAMOS)
    n = m*len(GRAUS)
    print(f"K={K} theta=determinante {m*len(INDICES)} séries | "
          f"interpolação=quociente {n} polinômios, {n*(K+1)} coeficientes | "
          f"S=1 {n} valores conferidos")
    print(f"produto UW sem D (grau <= 6) {m} polinômios e valores conferidos")
    print("controles corte=%d D_fixo=%d D_fixo_fim=%d sem_limpar=%d produtos_separados=%d" %
          tuple(map(sum, zip(*resultados))))
