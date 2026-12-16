"""Compara o modelo fechado com os dois instrumentadores. Não usa o código C++."""
import csv
from itertools import product
from pathlib import Path
import sys


def conferir(ok, exemplo):
    if not ok:
        raise ArithmeticError(exemplo)


def ler(caminho):
    with caminho.open(encoding="utf-8", newline="") as arquivo:
        for row in csv.DictReader(arquivo):
            yield {k: v if k == "metodo" else int(v) for k, v in row.items()}


def custo(m, h, b, K):
    r = 1 << h
    n = K + 1
    t = n*(n+1)//2
    if m in ("P2", "P2_controle"):
        return 10*b + 86 + 96*n + (45+8*h)*t
    c = 11*b + 73 + h + 72*n + (37+8*h)*t
    if m == "D":
        c += 125 + sum((14*2**i+1)**2 for i in range(h+1)) + (28*r+1)*(n-14*r)
    return c


def economia(h, b, K):
    return custo("delta", h, b, 10*2**h) - custo("P2", h, b, K)


def main(pasta):
    larguras = range(12, 31, 3)
    inversoes = {l: [] for l in larguras}
    for linha in ler(pasta / "curvas.csv"):
        e = linha["p"] - 2
        inversoes[linha["bits"]].append(e.bit_count()+e.bit_length()-1)
    todos = set(sum(inversoes.values(), []))
    conferir((min(todos), max(todos)) == (18, 47), todos)
    pesos = {"D": 38, "delta": 10, "P2": 8, "P2_controle": 10}
    hs = {2**h: h for h in range(6)}
    celulas = set(product(larguras, hs, pesos))
    for d in ler(pasta / "operacoes.csv"):
        l, r, m = d["bits"], d["r"], d["metodo"]
        celulas.remove((l, r, m))
        h = hs[r]
        K = pesos[m]*r
        conferir(K == d["K"] and d["casos"] == len(inversoes[l]) == 32, d)
        conferir(sum(custo(m, h, b, K) for b in inversoes[l]) == d["produtos"], d)
        red = m.startswith("P2")
        conferir(d["densas"] == 32*((39 if red else 31)+8*h), d)
        conferir(d["inversoes"] == 32*(10 if red else 11), d)
    conferir(not celulas, celulas)
    # Calcula o maior K comum a todos os b. Os extremos são suficientes por linearidade.
    limiares = {}
    print("r K_delta K_minimo K_ultimo economia_min economia_max excesso_min excesso_max")
    for r, h in hs.items():
        k = max(j for j in range(8*r, 10*r+1) if economia(h, 18, j) > 0)
        conferir(economia(h, 47, k+1) < 0, k)
        limiares[r] = k
        print(r, 10*r, 8*r, k, economia(h, 18, k), economia(h, 47, k),
              -economia(h, 47, k+1), -economia(h, 18, k+1))
    vizinhas = set(product(larguras, hs))
    for d in ler(pasta / "limiares.csv"):
        l, r = d["bits"], d["r"]
        vizinhas.remove((l, r))
        k = limiares[r]
        conferir(k == d["ultimo_K"] and d["casos"] == 32, d)
        for j, nome in enumerate(("economia", "excesso")):
            difs = [(-1)**j * economia(hs[r], b, k+j) for b in inversoes[l]]
            conferir(min(difs) == d[nome+"_min"] > 0 and max(difs) == d[nome+"_max"], d)
    conferir(not vizinhas, vizinhas)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
