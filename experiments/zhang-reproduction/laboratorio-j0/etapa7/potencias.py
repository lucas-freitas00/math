#!/usr/bin/env python3
"""Produtos U^r W^s em quatro famílias de Weierstrass. Ver potencias.md."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "etapa6"))
import interpolacao as ip

PARES = tuple((r, s) for r in (1, 2, 3) for s in range(2, 2*r+4))
INDICES = (2, -1, 0), (1, 1, -1)


def avaliar(p, coefs, h):
    return sum(c*pow(h, i, p) for i, c in enumerate(coefs)) % p


def exato(p, aa, xs):
    """Duas formas de calcular o mesmo numerador no anel livre sobre F_p[S]."""
    S, y1, y2, y3 = ip.polinomios(p)
    a, b, c, f, g = aa
    a1, a2, a3, a4, a6 = 1+(a-1)*S, b*S, c*S, f*S, S+(g-1)*S**2
    X = [u*pow(1-u, -2, p)*(1-S) + x*S for u, x in zip((2, 3, 4), xs)]
    L = [a1*x+a3 for x in X]
    N = [x**3+a2*x*x+a4*x+a6 for x in X]

    def red(pol):
        return ip.reduzir(pol, L, N)

    def pot(pol, n):
        acc = pol**0
        for _ in range(n):
            acc = red(acc*pol)
        return acc

    x1, x2, x3 = X
    delta, eta = x2-x1, x3-x1
    d, Z = y2-y1, 2*y1+L[0]
    M, M3 = y1+y2+L[1], y1+y3+L[2]
    A = 3*x1*x1 + 2*a2*x1 + a4 - a1*y1
    H = x2+2*x1+a2
    C = A + delta*H
    U, B = red(Z*M+delta*A), delta*M3+eta*d
    Q = red(M*M3+eta*C)
    assert not red(d*M-delta*C)
    assert U == red(M**2-a1*delta*M-H*delta**2)
    assert red(M*B) == delta*Q
    V = red(C*C-a1*C*d-H*d*d)
    assert red(U*d*d) == delta**2*V
    P1 = red(U*M3+eta*(Z*C+A*d))
    P2 = red(Q**2-a1*Q*B-H*B**2)
    assert P2 == red(U*M3**2+2*eta*M3*(Z*C+A*d)+eta**2*V)
    assert P1 == red((M-a1*delta)*Q-delta*H*B)
    assert red(U*B) == delta*P1 and red(U*B**2) == delta**2*P2
    assert red(P1**2) == red(U*P2)

    # Colisão de x1 e x2. Avaliar em S=h sem escolher raízes Y_i.
    def fibra(pol):
        return type(S)({(0, i, j, k): v for (i, j, k), v in
                        em_h(pol).items() if v})

    def em_h(pol):
        res = {}
        for (l, *e), v in pol.items():
            k = tuple(e)
            res[k] = (res.get(k, 0)+v*pow(h, l, p)) % p
        return res

    def escalar(pol):
        assert all(not any(e) for _, *e in pol)
        return fibra(pol).get((0, 0, 0, 0), 0)

    h = -delta[0, 0, 0, 0]*pow(delta[1, 0, 0, 0], -1, p) % p
    assert h not in (0, 1) and not fibra(delta) and escalar(eta)
    E = escalar(L[0]**2+4*N[0])
    assert pow(E, (p-1)//2, p) == p-1
    F = 3*x1*x1+2*a2*x1+a4
    psi = escalar((3*x1+a2)*(L[0]**2+4*N[0])-F**2-a1*L[0]*F+a1**2*N[0])
    assert psi

    def anti(pol):
        # Y2 = -Y1-L1 na base multilinear em S=h.
        return fibra(red(sum(v*y1**i*(-y1-L[0])**j*y3**k
                             for (_, i, j, k), v in fibra(pol).items())))

    assert anti(B) == fibra(-eta*Z)
    assert anti(P2) == fibra(-psi*eta**2)

    nums = {}
    for r, s in PARES:
        k = max(0, s-2*r)
        t, u = divmod(s-k, 2)
        num = red(pot(U, r-t-u) * pot(P2, t) * pot(P1, u) * pot(B, k))
        assert red(pot(U, r)*pot(B, s)) == delta**(s-k)*num
        assert all(j+2*sum(e) <= 4*r+2*s+k for j, *e in num)
        if k:
            assert anti(num) and anti(num) == fibra(red((-psi*eta**2)**r*(-eta*Z)**k))
        nums[r, s] = num
    return nums, h, E, psi, escalar(L[0]), escalar(eta)


def comparar(p, aa, xs):
    nums, h, E, psi, lh, eh = exato(p, aa, xs)
    a, escala, t, ramos = ip.series.familia(p, ip.K, aa, xs)
    delta = ramos[1][0][0] - ramos[0][0][0]
    assert delta[0] and not any(delta[2:]) and avaliar(p, delta, h) == 0
    d1 = (xs[1]-xs[0]) % p
    assert d1 and sum(delta) % p == d1
    valores = []
    for ramo in product(*ramos):
        U, W = (ip.series.via_theta(v, ramo, escala, t) for v in INDICES)
        valores.append({(r, s): U**r*W**s for r, s in PARES})

    F = ip.series.anel(p, 0)
    a1, _, a3, _, _ = aa
    escolhas = [(y, (-a1*x-a3-y) % p) for x, y in zip(xs, ip.ORDENADAS[p])]
    assert all(y != z for y, z in escolhas)
    graus = [-1, -1]
    polos = erros = teste2 = 0
    perdas = [0, 0, 0]
    for ys in product(*escolhas):
        pontos = tuple((F(x), F(y), None) for x, y in zip(xs, ys))
        U, W = (ip.series.via_determinante(v, pontos, tuple(map(F, aa)), False)[0]
                for v in INDICES)
        pesos = ip.pesos(ys, ramos)
        for r, s in PARES:
            k = max(0, s-2*r)
            serie = sum(q*w[r, s] for q, w in zip(pesos, valores))
            num = delta**k*serie
            assert num == ip.projetar(p, nums[r, s], ys)
            assert not any(num[4*r+2*s+k+1:])
            fim = pow(U, r, p)*pow(W, s, p) % p
            assert sum(num)*pow(d1, -k, p) % p == fim
            if r == 1 and s in (2, 3):
                graus[s-2] = max(graus[s-2], max((i for i, v in enumerate(num) if v), default=-1))
                if s == 2:
                    assert sum(serie[:9]) % p == fim
                    teste2 += 1
            if k:
                # Projetar o idempotente da antidiagonal em S=h.
                z1, z2 = (2*y+lh for y in ys[:2])
                par = pow(E, k//2-1, p)*(E-z1*z2) if k%2 == 0 else pow(E, k//2, p)*(z1-z2)
                previsto = pow(-eh*eh*psi, r, p)*pow(-eh, k, p)*par*pow(2, -1, p) % p
                resto = avaliar(p, num, h)
                assert previsto == resto
                if not resto:
                    perdas[k-1] += 1
                    assert p == 103 and k%2 and ys[0] == ys[1] == 76
                    # Zero simples do numerador nesta projeção.
                    assert avaliar(p, [i*num[i] for i in range(1, len(num))], h)
                polos += resto != 0
                # Remover uma potência de delta. Erro da cauda geométrica.
                curto = sum(serie*delta**(k-1))*pow(d1, 1-k, p) % p
                assert (fim-curto) % p == resto*pow(h, -ip.K-1, p)*pow(d1, -k, p) % p
                erros += curto != fim
    assert perdas == ([6, 0, 6] if p == 103 else [0, 0, 0])
    print(f"p={p} h={h} E1={E} psi3={psi} graus_UW2_deltaUW3={graus} "
          f"UW2_corte8={teste2}/8 polos_projetados={polos}/72 perdas_por_k={perdas} erros_sem_um_delta={erros}/72")
    return polos, erros


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O para manter as verificações.")
    resultados = [comparar(p, a, x) for p, _, a, x in ip.CASOS]
    assert max(4*r+2*s+max(0, s-2*r) for r, s in PARES) <= ip.K
    m = len(ip.CASOS)*len(PARES)
    n = m*len(ip.RAMOS)
    op = len(ip.CASOS)*sum(s > 2*r for r, s in PARES)
    print(f"pares={len(PARES)} reducoes={m} polos_exatos_base={op} projecoes={n} "
          f"coeficientes={n*(ip.K+1)} valores_finais={n}")
    print(f"polos_projetados={sum(v for v, _ in resultados)} "
          f"erros_sem_um_delta={sum(e for _, e in resultados)} controles={op*len(ip.RAMOS)}")
