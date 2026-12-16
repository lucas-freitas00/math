"""Todas as classes de curvas curtas sobre F_p, 5 <= p <= 317, sem filtrar por j."""
from concurrent.futures import ProcessPoolExecutor
import csv
from math import isqrt, lcm
import os
from pathlib import Path
import sys


def ordem(p, a, x, y, inv, n):
    """A primeira soma sucessiva que volta a O determina a ordem."""
    u, v = x, y
    for i in range(2, n+1):
        if u == x:
            if (v+y) % p == 0:
                return i
            m = (3*x*x+a)*inv[(2*y) % p] % p
        else:
            m = (v-y)*inv[(u-x) % p] % p
        u = (m*m-u-x) % p
        v = (m*(x-u)-y) % p
    raise ArithmeticError((p, a, x, y))


def campo(p):
    raizes = [[] for _ in range(p)]
    for y in range(p):
        raizes[y*y % p].append(y)
    inv = [0] + [pow(z, -1, p) for z in range(1, p)]
    escalas = [(pow(z, 4, p), pow(z, 6, p)) for z in range(1, p)]
    vistos = set()
    grupos = {}
    w = next(z for z in range(2, p) if pow(z, (p-1)//2, p) != 1)
    pares = []
    classes = pontos = 0
    candidatas = [0]*4
    totais = [0]*4
    for a in range(p):
        for b in range(p):
            if (a, b) in vistos or (4*a**3 + 27*b*b) % p == 0:
                continue
            vistos.update((a*u % p, b*v % p) for u, v in escalas)
            classes += 1
            afins = [(x, y) for x in range(p) for y in raizes[(x**3+a*x+b) % p]]
            pontos += len(afins)
            n = len(afins) + 1
            # Medição por ordens dos pontos, sem usar j, traço ou classificação.
            expoente = h = exp_comum = maior = 1
            for x, y in afins:
                e = ordem(p, a, x, y, inv, n)
                if n % e:
                    raise ValueError((p, a, b, n, e))
                expoente = lcm(expoente, e)
                if (p-1) % e == 0:
                    h += 1
                    exp_comum = lcm(exp_comum, e)
                    maior = max(maior, e)
            d = n // expoente
            if expoente % d or (p-1) % d:
                raise ValueError((p, a, b, d))

            x_traco = p-1-n
            r, resto = divmod(x_traco*x_traco, n)
            previsto = False
            if not resto:
                if not 0 <= r <= 3:
                    raise ValueError((p, a, b, r))
                candidatas[r] += 1
                totais[r] += h == n
                previsto = (r == 0 or (r in (1, 3) and a == 0) or (r == 2 and b == 0))
                if r and h != abs(x_traco)*d:
                    raise ValueError((p, a, b, r, d, h))
            grupos[a, b] = n, h, exp_comum, maior, r
            if (h == n) != previsto:
                raise ValueError((p, a, b, n, h, previsto))
    esperadas = 2*p + (4 if p % 3 == 1 else 0) + (2 if p % 4 == 1 else 0)
    if len(vistos) != p*p-p or classes != esperadas:
        raise ValueError((p, len(vistos), classes))
    # A torção por w troca (a,b) por (a w²,b w³). O primeiro par de
    # cada órbita na ordem lexicográfica é seu representante no dicionário.
    for (a, b), (n, h, _, _, r) in grupos.items():
        if h != n:
            continue
        oposta = min((a*w*w*u % p, b*w**3*v % p) for u, v in escalas)
        nt, ht, exp_t, maior_t, _ = grupos[oposta]
        anula = [4, 6, 4, 2][r]
        if (n+nt != 2*p+2 or anula % exp_t or (4*(4-r)) % ht
                or (p > 13 and ht == nt)):
            raise ValueError((p, a, b, r, nt, ht, exp_t))
        pares.append((p, a, b, n, r, *oposta, nt, ht, exp_t, maior_t))
    return (p, len(vistos), classes, pontos, *candidatas, *totais), pares


def main():
    pasta = Path(sys.argv[1])
    primos = [p for p in range(5, 318) if all(p % z for z in range(2, isqrt(p)+1))]
    trabalhadores = min(9, int(os.getenv("OMP_NUM_THREADS", "1")))
    with ProcessPoolExecutor(max_workers=trabalhadores) as pool:
        resultados = list(pool.map(campo, reversed(primos)))
    with (pasta/"classificacao.csv").open("w", newline="", encoding="ascii") as f, \
         (pasta/"pares.csv").open("w", newline="", encoding="ascii") as g:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["p", "modelos", "classes", "afins"] +
                     [f"{tipo}_{r}" for tipo in ("candidatas", "totais") for r in range(4)])
        duplas = csv.writer(g, lineterminator="\n")
        duplas.writerow(["p", "a", "b", "n", "r", "a_op", "b_op", "n_op",
                         "h_op", "expoente_comum_op", "maior_ordem_comum_op"])
        for linha, pares in reversed(resultados):
            out.writerow(linha)
            duplas.writerows(pares)


if __name__ == "__main__":
    main()
