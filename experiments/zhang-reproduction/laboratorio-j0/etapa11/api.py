"""Confere a comparação entre compilações da biblioteca com a mesma API."""
import csv
from pathlib import Path
from statistics import median, quantiles
import sys

METODOS = ("oficial", "controle", "alt1", "alt2", "alt3", "alt4")
OPTS = ("O3", "O2")
CAMPOS = ("ponto_6000_ns", "verificar_2000_ns", "completa_2000_ns")


def exigir(ok, motivo):
    if not ok:
        raise ValueError(motivo)


def ler(pasta, arq):
    with (pasta / arq).open(newline="") as f:
        yield from csv.DictReader(f)


def auditar(pasta):
    binarios = {}
    for l in ler(pasta, "binarios.csv"):
        k = l["compilacao"], l["metodo"]
        h = l["sha256_text"]
        exigir(k not in binarios and len(h) == 64 and int(h, 16) > 0, l)
        binarios[k] = h
    exigir(set(binarios) == {(o, m) for o in OPTS for m in METODOS}, "binários")
    painel = {}
    for l in ler(pasta, "api.csv"):
        o, s, m = l["compilacao"], l["serie"], l["metodo"]
        r, p = int(l["rodada"]), int(l["posicao"])
        exigir(o in OPTS and s in ("A", "B") and 1 <= r <= 12 and 1 <= p <= 6, l)
        exigir(m == METODOS[(r-1 + (p-1 if r <= 6 else 1-p)) % 6], l)
        k = o, s, r, m
        valores = [int(l[col])/n for col, n in zip(CAMPOS, (6000, 2000, 2000))]
        exigir(k not in painel and min(valores) > 0, l)
        painel[k] = valores
    exigir(len(painel) == 288, "painel")
    for o in OPTS:
        exigir(binarios[o, "controle"] == binarios[o, "oficial"], o)
        print(f"{o}, controle com .text idêntico, 24 rodadas por método")
        for j, coluna in enumerate(CAMPOS):
            print(coluna.split("_")[0], "ns/chamada e economia pareada em % sobre a oficial")
            for m in METODOS:
                itens = [(s, r) for s in ("A", "B") for r in range(1, 13)]
                ns = [painel[o, s, r, m][j] for s, r in itens]
                x = [100*(1-t/painel[o, s, r, "oficial"][j]) for t, (s, r) in zip(ns, itens)]
                a, b, c = quantiles(x, method="inclusive")
                print(f"{m} ns={median(ns):.3f} economia={b:.3f} [{a:.3f}, {c:.3f}] "
                      f"A={median(x[:12]):.3f} B={median(x[12:]):.3f} "
                      f"vitorias={sum(z > 0 for z in x)}/24")


if __name__ == "__main__":
    auditar(Path(sys.argv[1]))
