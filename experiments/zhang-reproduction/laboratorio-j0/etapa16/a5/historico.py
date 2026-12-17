"""Cortes exatos de custo comum e auditoria dos pares arquivados da etapa 13."""
import csv
from fractions import Fraction
from pathlib import Path
from statistics import median
import sys

PASTA = Path(__file__).resolve().parents[2] / "etapa13" / "registros"


def ler(nome):
    with (PASTA / nome).open(encoding="utf-8", newline="") as arquivo:
        yield from csv.DictReader(arquivo)


def exigir(valor, motivo):
    if not valor:
        raise ValueError(motivo)


def dimensoes(linha):
    return tuple(int(linha[c]) for c in ("K", "N", "M"))


def teto(t, p, g):
    # Teto inteiro do custo comum aditivo. Valor negativo significa inviável.
    z = (t-g*p)//(g-1)
    exigir(t+z >= g*(p+z) and t+z+1 < g*(p+z+1), (t, p, g, z))
    return z


def custos():
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(("K", "N", "M", "geracao", "prod10", "bytes10", "prod100", "bytes100"))
    chaves, viaveis, simultaneos = {}, [], []
    excecoes, cem, cortes, integrais, locais, vetores = [], [], [], [], [], []
    for linha in ler("custos.csv"):
        k, n, m = chave = dimensoes(linha)
        exigir(chave not in chaves, chave)
        chaves[chave] = int(linha["digest"])
        a, tabela, escalar, b, d = (int(linha[c]) for c in
            ("geracao", "tabela", "escalar", "bytes_tabela", "bytes_escalar"))
        l = k+1
        comum = n*l + k*l*(k+2)//6 + n*(n-1+40+2*l)
        t, p = tabela-a, escalar-a
        exigir((a, t, p) == (m*n*(n-1), comum+(n+1)*l*m, comum+n*(l+m)), chave)
        exigir((b, d) == (4*(5*l+l*m), 4*(5*l+m)), chave)
        limites = (teto(t, p, 10), teto(b, d, 10), teto(t, p, 100), teto(b, d, 100))
        w.writerow((*chave, a, *limites))
        cortes.append((Fraction(t-10*p, 9*a), chave))
        integrais.append(Fraction(tabela, escalar))
        locais.append(Fraction(t, p))
        vetores.append(Fraction(b, d))
        if t >= 10*p:
            viaveis.append(chave)
            if b >= 10*d:
                simultaneos.append(chave)
        if 20*t+a >= 10*(20*p+a):
            excecoes.append((chave, Fraction(20*t+a, 20*p+a)))
        if t >= 100*p:
            cem.append(chave)
    exigir(len(chaves) == 66, "cobertura")
    print(f"A5-C em 66 linhas, 10× sem geração em {len(viaveis)}, "
          f"também nos vetores em {len(simultaneos)}", file=sys.stderr)
    print(f"Exceções com 5% {excecoes}, 100× sem geração {cem}", file=sys.stderr)
    print(f"Limite de 10× {max(cortes)}", file=sys.stderr)
    print(f"Máximos em produtos integrais {float(max(integrais)):.5f}×, "
          f"locais {float(max(locais)):.5f}× e vetores {float(max(vetores)):.5f}×",
          file=sys.stderr)
    return chaves


def pares(chaves):
    todos = []
    for cpu in (2, 5):
        series = {}
        for linha in ler(f"tempo-{cpu}.csv"):
            chave = dimensoes(linha)
            a, pos, rep, ns, h = (int(linha[c]) for c in
                ("rodada", "posicao", "repeticoes", "total_ns", "digest"))
            r = linha["rota"]
            exigir(r == ("tabela", "escalar")[(a+pos)%2] and pos in (1, 2), linha)
            exigir(1 <= a <= 10 and rep > 0 and ns > 0 and h == chaves[chave], linha)
            grupo = series.setdefault(chave, {})
            exigir((a, r) not in grupo, linha)
            grupo[a, r] = Fraction(ns, rep)
        exigir(len(series) == 5, cpu)
        for chave, grupo in sorted(series.items()):
            razoes = [grupo[a, "tabela"]/grupo[a, "escalar"] for a in range(1, 11)]
            todos.extend(razoes)
            print(f"CPU {cpu} {chave} mediana pareada {float(median(razoes)):.5f}×",
                  file=sys.stderr)
    print(f"Máximo em {len(todos)} pares {float(max(todos)):.5f}×", file=sys.stderr)


if __name__ == "__main__":
    pares(custos())
