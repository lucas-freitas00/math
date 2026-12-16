"""Referência direta por binômios, contagens fechadas e medições pareadas."""
import csv
import math
from pathlib import Path
from statistics import median, quantiles
import sys

P = 10007
ROTAS = ("tabela", "escalar")
GRADE = {(k, n, m) for k in (8, 16, 32, 64, 128, 256)
         for n in (k+1, 2*k+3, 4*k+1)
         for m in ([1, 13, k, k*k] if k <= 32 else [1, 13, k])}
GRADE.update([(8, 17, 4096), (8, 18, 4096), (192, 387, 1024)])
TEMPOS = {(32, 67, 13): 40, (128, 259, 1): 3, (128, 259, 13): 3,
          (128, 259, 128): 1, (192, 387, 1024): 1}


def exigir(ok, contexto):
    if not ok:
        raise ValueError(contexto)


def dados(arquivo):
    with arquivo.open(newline="", encoding="utf-8") as entrada:
        yield from csv.DictReader(entrada)


def caso(r):
    return tuple(int(r[x]) for x in ("K", "N", "M"))


def coef(j, a):
    z = ((j+11)*2654435761 + (a+7)*2246822519) % 2**32
    z = (z ^ (z >> 16))*3266489917 % 2**32
    return 1 + (z ^ (z >> 13)) % (P-1)


def referencia(k, m):
    # [S^i] S^a/(1-S)^(2a+2) = binom(i+a+1,2a+1). Somar de i=a a K.
    mu = [math.comb(k+a+2, 2*a+2) % P for a in range(k+1)]
    return [sum(c*coef(j, a) for a, c in enumerate(mu)) % P for j in range(m)]


def custos(grade):
    resultados = {}
    inv = (P-2).bit_count() + (P-2).bit_length()-1
    exigir(inv == 20, "custo da inversão")
    for r in dados(grade):
        k, n, m = chave = caso(r)
        s = r["rota"]
        exigir(chave in GRADE and s in ROTAS and (chave, s) not in resultados, (chave, s))
        l = k+1
        prep = n*l+math.comb(k+2, 3)
        bases = n*(n-1+2*inv+2*l)
        geracao = n*(n-1)*m
        saidas = (n+1)*l*m if s == "tabela" else n*(l+m)
        memoria = 4*(5*l+(l*m if s == "tabela" else m))
        campos = ("preparo", "bases", "amostras", "saidas", "bytes")
        exigir(tuple(int(r[c]) for c in campos) == (prep, bases, geracao, saidas, memoria),
               (chave, s, "contagens"))
        valores = [int(v) for v in r["valores"].split()]
        exigir(valores == referencia(k, m), (chave, s, "binômios"))
        digest = 0
        for y in valores:
            digest = (1000003*digest+y) % 2**64
        exigir(int(r["digest"]) == digest, (chave, s, "resumo"))
        resultados[chave, s] = (prep+bases+geracao+saidas, memoria, digest)
    exigir(len(resultados) == 2*len(GRADE), "grade incompleta")
    return resultados


def resumo(resultados, pasta):
    total = ganhos = empates = perdas = dentro = excecoes = 0
    with (pasta/"custos.csv").open("w", encoding="utf-8", newline="") as arq:
        w = csv.writer(arq, lineterminator="\n")
        w.writerow(["K", "N", "M", "geracao", "tabela", "escalar", "economia_prod_pct",
                    "bytes_tabela", "bytes_escalar", "digest"])
        for chave in sorted(GRADE):
            k, n, m = chave
            t, bt, h = resultados[chave, "tabela"]
            p, bp, h2 = resultados[chave, "escalar"]
            exigir(h == h2 and bt-bp == 4*k*m, (chave, "vetores"))
            exigir(t-p == ((n+1)*k+1)*m-n*(k+1), (chave, "diferença"))
            exigir(k*(k+2)*(t-p) <= 6*(n+1)*m*t, (chave, "limite cúbico"))
            exigir((t > p) == (m >= 2), (chave, "sinal"))
            if n >= 2*(k+1):
                exigir(3*p > 2*t, (chave, "um terço"))
                dentro += 1
            if 3*p <= 2*t:
                excecoes += 1
            if n in (17, 18) and m == 4096:
                exigir((3*p > 2*t) == (n == 18), "fronteira")
            if chave == (192, 387, 1024):
                exigir((t-n*(n-1)*m, p-n*(n-1)*m) == (78268295, 2058058), "etapa 12")
            total += m
            ganhos += t > p
            empates += t == p
            perdas += t < p
            w.writerow([k, n, m, n*(n-1)*m, t, p, f"{100*(t-p)/t:.6f}", bt, bp, h])
    print(f"{len(GRADE)} casos, {total} saídas por rota iguais à fórmula binomial")
    print(f"Produtos em relação à tabela, {ganhos} reduções, {empates} empates, {perdas} aumentos")
    print(f"{dentro} casos com N >= 2(K+1), todos abaixo de 1/3 de economia")
    print(f"{excecoes} casos com economia >= 1/3 fora da hipótese")


def medir(resultados, pasta, cpus):
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["cpu", "K", "N", "M", "ms_tabela", "ms_escalar", "economia_pct",
                "q1_pct", "q3_pct", "vitorias"])
    exigir(len(cpus) == len(set(cpus)) == 2, "duas CPUs distintas")
    for cpu in cpus:
        v = {}
        for r in dados(pasta/f"tempo-{cpu}.csv"):
            chave, s = caso(r), r["rota"]
            a, b, reps, ns, h = (int(r[c]) for c in
                                  ("rodada", "posicao", "repeticoes", "total_ns", "digest"))
            exigir(chave in TEMPOS and reps == TEMPOS[chave] and ns > 0, r)
            exigir(1 <= a <= 10 and b in (1, 2) and s == ROTAS[(a+b) % 2], r)
            exigir(h == resultados[chave, s][2] and (chave, s, a) not in v, r)
            v[chave, s, a] = ns/reps/1e6
        exigir(len(v) == 20*len(TEMPOS), "faltam tempos")
        for chave in sorted(TEMPOS):
            t, p = ([v[chave, s, a] for a in range(1, 11)] for s in ROTAS)
            e = [100*(1-y/x) for x, y in zip(t, p)]
            q1, q2, q3 = quantiles(e, method="inclusive")
            w.writerow([cpu, *chave, f"{median(t):.6f}", f"{median(p):.6f}",
                        f"{q2:.3f}", f"{q1:.3f}", f"{q3:.3f}", sum(z > 0 for z in e)])


if __name__ == "__main__":
    saida = Path(sys.argv[1])
    res = custos(saida/"bruto.csv")
    if len(sys.argv) == 2:
        resumo(res, saida)
    else:
        medir(res, Path(sys.argv[2]), sys.argv[3:])
