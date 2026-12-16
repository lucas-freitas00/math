"""Audita o desenho das medições e resume pares na mesma compilação e rodada."""
from collections import Counter, defaultdict
import csv
from math import isfinite
from pathlib import Path
from statistics import median, quantiles
import sys

CAMPO = ("oficial", "controle", "alt1", "alt2", "alt3", "alt4", "binaria")
METODOS = CAMPO + ("ponto", "verificar", "completa")
OPTS = ("O3", "O2")


def exigir(condicao, motivo):
    if not condicao:
        raise ValueError(motivo)


def linhas(pasta, nome):
    with (pasta / nome).open(newline="") as f:
        yield from csv.DictReader(f)


def descrever(x):
    a, b, c = quantiles(x, n=4, method="inclusive")
    return f"{b:.3f} [{a:.3f}, {c:.3f}]"


def oficiais(pasta):
    dados = defaultdict(dict)
    for l in linhas(pasta, "oficiais.csv"):
        k, s = l["metodo"], int(l["serie"])
        a, b, c = (float(l[t]) for t in ("min_us", "media_us", "max_us"))
        exigir(isfinite(c) and 0 < a <= b <= c and s not in dados[k], l)
        dados[k][s] = b * 1000
    exigir(set(dados) == {"field_sqr", "field_mul", "field_sqrt", "schnorrsig_verify"}, "bench")
    print("bench e bench_internal (O3), mediana [Q1, Q3] em ns das médias divulgadas")
    for k in sorted(dados):
        exigir(set(dados[k]) == set(range(1, 8)), k)
        print(f"{k} {descrever(list(dados[k].values()))}")


def medir(pasta):
    pilha = {}
    for l in linhas(pasta, "pilha.csv"):
        k = l["compilacao"], l["metodo"]
        exigir(k not in pilha and int(l["bytes"]) > 0, l)
        pilha[k] = int(l["bytes"])
    exigir(set(pilha) == {(opt, m) for opt in OPTS for m in CAMPO}, "pilha")
    painel = defaultdict(dict)
    for l in linhas(pasta, "tempos.csv"):
        opt, s, m = l["compilacao"], l["serie"], l["metodo"]
        r, p, n, t = (int(l[k]) for k in ("rodada", "posicao", "chamadas", "total_ns"))
        exigir(opt in OPTS and s in ("A", "B") and 1 <= r <= 20 and 1 <= p <= 10, l)
        exigir(m == METODOS[(r-1 + (p-1 if r <= 10 else 1-p)) % 10], l)
        exigir(t > 0 and n == (2000 if m in ("verificar", "completa") else 6000), l)
        grupo = painel[opt, s, r]
        exigir(m not in grupo, l)
        grupo[m] = t/n
    exigir(len(painel) == 80 and all(len(d) == 10 for d in painel.values()), "painel incompleto")
    for opt in OPTS:
        grupos = [painel[opt, s, r] for s in ("A", "B") for r in range(1, 21)]
        print(f"\n{opt}, 40 rodadas por método, ns/chamada e pilha estática em bytes")
        for m in METODOS:
            print(f"{m} {descrever([g[m] for g in grupos])} pilha={pilha.get((opt, m), '-')}")
        print("economia pareada em %, positivo indica menor duração")
        for ref in ("oficial", "controle"):
            for m in CAMPO:
                if m == ref:
                    continue
                x = [100*(1-g[m]/g[ref]) for g in grupos]
                print(f"{m}/{ref} {descrever(x)} A={median(x[:20]):.3f} B={median(x[20:]):.3f} "
                      f"vitorias={sum(v > 0 for v in x)}/40")
        for m in ("oficial", "ponto"):
            print(f"{m}/completa em % {descrever([100*g[m]/g['completa'] for g in grupos])}")
        print("economia com ponto pronto em % "
              + descrever([100*(1-g["verificar"]/g["completa"]) for g in grupos]))
        print("economia oficial sobre binária em % "
              + descrever([100*(1-g["oficial"]/g["binaria"]) for g in grupos]))


def conferir(pasta):
    cadeias = list(linhas(Path(__file__).parent / "registros", "cadeias.csv"))
    picos = Counter(int(l["pico"]) for l in cadeias)
    exigir(picos == {6: 202, 7: 66}, "picos")
    exigir([l["id"] for l in cadeias if int(l["soma_ponderada"]) == 1193]
           == list(CAMPO[2:6]), "mínimos")
    print("cadeias=268 pico6=202 pico7=66 minimo_ponderado=1193 empates=4")
    dados = (pasta / "conformidade.txt").read_text().splitlines()
    exigir(len(dados) == 21 and dados[0] == "casos_campo=277 metodos=7", "campo")
    for i in range(19):
        ponto = int(i not in (5, 14))
        aceita = int(i < 5 or i >= 15)
        n = 32 if i < 15 else (0, 1, 17, 100)[i-15]
        exigir(dados[i+1] == f"vetor={i:02d} ponto={ponto} aceita={aceita} bytes={n}", i)
    exigir(dados[-1] == "vetores=19 pontos=17 aceitas=9", "BIP 340")
    print(dados[0], dados[-1])
    oficiais(pasta)
    medir(pasta)


if __name__ == "__main__":
    conferir(Path(sys.argv[1]))
