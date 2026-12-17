"""Verificação das somas e reprodução das séries pareadas em Linux."""
import csv
import hashlib
import os
from pathlib import Path
from statistics import median
import subprocess
import sys

N, L = 2**18, 4096
ROTAS = ("quadro", "blocos", "direta", "consulta", "histograma")
CARGAS = (1, 16, 128)
CAMPOS = "rodada ordem leis rota equipe alocados temporarios ns pico_KiB sha256".split()


def exigir(ok, dados):
    if not ok:
        raise ValueError(dados)


def referencia():
    # Aritmética inteira sem truncamento, cúbicas expandidas e frequências exatas.
    freq = [0]*L
    for i in range(N):
        z = (2654435761*i+7919) % 2**32
        x = ((z ^ (z//65536))*2246822519 % 2**32)//2**20
        freq[x] += 1
    exigir(sum(freq) == N and min(freq) > 0, "níveis")
    totais = []
    for j in range(max(CARGAS)):
        a, b = 1+(13*j+7)%27, (397*j+17)%4096
        c, d = (235711*j+1471)%8388608, (18937009*j+1267)%536870912
        totais.append(sum(q*min(65535, (a*x**3+b*x**2+c*x+d+2**23)//2**24)
                          for x, q in enumerate(freq)))
    return {m: " ".join(map(str, totais[:m])) for m in CARGAS}


def ordem(rodada):
    # Cinco rotações e a ordem inversa de cada uma.
    k = (rodada-1) % 5
    ordem = ROTAS[k:] + ROTAS[:k]
    return ordem if rodada <= 5 else ordem[::-1]


def validar(linha, t, ref):
    a, pos, m, nome, e, b, aux, ns, rss, sha = linha
    exigir(e == min(t, m) and ns > 0 and rss > 0, linha)
    tamanho = dict(quadro=2*N*e, blocos=2*1024*e, direta=0,
                   consulta=2*L*e, histograma=4*L)[nome]
    exigir(aux == tamanho and b == 2*N+24*m+aux, linha)
    exigir(hashlib.sha256(ref[m].encode()).hexdigest() == sha, linha)
    exigir(1 <= pos <= 5 and 1 <= a <= 10 and ordem(a)[pos-1] == nome, linha)


def executar(arquivo, medir, ref):
    t = int(os.environ.get("OMP_NUM_THREADS", "2"))
    exigir(t >= 1, t)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(CAMPOS if medir else ["leis", "somas"])
    for a in range(1, 11 if medir else 2):
        for m in CARGAS:
            for pos, nome in enumerate(ordem(a), 1):
                bruto = subprocess.check_output(
                    [arquivo, str(ROTAS.index(nome)), str(m)], text=True,
                    env=dict(os.environ, OMP_NUM_THREADS=str(t)))
                n, r, eq, b, aux, ns, rss, valores = bruto.strip().split(",")
                exigir((int(n), r, valores) == (m, nome, ref[m]), (m, nome, valores))
                sha = hashlib.sha256(valores.encode()).hexdigest()
                linha = (a, pos, m, r, *map(int, [eq, b, aux, ns, rss]), sha)
                validar(linha, t, ref)
                if medir:
                    w.writerow(linha)
            if not medir:
                w.writerow((m, valores))


def resumo(arquivo, ref):
    with Path(arquivo).open(encoding="utf-8", newline="") as f:
        linhas = csv.reader(f)
        exigir(next(linhas) == CAMPOS, "cabeçalho")
        dados = {}
        t = None
        for campos in linhas:
            linha = [x if k in (3, 9) else int(x) for k, x in enumerate(campos)]
            a, _, m, r, e, b, aux, ns, rss, _ = linha
            if t is None and m == 128:
                t = e
            exigir((m, a, r) not in dados, linha)
            dados[m, a, r] = linha
    exigir(len(dados) == 150 and t is not None, "série incompleta")
    for linha in dados.values():
        validar(linha, t, ref)
    direta = [dados[128, a, "direta"][7]/dados[128, a, "histograma"][7]
              for a in range(1, 11)]
    print(f"equipe_maxima={t}")
    print(f"direta_sobre_histograma_128={median(direta):.4f}")
    print("leis,ensaio,controle_modal,vezes,mediana_tempo,mediana_alocados,mediana_pico,"
          "tempo10,alocados10,pico10,juntos10,tempo100,alocados100,pico100,juntos100")
    for m in CARGAS:
        for ensaio in ("E", "R"):
            nomes, razoes = [], []
            for a in range(1, 11):
                nome = "quadro" if ensaio == "E" else min(
                    ROTAS[:-1], key=lambda r: dados[m, a, r][7])
                nomes.append(nome)
                base = dados[m, a, nome]
                alvo = dados[m, a, "blocos" if ensaio == "E" else "histograma"]
                razoes.append([base[i]/alvo[i] for i in (7, 5, 8)])
            modal = max(ROTAS, key=nomes.count)
            contagens = []
            for g in (10, 100):
                contagens.extend(sum(x >= g for x in v) for v in zip(*razoes))
                contagens.append(sum(min(v) >= g for v in razoes))
            print(m, ensaio, modal, nomes.count(modal),
                  *(f"{median(v):.4f}" for v in zip(*razoes)), *contagens, sep=",")


if __name__ == "__main__":
    acao, arquivo = sys.argv[1:]
    exigir(acao in ("medir", "verificar", "resumo"), acao)
    ref = referencia()
    if acao == "resumo":
        resumo(arquivo, ref)
    else:
        executar(arquivo, acao == "medir", ref)
