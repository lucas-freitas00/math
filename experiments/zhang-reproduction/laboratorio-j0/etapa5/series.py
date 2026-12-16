#!/usr/bin/env python3
"""Comparação exata das identidades (3.5) e (5.9) em famílias pequenas.

Python 3.10+. Reconstrução independente. Os parâmetros são dados do ensaio
run_attach3.py de E. Nakamura (1fb2743). Contexto e limites em series.md.
"""
from itertools import combinations, permutations, product
from math import prod

# p, grau K de truncamento, coeficientes a_i e abscissas já selecionadas.
CASOS = (
    (101, 8,  (3, 7, 11, 5, 13), (63, 78, 68)),
    (257, 8,  (5, 3, 17, 9, 11), (152, 80, 195)),
    (103, 10, (1, 2, 3, 4, 7),   (80, 31, 101)),
)
INDICES = (
    (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1),
    (0, 1, 1), (1, -1, 0), (1, 0, -1), (-1, 1, 0), (2, 0, 0),
    (0, 2, 0), (0, 0, 2), (2, -1, 0), (-2, 1, 0), (0, -2, 1),
    (1, 1, 1), (1, 1, -1), (2, 1, -1), (-1, -1, 1), (2, 2, 0), (3, -1, 0),
)
FALHAM_NO_CONTROLE = {
    (2, -1, 0), (-2, 1, 0), (0, -2, 1), (2, 1, -1), (2, 2, 0), (3, -1, 0),
}


