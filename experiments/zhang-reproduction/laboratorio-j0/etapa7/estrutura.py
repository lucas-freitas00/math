"""Certificados finitos de estrutura.md. Aritmética fixa em F_13 e matrizes inteiras."""
from itertools import product
from math import comb

p = 13
X_FIM = (7, 8, 11)
Y_FIM = (5, 8, 5)
H = ((1, 0, 0), (2, 1, 0), (3, 2, 0), (3, 3, 1))


def exigir(condicao):
    if not condicao:
        raise ArithmeticError("Certificado inconsistente")


def matrizes(Y):
    """Confere os expoentes das três parcelas e a projeção T G T^t."""
    z = (1, 1, 0)
    T = (1, Y, Y*Y)
    saida = []
    for j, b in enumerate((1, 1, Y)):
        w = tuple(a+c for a, c in zip(H[j], H[j+1]))
        outros = [v for i, v in enumerate(H) if i not in (j, j+1)]
        termos = [(b*b-1, z), (1, w)] + [(2, v) for v in outros]
        G = {(i, k): sum(m*v[i]*v[k] for m, v in termos) for i, k in product(range(3), repeat=2)}
        linha = sum(G[i, k]*T[i]*T[k] for i, k in G)
        exigir(linha == 2*sum(sum(t*u for t, u in zip(T, h))**2 for h in H)-(Y+1)**2)
        saida.append(G[0, 1])
    exigir(saida == [33, 33, 33+Y*Y])
    return saida


def det(a):
    """Eliminação em F_13."""
    a = [list(row) for row in a]
    r = 1
    for i in range(len(a)):
        j = next((k for k in range(i, len(a)) if a[k][i] % p), None)
        if j is None:
            return 0
        if j != i:
            a[j], a[i] = a[i], a[j]
            r = -r
        r = r*a[i][i] % p
        inv = pow(a[i][i], -1, p)
        for k in range(i+1, len(a)):
            q = a[k][i]*inv % p
            a[k] = [(u-q*v) % p for u, v in zip(a[k], a[i])]
    return r


def linha(a, x, y, h, n):
    """[w^h] nas n funções de polos 0,2,3,...,n com x local igual a x+w."""
    coefs = [y]
    for i in range(1, h+1):
        rhs = comb(3, i)*x**(3-i) if i <= 3 else 0
        rec = a*coefs[i-1]+sum(coefs[j]*coefs[i-j] for j in range(1, i))
        coefs.append((rhs-rec)*pow(2*y+a*x, -1, p) % p)

    def potencia(d, i):
        return comb(d, i)*x**(d-i) if d >= i else 0

    valores = [int(h == 0)]
    for k in range(2, n+1):
        if k % 2:
            valores.append(sum(potencia((k-3)//2, h-i)*coefs[i] for i in range(h+1)) % p)
        else:
            valores.append(potencia(k//2, h) % p)
    return valores


def coeficiente(a, x, x3, y, y_op, y3, m):
    """Termo principal pelo determinante confluente em δ=x₂−x₁ para três índices."""
    A = []
    pref = 1
    for X, Y, k in zip((x, x, x3), (y, y_op, y3), m):
        A.extend(linha(a, X, Y, h, sum(m)) for h in range(k))
        pref = pref*pow(2*Y+a*X, k*(k-1)//2, p) % p
    pref = pref*pow(x3-x, -(m[0]+m[1])*m[2], p) % p
    if m == (5, 5, 0):
        # Uma potência de δ cai. A derivada das quatro primeiras linhas
        # do segundo bloco repete a próxima linha, a última dá 5 vezes [w^5].
        exigir(det(A) == 0)
        A[-1] = linha(a, x, y_op, 5, 10)
        pref = 5*pref % p
    return pref*det(A) % p


def caso(u, esperado):
    xi = [v*pow(1-v, -2, p) % p for v in u]
    exigir(len(set(xi)) == 3 and all(v not in (0, 1, p-1) for v in u))
    s = (xi[1]-xi[0])*pow(X_FIM[0]-X_FIM[1]+xi[1]-xi[0], -1, p) % p
    x, x2, x3 = [(x0*(1-s)+xf*s) % p for x0, xf in zip(xi, X_FIM)]
    a, c = (1-s) % p, (s+6*s*s) % p
    exigir(s not in (0, 1) and x == x2 != x3 and (-a**6*c-432*c*c) % p)

    def raizes(t):
        r = [v for v in range(p) if (v*v+a*t*v-t**3-c) % p == 0]
        exigir(len(r) == 2)
        return r

    R, S = raizes(x), raizes(x3)
    L, N = a*x, x**3+c
    E = (L*L+4*N) % p
    fator = (2*N-L*sum(Y_FIM[:2])-2*Y_FIM[0]*Y_FIM[1])*pow(E, -1, p) % p
    principal = 5*pow(E, 29, p)*pow(x-x3, -5, p) % p
    soma = 0
    for i, j, k in product(range(2), repeat=3):
        if i == j:
            continue  # O ramo da diagonal tem ordem de polo menor que 58.
        pontos = (a, x, x3, R[i], R[j], S[k])
        F = coeficiente(*pontos, (5, 5, 0))
        G = coeficiente(*pontos, (6, 5, 1))
        U = coeficiente(*pontos, (2, 1, 0))
        exigir((F-5*E**12) % p == (G*(x-x3)**5-E**15) % p == (U+E) % p == 0)
        exigir(F*G*U**2 % p == principal)
        peso = 1
        for ra, l, yf in zip((R, R, S), (i, j, k), Y_FIM):
            peso = peso*(yf-ra[1-l])*pow(ra[l]-ra[1-l], -1, p) % p
        soma += peso*F*G*U**2
    exigir(soma % p == principal*fator % p)
    exigir((s, x, x3, principal, fator, soma % p) == esperado)
    print(f"u={u} S={s} X={x} X3={x3} ramo={principal} peso={fator} projetado={soma % p}")


if __name__ == "__main__":
    pontos = {(x, y) for x, y in product(range(p), repeat=2) if (y*y-x**3-7) % p == 0}
    exigir(len(pontos)+1 == 7 and set(zip(X_FIM, Y_FIM)) <= pontos)
    # As duas tangentes fixas certificam 2P=(8,5), 4P=(11,5).
    for x, X in ((7, 8), (8, 11)):
        m = 3*x*x*pow(10, -1, p) % p
        exigir((m*m-2*x) % p == X and (m*(x-X)-5) % p == 5)
    for Y in (5, 7, 9, 11, 17):
        print(f"Y={Y} expoentes_12={matrizes(Y)}")
    print("F_13, Y=5, expoente 58 em delta, sem o fator externo constante")
    caso((2, 5, 3), (10, 0, 9, 8, 1, 8))
    caso((5, 2, 3), (6, 12, 7, 12, 2, 11))
    caso((6, 3, 5), (4, 7, 0, 10, 0, 0))
