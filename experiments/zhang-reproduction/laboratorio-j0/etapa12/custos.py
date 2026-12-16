"""Confere a contagem do C++ e as medições em duas CPUs lógicas."""
import csv
from itertools import product
from pathlib import Path
from statistics import median, quantiles
import sys

CASOS = tuple(product((6,32,96,192), (1,13,128,1024)))
MODOS = ("tabela", "escalar", "origem", "derivada")


def exigir(ok, dado):
    if not ok:
        raise ValueError(dado)


def linhas(pasta, nome):
    with (pasta/nome).open(newline="") as arq:
        yield from csv.DictReader(arq)


def checar(pasta):
    saida = {}
    q = 10007-2
    inversao = q.bit_count()+q.bit_length()-1
    for r in linhas(pasta,"custos.csv"):
        k,m,s = int(r["K"]),int(r["M"]),r["metodo"]
        l,n = k+1,2*k+3
        preparo = n*l+k*(k+1)*(k+2)//6+(l*l if s=="derivada" else 0)
        bases = n*(n-1+2*inversao+2*l)
        saidas = {"tabela": (n+1)*l*m, "escalar": n*(l+m),
                  "origem": n*(l+1+2*m), "derivada": 2*n*(l+m)}[s]
        slots = 5*l+{"tabela":l*m,"escalar":m,"origem":2*m,"derivada":l+2*m}[s]
        exigir((k,m,s) not in saida, r)
        exigir(tuple(int(r[t]) for t in ("preparo","bases","saidas","bytes"))
               == (preparo,bases,saidas,4*slots), r)
        saida[k,m,s] = (preparo+bases+saidas,4*slots,int(r["digest"]))
    exigir(len(saida)==64, "custos")
    for k,m in CASOS:
        exigir(len({saida[k,m,s][2] for s in MODOS}) == 1,(k,m))
    return saida


def tempos(pasta, cpu):
    dados = {}
    for r in linhas(pasta, f"tempo-{cpu}.csv"):
        k,m,i,j,reps,ns = (int(r[v]) for v in ("K","M","rodada","posicao","repeticoes","total_ns"))
        s = r["metodo"]
        n = 2*k+3
        exigir(1<=i<=12 and 1<=j<=4 and (k,m) in CASOS and ns>0, r)
        exigir(s==MODOS[(i-1+(1-j if 5<=i<=8 else j-1))%4], r)
        exigir(reps==min(400,max(1,500000//(k**3//6+n*(k+m)))), r)
        exigir((k,m,i,s) not in dados, r)
        dados[k,m,i,s] = ns/reps
    exigir(len(dados)==768, cpu)
    return dados


def relatar(pasta, medidas, cpus):
    custos = checar(pasta)
    print("cpu,K,M,metodo,produtos,bytes,ns_mediana,economia_pct,q1_pct,q3_pct,vitorias")
    for cpu in cpus:
        dados = tempos(medidas,cpu)
        for k,m in CASOS:
            base = [dados[k,m,i,"tabela"] for i in range(1,13)]
            for s in MODOS:
                grupo = [dados[k,m,i,s] for i in range(1,13)]
                economia = [100*(1-v/b) for v,b in zip(grupo,base)]
                qs = quantiles(economia, method="inclusive")
                print(cpu,k,m,s,*custos[k,m,s][:2],f"{median(grupo):.2f}",
                      *(f"{v:.3f}" for v in (qs[1],qs[0],qs[2])),
                      sum(e>0 for e in economia),sep=",")


if __name__ == "__main__":
    cpus = tuple(map(int,sys.argv[3:])) or (2,5)
    relatar(Path(sys.argv[1]), Path(sys.argv[2]), cpus)