def anel(p, K):
    """Aritmética em F_p[S]/(S^(K+1)). Uma inversão exige termo constante unitário."""
    class Serie(tuple):
        def __new__(cls, x):
            if isinstance(x, int):
                return tuple.__new__(cls, (x % p,) + (0,) * K)
            r = tuple.__new__(cls, (a % p for a in x))
            assert len(r) == K+1
            return r

        def __add__(u, v):
            if isinstance(v, int):
                v = Serie(v)
            return Serie(a+b for a, b in zip(u, v))

        __radd__ = __add__

        def __neg__(u):
            return Serie(-a for a in u)

        def __sub__(u, v):
            return u + (-v)

        def __rsub__(u, v):
            return (-u) + v

        def __mul__(u, v):
            if isinstance(v, int):
                return Serie(a*v for a in u)
            c = [0] * (K+1)
            for i, a in enumerate(u):
                if a:
                    for j in range(K+1-i):
                        c[i+j] += a*v[j]
            return Serie(c)

        __rmul__ = __mul__

        def inversa(u):
            c = [pow(u[0], -1, p)]
            for i in range(1, K+1):
                c.append((-c[0] * sum(a*b for a, b in zip(u[1:], reversed(c)))) % p)
            return Serie(c)

        def __pow__(u, n):
            if n < 0:
                return u.inversa()**(-n)
            if n == 0:
                return Serie(1)
            if n == 1:
                return u
            t = (u*u)**(n//2)
            return t*u if n % 2 else t
    return Serie


def mudanca(a, S, K):
    """Coeficientes de Tate pela soma de divisores. Resolve o sistema triangular."""
    a1, a2, a3, a4, a6 = a
    zero, um = 0*S, S**0
    somas = {j: [sum(d**j for d in range(1, i+1) if i % d == 0)
                  for i in range(1, K+1)] for j in (3, 5)}

    def residuo():
        potencias = [t**i for i in range(1, K+1)]
        c4 = -5 * sum(c*x for c, x in zip(somas[3], potencias))
        c6 = -sum(((5*u+7*v)//12)*x for u, v, x in zip(somas[3], somas[5], potencias))
        return (a1+2*w-g, a2-w*a1+3*r-w**2, a3+r*a1+2*z,
                a4-w*a3+2*r*a2-(z+r*w)*a1+3*r**2-2*w*z-g**4*c4,
                a6+r*a4+r**2*a2+r**3-z*a3-r*z*a1-z**2-g**6*c6)

    g, w, r, z, t = um, zero, zero, zero, zero
    for i in range(1, K+1):
        e1, e2, e3, e4, e6 = (x[i] for x in residuo())
        dt = -e6
        dz = e4+5*dt
        dr = -e3-2*dz
        dw = e2+3*dr
        dg = e1+2*dw
        g, w, r, z, t = (x+d*S**i for x, d in zip((g, w, r, z, t), (dg, dw, dr, dz, dt)))
    assert not any(map(any, residuo()))
    return g, r, t


def familia(p, K, aa, xs):
    F = anel(p, K)
    S = F((0, 1) + (0,)*(K-1))
    a1, a2, a3, a4, a6 = aa
    a = (1+(a1-1)*S, a2*S, a3*S, a4*S, S+(a6-1)*S**2)
    g, r, t = mudanca(a, S, K)
    a1, a2, a3, a4, a6 = a
    termos = [t**k * (1-t**k)**-1 for k in range(1, K+1)]

    def levantar(f, inicial, derivada):
        h = F(inicial)
        inv = pow(derivada, -1, p)
        for i in range(1, K+1):
            h -= f(h)[i] * inv * S**i
        assert not any(f(h))
        return h

    def X(U):
        return U*(1-U)**-2 + sum(k*q*(U**k+U**(-k)-2) for k, q in enumerate(termos, 1))

    ramos = []
    for u, alvo in zip((2, 3, 4), xs):
        xi = F(u*pow(1-u, -2, p))
        eta = u**2 * pow(1-u, -3, p)
        x = xi+(alvo-xi)*S
        L = a1*x+a3
        N = x**3+a2*x**2+a4*x+a6
        y = levantar(lambda h: h*(h+L)-N, eta, 2*eta+xi[0])
        U = levantar(lambda h: g**2*X(h)+r-x, u, (1+u)*pow(1-u, -3, p))
        dX = U*(1+U)*(1-U)**-3 + sum(k*k*q*(U**k-U**(-k)) for k, q in enumerate(termos, 1))
        assert g**3*dX == 2*y+L
        ramos.append(((x, y, U), (x, -y-L, U**-1)))
    return a, g*prod((1-t**k)**3 for k in range(1, K+1)), t, ramos


def via_theta(v, pontos, escala, t):
    """Emparelha os expoentes -k e k+1 com a mesma potência triangular de t."""
    def th(z):
        return sum((-1)**k * t**(k*(k+1)//2) * (z**(-k)-z**(k+1))
                   for k in range(len(t)) if k*(k+1)//2 < len(t))

    U = [q[2] for q in pontos]
    A = [m*(2*m-sum(v)) for m in v]
    pares = [(i, j, v[i]*v[j]) for i, j in combinations(range(3), 2) if v[i]*v[j]]
    D = sum(A) + sum(e for _, _, e in pares)
    G = prod(th(z)**e for z, e in zip(U, A) if e)
    G *= prod(th(U[i]*U[j])**e for i, j, e in pares)
    Z = prod(z**e for z, e in zip(U, v))
    return escala**(D-1) * prod(z**(m*(m-1)//2) for z, m in zip(U, v)) * th(Z) * G**-1


def determinante(M, n):
    """Leibniz no menor principal de ordem n <= 4, sem divisão nem pivoteamento."""
    total = 0
    for perm in permutations(range(n)):
        sinal = (-1)**sum(i > j for i, j in combinations(perm, 2))
        total += sinal * prod(M[i][j] for i, j in enumerate(perm))
    return total


def via_determinante(v, pontos, a, cancelar, exigir_unidades=False):
    a1, a2, a3, a4, _ = a
    n = sum(map(abs, v))
    assert 1 <= n <= 4 and max(map(abs, v)) <= 3
    M = []
    fator = a1**0
    for i, vi in enumerate(v):
        if not vi:
            continue
        x, y, _ = pontos[i]
        m, s = abs(vi), (1 if vi > 0 else -1)
        L = a1*x+a3
        b0 = y if s == 1 else -y-L
        Z = 2*b0+L
        fator *= Z**(m*(m-1)//2) * s**(m*(n+sum(map(abs, v[i+1:]))))
        for j in range(i+1, len(v)):
            if vi*v[j] > 0:
                fator *= (pontos[j][0]-x)**(-vi*v[j])
        M.append((1, x, b0, x*x))
        if m >= 2:
            # Controle negativo: cancelar Z com o seu inverso e reter apenas s.
            mult = s if cancelar else Z**-1
            b1 = (3*x*x+2*a2*x+a4-a1*b0)*mult
            M.append((0, 1, b1, 2*x))
            if m == 3:
                b2 = (3*x+a2-a1*b1-b1*b1)*mult
                M.append((0, 0, b2, 1))
    if exigir_unidades:
        for k in range(2, n):
            assert determinante(M, k)[0]  # Só no lote original.
    return determinante(M, n)*fator


def controle_zero():
    """A relação nodal 3² = 9 produz um zero imune à escolha de sinal."""
    F = anel(101, 0)
    a = (F(1), F(0), F(0), F(0), F(0))
    pontos = tuple((u*(1-u)**-2, u**2*(1-u)**-3, u) for u in map(F, (3, 9, 4)))
    v = (2, -1, 0)
    theta = via_theta(v, pontos, F(1), F(0))
    antigo = via_determinante(v, pontos, a, True)
    novo = via_determinante(v, pontos, a, False)
    assert antigo == F(14) and novo == theta == F(0)
    print(f"controle nodal p=101 u=(3,9) | cancelado={antigo[0]} | divisao=theta={theta[0]}")


def discriminante_colunas(p, K, aa, xs, ramos):
    """Verificação separada de D(S). Não entra na comparação de W_v."""
    # Cada E_i tem grau <=4 e cada diferença de abscissas tem grau <=1.
    F = anel(p, 15)
    S = F([0, 1] + [0]*14)
    a1, a2, a3, a4, a6 = aa
    X = [u*pow(1-u, -2, p)*(1-S)+x*S for u, x in zip((2, 3, 4), xs)]
    def E(x):
        L = (1+(a1-1)*S)*x + a3*S
        N = x**3 + a2*S*x*x + a4*S*x + S + (a6-1)*S**2
        return L**2 + 4*N
    D = prod(E(x) for x in X) * prod(y-x for x, y in combinations(X, 2))
    R = anel(p, K)
    T = R([0, 1]+[0]*(K-1))
    positivos = [par[0] for par in ramos]
    dif = prod(q[0]-r[0] for r, q in combinations(positivos, 2))
    def compor(c1, c3):
        return dif*prod((2*y+c1*x+c3)**2 for x, y, _ in positivos)
    fixo = compor(a1, a3)
    variavel = compor(1+(a1-1)*T, a3*T)
    assert variavel == D[:K+1] and fixo[0] != D[0]
    fim = prod((a1*x+a3)**2 + 4*(x**3+a2*x*x+a4*x+a6) for x in xs)
    fim *= prod(y-x for x, y in combinations(xs, 2))
    assert sum(D) % p == fim % p != 0 and D[0]
    assert sum(variavel) % p != fim % p
    print(f"D p={p} S=0 fixo={fixo[0]} familia={D[0]} "
          f"S=1 truncado={sum(variavel)%p} exato={sum(D)%p}")


def comparar(p, K, aa, xs):
    a, escala, t, ramos = familia(p, K, aa, xs)
    discriminante_colunas(p, K, aa, xs, ramos)
    erros = [0]*4
    linhas = 0
    diferencas = 0
    for ramo, pontos in enumerate(product(*ramos)):
        for v in INDICES:
            theta = via_theta(v, pontos, escala, t)
            antigo = via_determinante(v, pontos, a, True, exigir_unidades=True)
            novo = via_determinante(v, pontos, a, False, exigir_unidades=True)
            # Controle de prefator: aplicar o sinal outra vez em cada Z_i.
            sinal = (-1)**sum(abs(m)*(abs(m)-1)//2 for m in v if m < 0)
            for i, valor in enumerate((antigo, antigo*sinal, novo*sinal, novo)):
                erros[i] += valor != theta
            linhas += 1
            diferencas += sum(x != y for x, y in zip(antigo, theta))
            assert (antigo[0] != theta[0]) == (v in FALHAM_NO_CONTROLE)
            assert novo == theta, (p, ramo, v, novo, theta)
            if p == 101 and ramo == 0 and v == (2, -1, 0):
                assert antigo[0] == 20 and novo[0] == 82
                print(f"p=101 (+++) v={v} | cancelado={antigo} | divisao=theta={theta}")
    assert linhas == 168 and erros == [48, 48, 16, 0]
    print(f"p={p} K={K} series={linhas} coeficientes={linhas*(K+1)} "
          f"falhas[original,sinal,divisao+sinal,divisao]={erros} coef_divergentes_original={diferencas}")
    return linhas, linhas*(K+1), diferencas


def ensaio_j0(p, b, K, alvos):
    """Outro corpo e todos os índices assinados suportados pela base 1,x,y,x²."""
    assert all((y*y-x**3-b) % p == 0 and 2*y % p for x, y in alvos)
    xs = tuple(x for x, y in alvos)
    assert len(set(xs)) == 3
    a, escala, t, ramos = familia(p, K, (0, 0, 0, 0, b), xs)
    indices = [v for v in product(range(-3, 4), repeat=3) if 0 < sum(map(abs, v)) <= 4]
    linhas = erros = zeros = 0
    for ramo, pontos in enumerate(product(*ramos)):
        for v in indices:
            theta = via_theta(v, pontos, escala, t)
            antigo = via_determinante(v, pontos, a, True)
            novo = via_determinante(v, pontos, a, False)
            assert novo == theta, (p, ramo, v, novo, theta)
            linhas += 1
            erros += antigo != theta
            if theta[0] == 0:
                assert tuple(map(abs, v)) == (2, 0, 1)
                assert theta[1] != 0 and antigo[0] != 0
                zeros += 1
    assert len(indices) == 122 and linhas == 976 and erros == 720 and zeros == 16
    print(f"externo j=0 p={p} b={b} K={K} indices={len(indices)} series={linhas} "
          f"coeficientes={linhas*(K+1)} constantes_nulas={zeros} falhas[cancelamento,divisao]=[{erros}, 0]")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O para manter as verificações.")
    controle_zero()
    testes = [comparar(*caso) for caso in CASOS]
    print("total series=%d coeficientes=%d coef_divergentes_original=%d" %
          tuple(map(sum, zip(*testes))))
    ensaio_j0(43, 2, 7, ((4, 18), (8, 16), (13, 7)))
    ensaio_j0(1303, 7, 10, ((1, 201), (2, 620), (5, 461)))
