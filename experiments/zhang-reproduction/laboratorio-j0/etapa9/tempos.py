"""Confere todos os lotes cronometrados. Emite tempos por trio e razões de medianas."""
import csv
from itertools import product
from pathlib import Path
from statistics import quantiles
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import PARES, exigir, ler, parametros
from conferir import somar_selo

FS = (256, 305, 320, 352)


def selo(curvas, f):
    s, t, e, _ = parametros(f)
    marca = 0
    for d in curvas:
        p = d["p"]
        x, y, u, v, w, z = (d[k] for k in ("x1", "y1", "x2", "y2", "x3", "y3"))
        U = (2*y*(y+v) + 3*x*x*(u-x)) % p
        B = ((u-x)*(y+z)+(w-x)*(v-y)) % p
        # Avaliação direta das duas expressões em S=1.
        a = pow(U*B*B*pow(u-x, -2, p), 32, p)
        c = pow(U, s, p)*pow(y+z, t, p)*pow(B, e, p) % p
        marca = somar_selo(somar_selo(marca, a), c)
    return marca


def resumir(pasta, curvas, serie, equipe):
    selos = {f: selo(curvas, f) for f in FS}
    blocos = {(f, *par): {} for f, par in product(FS, PARES)}
    for d in ler(pasta / f"tempo-{serie}-{equipe}.csv"):
        j, f = d["rodada"], d["f"]
        v = blocos[f, d["rota"], d["plano"]]
        exigir(d["threads"] == equipe and d["r"] == 32 and d["trios"] == len(curvas) == 56, d)
        exigir(d["selo"] == selos[f] and d["ns"] > 0 and j not in v, d)
        v[j] = d["ns"]/len(curvas)
    for chave, v in blocos.items():
        exigir(v.keys() == set(range(1, 8)), chave)
        blocos[chave] = quantiles(v.values(), n=4, method="inclusive")
    for chave, q in blocos.items():
        f = chave[0]
        base = blocos[f, "delta", "local"][1]
        yield [serie, equipe, 32, *chave, *(f"{x:.3f}" for x in q), f"{100*(1-q[1]/base):.5f}"]


if __name__ == "__main__":
    casos = [t for t in ler(sys.argv[1]) if t["trio"] <= 2]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("serie threads r f rota plano p25_ns mediana_ns p75_ns economia_delta_local_pct".split())
    for s, n in product(("a", "b"), (1, 9)):
        writer.writerows(resumir(Path(sys.argv[2]), casos, s, n))
