"""Confere graus no painel e conta os casos de queda sem o filtro de inclinações."""
import csv
from itertools import combinations, permutations
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "etapa6"))
from interpolacao import polinomios, reduzir


def exigir(condicao):
    if not condicao:
        raise ArithmeticError("falha na verificação do coeficiente líder")


def iniciais(p):
    return tuple(u*pow(1-u, -2, p) % p for u in (2, 3, 4))


def lideres(p, xs):
    a, b, c = ((x-t) % p for x, t in zip(xs, iniciais(p)))
    d = a*a*b*b*c*c*(b-a)*(c-a)*(c-b)
    g = a*b*c*c % p
    return g, g*(b-a)**2 % p, g*d*d % p


def dividir(f, d, p):
    """Divisão polinomial exata em ordem crescente. Inclui d constante."""
    exigir(d and d[-1])
    a = f.copy()
    q = [0]*(len(f)-len(d)+1)
    inv = pow(d[-1], -1, p)
    for i in reversed(range(len(q))):
        q[i] = a[i+len(d)-1]*inv % p
        for j, v in enumerate(d):
            a[i+j] = (a[i+j]-q[i]*v) % p
    exigir(not any(a))
    return q


def projetar(f, ys, p):
    """Substitui apenas depois da redução para a base multilinear."""
    out = [0]*(1+max(k[0] for k in f))
    for (k, *e), v in f.items():
        exigir(max(e) <= 1)
        out[k] = (out[k]+v*prod(y for y, j in zip(ys, e) if j)) % p
    while out and not out[-1]:
        out.pop()
    return out


def selo(coeficientes):
    s = 0
    for v in coeficientes:
        s = (s*1000003+v) % (1 << 64)
    return s


def ensaio(p, xs, ys, registrar=None):
    exigir(len(set(xs)) == 3)
    exigir(all(y and (y*y-x**3-7) % p == 0 for x, y in zip(xs, ys)))
    S, y1, y2, y3 = polinomios(p)
    x1, x2, x3 = X = [t+(x-t)*S for x, t in zip(xs, iniciais(p))]
    a = 1-S
    L = [a*x for x in X]
    N = [x**3+S+6*S**2 for x in X]
    delta = x2-x1
    R = (x3-x1)*(x3-x2)*prod(l*l+4*n for l, n in zip(L, N))
    U = (2*y1+L[0])*(y1+y2+L[1])+delta*(3*x1*x1-a*y1)
    B = delta*(y1+y3+L[2])+(x3-x1)*(y2-y1)
    # A via de conferência evita a expressão fechada de P₂.
    base = reduzir(U*B**2, L, N)
    f = base
    graus = []
    for r in (1, 2):
        com_delta = projetar(f, ys, p)
        d = projetar(delta**(2*r), (0, 0, 0), p)
        minimo = dividir(com_delta, d, p)
        resto = projetar(R**(2*r), (0, 0, 0), p)
        completo = [0]*(len(com_delta)+len(resto)-1)
        for i, u in enumerate(com_delta):
            for j, v in enumerate(resto):
                completo[i+j] = (completo[i+j]+u*v) % p
        pols = (minimo, com_delta, completo)
        for pol, l, g in zip(pols, lideres(p, xs), (8, 10, 38)):
            exigir(pol and pol[-1] and len(pol) <= g*r+1)
            exigir((pol[-1] if len(pol) == g*r+1 else 0) == pow(l, r, p))
        if registrar:
            for nome, pol in zip(("P2", "delta", "D"), pols):
                registrar(r, nome, selo(pol))
        graus.append(tuple(len(pol)-1 for pol in pols))
        if r == 1:
            f = reduzir(base*base, L, N)
    return tuple(graus)


def abscissas(p):
    quadrados = {y*y % p for y in range(1, (p+1)//2)}
    return {x for x in range(p) if (x**3+7) % p in quadrados}


def contar(p, A):
    """Todos os trios ordenados sem repetição. Custo linear em |A|."""
    xi = iniciais(p)
    n = len(A)
    t = len(A.intersection(xi))
    total = n*(n-1)*(n-2)
    zero = sum((-1)**j*comb(t, j)*prod(range(n-2, n-j+1)) for j in range(t+1))
    pares = []
    for i, j in combinations(range(3), 2):
        k = 3-i-j
        soma = 0
        for x in A:
            z = (x-xi[i]) % p
            y = (xi[j]+z) % p
            if z and y in A:
                soma += n-2-int(xi[k] in A and xi[k] not in (x, y))
        pares.append(soma)
    triplo = sum(all((x-xi[0]+t) % p in A for t in xi[1:]) for x in A if x != xi[0])
    maximos = (zero, zero-pares[0], zero-sum(pares)+2*triplo)
    falhas = tuple(total-x for x in maximos)
    for k, f in zip((0, 1, 3), falhas):
        exigir(0 <= f <= 3*(n-1)*(n-2)+k*n*(n-2))
    return total, *falhas


def main(caminho):
    campos = {}
    selos = {}
    vistos = set()
    with open(caminho, encoding="utf-8", newline="") as arq:
        for linha in csv.DictReader(arq):
            bits, p, n, indice, *coords = map(int, linha.values())
            exigir(bits == p.bit_length() and 12 <= bits <= 30)
            exigir((p, indice) not in vistos and campos.setdefault(p, n) == n)
            vistos.add((p, indice))
            def registrar(r, nome, valor):
                selos.setdefault((bits, r, nome), []).append(valor)
            exigir(ensaio(p, coords[::2], coords[1::2], registrar) == ((8, 10, 38), (16, 20, 76)))
    exigir(len(vistos) == 224 and len(campos) == 28)
    print("painel campos=28 trios=224 potencias=1,2 graus_conferidos=1344 quedas=0")

    for (bits, r, nome), marcas in sorted(selos.items()):
        exigir(len(marcas) == 32)
        print("selo", bits, r, nome, selo(marcas))

    # Casos separados do painel. E em F_1303, com y²=x³+7.
    controles = [
        ("X1=0", (2, 1, 5), (620, 201, 461)),
        ("X1=X2", (9, 985, 5), (324, 238, 461)),
        ("X1=X3", (5, 1, 293), (461, 201, 376)),
        ("X2=X3", (1, 981, 293), (201, 381, 376)),
        ("X1=X2=X3", (5, 981, 293), (461, 381, 376)),
    ]
    for nome, xs, ys in controles:
        print("controle", nome, "graus", ensaio(1303, xs, ys))

    A = abscissas(103)
    falhas = [0, 0, 0]
    for xs in permutations(A, 3):
        for j, l in enumerate(lideres(103, xs)):
            falhas[j] += int(l == 0)
    exigir(contar(103, A)[1:] == tuple(falhas))
    print("controle F103 por enumeracao", contar(103, A))
    print("bits campos trios quedas_P2 quedas_delta quedas_D")
    for bits in (12, 15, 18):
        linhas = []
        for p, n in campos.items():
            if p.bit_length() == bits:
                A = abscissas(p)
                exigir(2*len(A)+1 == n)
                linhas.append(contar(p, A))
        exigir(len(linhas) == 4)
        print(bits, len(linhas), *map(sum, zip(*linhas)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS lider.py curvas.csv")
    main(sys.argv[1])
