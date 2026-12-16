"""Certificados de frobenius.md. Só usa a biblioteca padrão do Python 3.9+."""
from itertools import permutations
from math import comb, isqrt

# Coeficientes em ordem crescente.
H3 = (1, 2, 4, 2)
H5 = (3, 7, 11, 3, 2, 1)
F = (1, 0, 0, -4)
TESTEMUNHAS = {
    31: (((-6, 1), (-13, 8, 1)), (H5,)),
    73: (((-36, 1, 2, 1),), ((6, 1), (32, 1), (-10, 1), (-30, -26, 1))),
    47: (((-23, 1, 2, 1),), ((22, 1), (-13, 1), (11, 23, -7, 1))),
    101: (((18, 1), (41, 1), (44, 1)), (H5,)),
    63707587: (
        tuple((-z, 1) for z in (45877906, 44640613, 36896653)),
        tuple((-z, 1) for z in (61656625, 57794460, 29280202, 26002988, 16388484)),
    ),
}


def resultante(a, b):
    """Determinante de Sylvester por eliminação inteira de Bareiss."""
    m, n = len(a) - 1, len(b) - 1
    mat = [[0]*i + list(reversed(c)) + [0]*(k-i-1)
           for c, k in ((a, n), (b, m)) for i in range(k)]
    sinal = anterior = 1
    for i, linha in enumerate(mat[:-1]):
        if not linha[i]:
            r = next((j for j in range(i+1, m+n) if mat[j][i]), None)
            if r is None:
                return 0
            mat[i], mat[r] = mat[r], mat[i]
            linha = mat[i]
            sinal *= -1
        for outra in mat[i+1:]:
            for j in range(i+1, m+n):
                num = linha[i]*outra[j] - outra[i]*linha[j]
                assert num % anterior == 0
                outra[j] = num // anterior
        anterior = linha[i]
    return sinal * mat[-1][-1]


def produto(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def resto(a, b, p):
    r = [x % p for x in a]
    while r and not r[-1]:
        r.pop()
    while len(r) >= len(b):
        k = len(r) - len(b)
        t = r[-1] * pow(b[-1], -1, p)
        for j, x in enumerate(b):
            r[k+j] = (r[k+j] - t*x) % p
        while r and not r[-1]:
            r.pop()
    return r


def irredutivel(g, p):
    # Um fator próprio de grau mínimo teria grau <= metade do grau de g.
    for d in range(1, (len(g)-1)//2 + 1):
        u = [1]
        for bit in bin(p**d)[2:]:
            u = resto(produto(u, u), g, p)
            if bit == "1":
                u = resto([0]+u, g, p)
        u += [0, 0]
        u[1] -= 1
        a, b = g, resto(u, g, p)
        while b:
            a, b = b, resto(a, b, p)
        if len(a) > 1:
            return False
    return True


def perfil(h, fatores, p):
    total = [h[-1]]
    ciclos = []
    for g in fatores:
        assert g[-1] == 1 and irredutivel(g, p)
        total = produto(total, g)
        chi = pow(resultante(g, F), (p-1)//2, p)
        assert chi in (1, p-1)
        ciclos.append((len(g)-1, 1 if chi == 1 else -1))
    assert len(total) == len(h) and all((x-y) % p == 0 for x, y in zip(total, h))
    return ciclos


def distribuicao(d):
    a = [0]*(d+1)
    for s in permutations(range(d)):
        r = sum(i == j for i, j in enumerate(s))
        for k in range(r+1):
            a[k] += 2**(d-r)*comb(r, k)
    return a


def main():
    if not __debug__:
        raise RuntimeError("Execute sem -O para ativar os testes.")
    for h, disc, norma, polo in ((H3, -76, 3, -27), (H5, 3**6*13921, 45**2*5, -729)):
        d = len(h)-1
        derivada = tuple(i*h[i] for i in range(1, d+1))
        assert resultante(h, derivada) == (-1)**(d*(d-1)//2)*h[-1]*disc
        assert resultante(h, F) == norma*h[-1]**3
        assert resultante(h, (-1, 0, 0, 1)) == polo
    assert resultante(H5, H3) == -513
    for p, (a, b) in TESTEMUNHAS.items():
        assert all(p % j for j in range(2, isqrt(p)+1))
        x, y = perfil(H3, a, p), perfil(H5, b, p)
        print(p, x, y)
        if p in (31, 73):
            assert ([d for d, _ in x], [d for d, _ in y]) == {
                31: ([1, 2], [5]), 73: ([3], [1, 1, 1, 2])}[p]
        if p == 47:
            assert x == [(3, 1)] and y == [(1, -1), (1, 1), (3, 1)]
        if p == 101:
            assert x == [(1, -1), (1, 1), (1, 1)] and y == [(5, 1)]
        if p == 63707587:
            assert p % 3 == 1 and pow(2, (p-1)//3, p) != 1
            assert (-4*47780690) % p == 1 and pow(47780690, (p-1)//2, p) == p-1
            assert x+y == [(1, -1)]*8
    c = produto(distribuicao(3), distribuicao(5))
    assert sum(c) == 184320 and c[-1] == 1
    assert sum(i*v for i, v in enumerate(c)) == sum(c)
    print("C -> multiplicidade", dict(zip(range(0, 17, 2), c)))


if __name__ == "__main__":
    main()
