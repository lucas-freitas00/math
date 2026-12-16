"""Termos de duas sequências extremas e uma interna. Só usa inteiros."""
from collections import Counter
import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import custo, exigir, ler, parametros, inversao


def razao(p, q, casas=6):
    valor = (p*10**casas+q//2)//q
    return f"{valor//10**casas}.{valor%10**casas:0{casas}d}"


def gerar(curvas, operacoes):
    bs = Counter(inversao(c["p"]) for c in ler(curvas))
    medido = {(d["r"], d["f"], d["rota"]): d["produtos"] for d in ler(operacoes)
              if d["plano"] == "local"}

    def testar(h, j):
        r = 1 << h
        f = 10*r+(4*2**j if j >= 0 else 0)
        s, t, e, m = parametros(f)
        exigir((t, e) == (2, 0), (h, j))
        exigir(m == (2*h+2 if j < 0 else h+4+j), (h, j))
        exigir(s.bit_count() == (h if j < 0 else j+2), (h, j))
        totais = []
        for rota in ("delta", "serie"):
            total = sum(n*custo(r, f, b, rota, "local") for b, n in bs.items())
            if h <= 5:
                exigir(total == medido[r, f, rota], (h, f, rota))
            totais.append(total)
        d, v = totais
        exigir(d-v == 224*((144*h+414)*r*r+(24*h-59)*r+h-5), (h, j))
        return [h, j if j >= 0 else "base", razao(f, r), s.bit_count(), m,
                razao(100*(d-v), d), "cpp" if h <= 5 else "modelo"]

    # Inclui todos os vizinhos instrumentados e três caminhos assintóticos.
    for h in (2, 3, 4, 5, 8, 16, 32, 64, 128, 512, 2048, 4096):
        indices = range(-1, h-1) if h <= 5 else (-1, 0, h//2)
        for j in indices:
            yield testar(h, j)


if __name__ == "__main__":
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow("h j f_por_r bits_um_s m economia_pct fonte".split())
    w.writerows(gerar(*sys.argv[1:]))
