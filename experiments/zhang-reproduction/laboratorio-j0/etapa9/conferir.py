"""Verificação independente em uma base de radicais. Não levanta séries."""
from collections import defaultdict
import csv
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import exigir, ler, parametros

UM = (1, 0, 0, 0, 0, 0, 0, 0)


def somar_selo(anterior, valor):
    return (1000003*anterior+valor) % (1 << 64)


def conferir_trio(d, casos, selos):
    p = d["p"]
    xs = [d[f"x{i}"] for i in range(1, 4)]
    ys = [d[f"y{i}"] for i in range(1, 4)]
    S = 2+(xs[0]+xs[2]) % (p-2)
    xi = [u*pow(1-u, -2, p) % p for u in (2, 3, 4)]
    x = [(u+(v-u)*S) % p for u, v in zip(xi, xs)]
    a1 = (1-S) % p
    a6 = (S+6*S**2) % p
    L = [a1*v % p for v in x]
    E = [(l*l+4*(v**3+a6)) % p for v, l in zip(x, L)]

    # Para um subconjunto I, o monômio Z_I é o produto sobre i em I.
    def monomios(base):
        return [prod(v for j, v in enumerate(base) if m & (1 << j)) % p for m in range(8)]

    quadrados = monomios(E)
    pesos = monomios([2*y+l for y, l in zip(ys, L)])

    def mult(a, b):
        t = [0]*8
        for i, v in enumerate(a):
            if v:
                for j, w in enumerate(b):
                    if w:
                        t[i ^ j] += v*w*quadrados[i & j]
        return tuple(v % p for v in t)

    def esc(c, a=UM):
        return tuple(v*c % p for v in a)

    def soma(*vetores):
        return tuple(sum(t) % p for t in zip(*vetores))

    def phi(a):
        return sum(v*y for v, y in zip(a, pesos)) % p

    meio = pow(2, -1, p)
    y1, y2, y3 = [esc(meio, soma(esc(-L[i]), tuple(int(j == (1 << i)) for j in range(8))))
                  for i in range(3)]
    delta, eta = x[1]-x[0], x[2]-x[0]
    M = soma(y1, y2, esc(L[1]))
    M3 = soma(y1, y3, esc(L[2]))
    B = soma(esc(delta, M3), esc(eta, soma(y2, esc(-1, y1))))
    # Identidade alternativa U=M²−a₁δM−Hδ².
    u = soma(mult(M, M), esc(-a1*delta, M), esc(-(x[1]+2*x[0])*delta**2))
    numeradores = {1: mult(u, mult(B, B))}
    for r in (2, 4, 8, 16, 32):
        numeradores[r] = mult(numeradores[r//2], numeradores[r//2])
    potencias = {0: UM, 1: u}

    def potencia(s):
        if s not in potencias:
            potencias[s] = mult(potencia(s//2), potencia(s-s//2))
        return potencias[s]

    resto = {(1, 0): M3, (2, 0): mult(M3, M3)}
    for t in (1, 2):
        resto[t, 1] = mult(resto[t, 0], B)
    for r, f in casos:
        s, t, e, _ = parametros(f)
        c = phi(mult(potencia(s), resto[t, e]))
        v, w = selos[r, f]
        selos[r, f] = somar_selo(v, phi(numeradores[r])), somar_selo(w, c)


def principal(curvas, operacoes):
    pares = defaultdict(list)
    for row in ler(operacoes):
        pares[row["r"], row["f"]].append(row)
    selos = dict.fromkeys(pares, (0, 0))
    dados = list(ler(curvas))
    exigir(len(dados) == 224, "trios")
    for d in dados:
        conferir_trio(d, pares, selos)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(("r", "f", "trios", "selo_numerador", "selo_companheira"))
    for chave, lote in sorted(pares.items()):
        exigir(len(lote) == 9, chave)
        for row in lote:
            exigir(selos[chave] == (row["selo_numerador"], row["selo_companheira"]), chave)
        w.writerow([*chave, len(dados), *selos[chave]])


if __name__ == "__main__":
    principal(*sys.argv[1:])
