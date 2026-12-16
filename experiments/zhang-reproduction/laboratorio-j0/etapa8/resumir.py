"""Valida a grade inteira e calcula quartis em ns por trio a partir dos tempos brutos."""
import csv
from itertools import product
from pathlib import Path
from statistics import quantiles
import sys

BITS = range(12, 31, 3)
R = (1, 2, 4, 8, 16, 32)
K = {"D": 38, "delta": 10, "P2": 8, "P2_controle": 10}
GRADE = list(product(BITS, R, K))


def exigir(ok, onde):
    if not ok:
        raise ArithmeticError(onde)


def ler(arquivo):
    with arquivo.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            yield {k: (v if k == "metodo" else int(v)) for k, v in row.items()}


def selo(valores):
    s = 0
    for v in valores:
        s = (s*1000003 + v) % (1 << 64)
    return s


def bases(t):
    """Avaliação direta em S=1 e líderes obtidos no infinito."""
    p = t["p"]
    x, z, w = (t[f"x{i}"] for i in (1, 2, 3))
    y, v, u = (t[f"y{i}"] for i in (1, 2, 3))
    a, b, c = ((X-j*pow(1-j, -2, p)) % p for X, j in zip((x, z, w), (2, 3, 4)))
    L = a*b*c*c
    D = (a*b*c)**2 * (b-a)*(c-a)*(c-b)
    U = 2*y*(y+v) + 3*x*x*(z-x)
    W = u+y+(w-x)*(v-y)*pow(z-x, -1, p)
    exigir((L*D*U*W) % p != 0, t)
    return p, U*W**2 % p, {"D": L*D**2 % p, "delta": L*(b-a)**2 % p,
                            "P2": L % p, "P2_controle": L % p}


def conferir(pasta):
    casos = {b: [] for b in BITS}
    for t in ler(pasta / "curvas.csv"):
        casos[t["bits"]].append(bases(t))
    exigir(all(len(lote) == 32 for lote in casos.values()), "trios")
    # Referência independente para as séries inteiras nas potências 1 e 2.
    selos = {}
    for linha in (pasta / "lider.txt").read_text(encoding="utf-8").splitlines():
        if linha.startswith("selo "):
            _, b, r, m, valor = linha.split()
            selos[int(b), int(r), m] = int(valor)
    exigir(len(selos) == 42, "selos de referência")
    ops = {}
    for d in ler(pasta / "operacoes.csv"):
        b, r, m = chave = d["bits"], d["r"], d["metodo"]
        k = K[m]*r
        exigir(chave not in ops and d["casos"] == 32 and d["K"] == k, chave)
        exigir(d["grau"] == (8*r if m == "P2_controle" else k), chave)
        exigir(d["pares"] == d["densas"]*(k+1)*(k+2)//2, chave)
        exigir(d["produtos"] >= d["pares"] > 0 and d["pico_bytes"] > 0, chave)
        exigir(d["selo_final"] == selo(pow(v, r, p) for p, v, _ in casos[b]), chave)
        exigir(d["selo_lider"] == selo(pow(l[m], r, p) for p, _, l in casos[b]), chave)
        if r <= 2:
            exigir(d["selo_serie"] == selos[b, r, "P2" if m == "P2_controle" else m], chave)
        ops[chave] = d
    exigir(ops.keys() == set(GRADE), "operações")
    for b, r in product(BITS, R):
        exigir(ops[b, r, "P2"]["selo_serie"] == ops[b, r, "P2_controle"]["selo_serie"], (b, r))
    return ops


def medir(pasta, ops, threads):
    tempos = {c: {} for c in GRADE}
    for t in ler(pasta / f"tempos{threads}.csv"):
        c = t["bits"], t["r"], t["metodo"]
        j = t["rodada"]
        exigir(t["threads"] == threads and j not in tempos[c], (threads, j, c))
        exigir(t["lotes"] == max(1, 256//ops[c]["K"]) and t["ns"] > 0, c)
        exigir(t["selo_final"] == ops[c]["selo_final"], c)
        tempos[c][j] = t["ns"] / (32*t["lotes"])
    for c in GRADE:
        exigir(tempos[c].keys() == set(range(1, 8)), (threads, c))
        q = quantiles(tempos[c].values(), n=4, method="inclusive")
        d = ops[c]
        yield [threads, *c, *(f"{v:.3f}" for v in q), f'{d["produtos"]/32:.3f}', d["pico_bytes"]]


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Uso: resumir.py registros [pasta_de_novos_tempos]")
    dados = conferir(Path(sys.argv[1]))
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow("threads bits r metodo p25_ns mediana_ns p75_ns produtos_por_trio pico_bytes".split())
    for equipe in (1, 9):
        saida.writerows(medir(Path(sys.argv[-1]), dados, equipe))
