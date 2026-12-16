"""Previsões de custo para pares de saídas e confronto com os contadores do C++."""
from collections import Counter
import csv
from itertools import product
from pathlib import Path
import sys

ROTAS = ("delta", "P2", "serie")
PLANOS = ("uniforme", "local", "separado")
PARES = list(product(ROTAS, PLANOS))
POTENCIAS = (1, 2, 4, 8, 16, 32)


def exigir(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def ler(caminho):
    with Path(caminho).open(encoding="utf-8", newline="") as arq:
        for row in csv.DictReader(arq):
            yield {k: (v if k in ("rota", "plano") else int(v)) for k, v in row.items()}


def inversao(p):
    return (p-2).bit_length()-1+(p-2).bit_count()


def parametros(f):
    e = f % 2
    t = 2-((f-3*e)//2 % 2)
    s = (f-3*e-2*t)//4
    exigir(s > 0 and 4*s+2*t+3*e == f, f)
    m = s.bit_length()+s.bit_count()-2+t+e
    return s, t, e, m


def T(k):
    return (k+1)*(k+2)//2


def preparacao(k, b):
    return 10*b+68+72*(k+1)+14*T(k)


def custo(r, f, b, rota, plano):
    """Número de multiplicações de corpo por trio, incluindo inversões."""
    h = r.bit_length()-1
    exigir(2**h == r and 8*r <= f <= 11*r, (r, f))
    _, _, e, m = parametros(f)
    a = (10 if rota == "delta" else 8)*r
    k = max(a, f)
    x, y = (k, k) if plano == "uniforme" else (a, f)
    total = (8*h+23)*T(x)+(8*m+7)*T(y)
    if rota == "delta":
        total += b+h+3
    elif rota == "serie":
        total += b+8*(2*x+1)
    elif rota == "P2":
        total += 2+8*(2*T(x)+3*(2*x+1)+4)
    else:
        raise ValueError(rota)
    if plano == "separado":
        total += preparacao(a, b)+preparacao(f, b)
        # Sem B no segundo bloco par. Sem U no primeiro bloco P2.
        total -= (1-e)*16*(2*f+1)
        if rota == "P2":
            total -= 8*(3*(a+1)-1+T(a))
    else:
        exigir(plano in ("local", "uniforme"), plano)
        total += preparacao(k, b)
    return total


def verificar(curvas, operacoes):
    bs = Counter(inversao(t["p"]) for t in ler(curvas))
    exigir((sum(bs.values()), min(bs), max(bs)) == (224, 18, 47), bs)
    obs = set()
    for d in ler(operacoes):
        r, f, rota, plano = chave = d["r"], d["f"], d["rota"], d["plano"]
        exigir(chave not in obs and d["trios"] == 224, chave)
        obs.add(chave)
        exigir(parametros(f)[:3] == (d["s"], d["t"], d["e"]), chave)
        previsto = sum(n*custo(r, f, b, rota, plano) for b, n in bs.items())
        exigir(d["produtos"] == previsto, (chave, d["produtos"], previsto))
        exigir(d["inversoes"] == 224*(10+10*(plano == "separado")+(rota != "P2")), chave)
    cobertas = set()
    for r, antigo in zip(POTENCIAS, (8, 18, 36, 74, 151, 304)):
        # Varredura inteira sem pressupor que o custo cresça com f.
        faixas = []
        for b in (18, 47):
            vantagens = []
            for rota, plano in (("P2", "uniforme"), ("serie", "uniforme"), ("P2", "local")):
                melhores = [f for f in range(8*r, 11*r+1)
                            if custo(r, f, b, rota, plano) < custo(r, f, b, "delta", plano)]
                exigir(melhores == list(range(8*r, 8*r+len(melhores))), melhores)
                vantagens.append(melhores[-1] if melhores else 0)
            faixas.append(vantagens)
            for f in range(8*r, 11*r+1):
                c = {p: custo(r, f, b, *p) for p in PARES}
                otimo = {p for p in PARES if c[p] == min(c.values())}
                esperado = {("serie", "local")}
                if f == 8*r:
                    esperado.add(("serie", "uniforme"))
                exigir(otimo == esperado, (b, r, f, otimo))
                h = r.bit_length()-1
                piso = (144*h+414)*r*r+(24*h-59)*r+h-5
                adicional = preparacao(max(10*r, f), b)-preparacao(f, b)
                exigir(c["delta", "local"]-c["serie", "local"] == piso+adicional, (r, f))
                exigir(c["P2", "local"]-c["serie", "local"] == 512*r*r+448*r+66-b, (r, f))
        exigir(faixas[0] == faixas[1], (r, faixas))
        ultimo, serie, local = faixas[0]
        fs = {8*r, 9*r, 10*r-1, 10*r, 11*r, antigo, antigo+1, ultimo, ultimo+1}
        fs.update(10*r+4*2**j for j in range(r.bit_length()-2))
        cobertas.update((r, f, *par) for f in fs for par in PARES)
        yield [r, antigo, ultimo, serie, local, piso, len(fs)]
    exigir(obs == cobertas, obs ^ cobertas)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("r isolado_P2 uniforme_P2 uniforme_serie local_P2 piso_serie pontos_cpp".split())
    writer.writerows(verificar(*sys.argv[1:]))
