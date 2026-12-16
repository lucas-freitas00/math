"""Confronta as previsões de criterio.md e extensao.md com as seis classes."""
from collections import Counter, defaultdict
import csv
from math import gcd, isqrt
from pathlib import Path
import sys

# Parâmetro COM sinal. Os dois inteiros k e -k-1 dão o mesmo p.
RESIDUOS = {
    1: ({54, 57, 62}, {17, 42, 50, 69}),
    3: ({2, 9, 18, 25}, {10, 17, 42, 49, 62, 69}),
}


def exigir(ok, *dados):
    if not ok:
        raise ValueError(dados)


def primo(p):
    return all(p % f for f in range(2, isqrt(p) + 1))


def tabela(r):
    """Reconstrói os resíduos da nota por caracteres cúbico e quadrático."""
    base, torcao = set(), set()
    for k in range(84):
        p = 1 + r*k*(k+1)
        if p % 12 != 7 or p % 7 == 0:
            continue
        a = 1 if r == 1 else k+1
        e = 0 if k % 2 == 0 else (2 if r == 1 else 1)
        h = (r-2)*k % 3
        if pow(2, e+2*h, 7)*p**2*(a-2*k)**2 % 7 != 1:
            continue
        chi = -1 if pow(p, 3, 7) == 1 else 1
        sinal = chi*(a-k) % 3
        exigir(sinal in (1, 2), r, k)
        (base if sinal == 1 else torcao).add(k)
    return base, torcao


def formas(p):
    """Traço total -> (forma, parâmetro, coincidências opostas incluindo O)."""
    opcoes = {}
    k = isqrt((p-1)//3)
    if 1 + 3*k*k == p:
        opcoes[2] = (0, k, 4 if k % 4 == 0 else 16)
    for r in (1, 3):
        j = (isqrt(1 + 4*(p-1)//r) - 1)//2
        if 1 + r*j*(j+1) != p:
            continue
        exigir(not opcoes, p, "interseção de formas")
        for k in (j, -j-1):
            d = 4 if k % 2 == 0 else 1
            if r == 1 and k % 3 == 2:
                d *= 3
            opcoes[2+r*k] = r, k, d
    return opcoes


def sinal_sete(opcoes):
    sinais = [s for r, k, _ in opcoes.values()
              for s, residuos in zip((1, -1), RESIDUOS[r]) if k % 84 in residuos]
    exigir(len(sinais) <= 1, opcoes)
    return sinais[0] if sinais else 0


def quadrados(p):
    q = [0] * p
    for y in range(p):
        q[y*y % p] += 1
    return q


def validar(arquivo):
    dados = defaultdict(dict)
    with Path(arquivo).open(encoding="utf-8", newline="") as f:
        linhas = csv.reader(f)
        exigir(next(linhas) == "p,c,par,t,n,d,cegos".split(","), "cabeçalho")
        for linha in linhas:
            p, c, par, t, n, d, cegos = map(int, linha)
            exigir(0 < c < p and c not in dados[p], linha)
            dados[p][c] = par, t, n, d, cegos
    exigir(set(dados) == {p for p in range(131, 8192) if p % 3 == 1 and primo(p)},
           "primos ausentes ou extras")

    for resto in (7, 1):
        campos = pontos = coincidencias = totais = 0
        familias, opostas, fixas = Counter(), Counter(), Counter()
        estritas = []
        for p, grupo in sorted(dados.items()):
            if p % 12 != resto:
                continue
            campos += 1
            m = p-1
            exigir(7 in grupo and len(grupo) == 6 and
                   len({pow(c, m//6, p) for c in grupo}) == 6, p, "classes")
            opcoes = formas(p)
            if opcoes:
                familias[next(iter(opcoes.values()))[0]] += 1
            q = quadrados(p)
            cubos = [x**3 % p for x in range(p)]
            observados = set()
            for c, (par, t, n, d, cegos) in grupo.items():
                razao = par * pow(c, -1, p) % p
                exigir(par in grupo and grupo[par][:2] == (c, -t)
                       and pow(razao, m//6, p) == m, p, c, "torção")
                ordem = 1 + sum(q[(x+c) % p] for x in cubos)
                exigir(n == ordem and t == p+1-n and 0 < t*t <= 4*p, p, c, "ordem")
                b = isqrt((4*p-t*t)//3)
                exigir(3*b*b == 4*p-t*t and (t+b) % 2 == 0
                       and d == gcd((t+b)//2-1, b), p, c, "divisores")
                exigir(0 <= cegos < n and cegos+1 == gcd(n, m*m)
                       == d*d*gcd(n//(d*d), 3), p, c, "contagem")
                pontos += n-1
                coincidencias += cegos
                if n < p and p % 24 == 7 and n % 24 == 1 and primo(n):
                    estritas.append((p, c, n))
                if cegos+1 == n:
                    observados.add(t)
                    totais += 1
                    oposto = grupo[par][-1]
                    exigir(t in opcoes and oposto+1 == opcoes[t][2]
                           and -t not in opcoes, p, c, "lado oposto")
                    opostas[oposto] += 1
            exigir(len({v[1] for v in grupo.values()}) == 6
                   and observados == set(opcoes), p, "traços totais")
            if resto == 7:
                t = grupo[7][1]
                s = int(t in observados) - int(-t in observados)
                exigir(s == sinal_sete(opcoes), p, "módulo 84")
                fixas[s] += 1
        print(f"p = {resto} mod 12, campos={campos}, classes={6*campos}")
        print(f"pontos afins={pontos}, coincidências={coincidencias}, classes totais={totais}")
        print("campos por forma", sorted(familias.items()))
        print("coincidências afins opostas e frequências", sorted(opostas.items()))
        if resto == 7:
            print("sinais totais para c=7 e frequências (0 se nenhum)", sorted(fixas.items()))
            print("filtros de ordem e congruências, c livre (p,c,N)", estritas)


def prever():
    # Este modo só usa p, as formas quadráticas e a tabela módulo 84.
    for r in (1, 3):
        exigir(tabela(r) == RESIDUOS[r], r, "resíduos módulo 84")
    print("p,forma,sinal")
    for p in range(8192, 65536):
        if p % 12 == 7 and primo(p):
            opcoes = formas(p)
            familia = next(iter(opcoes.values()))[0] if opcoes else "-"
            print(f"{p},{familia},{sinal_sete(opcoes)}")


def conferir_ordens(linha):
    p, familia, sinal = linha
    p = int(p)
    exigir(8192 <= p <= 65535 and p % 12 == 7 and primo(p), p)
    q = quadrados(p)
    # Duas somas separadas para evitar inferir uma ordem a partir da outra.
    cubos = [x**3 % p for x in range(p)]
    n = 1 + sum(q[(z+7) % p] for z in cubos)
    nt = 1 + sum(q[z-7] for z in cubos)  # índices negativos dão o resíduo módulo p
    m2 = (p-1)**2
    base, torcao = m2 % n == 0, m2 % nt == 0
    exigir(n+nt == 2*p+2 and not (base and torcao)
           and int(base)-int(torcao) == int(sinal), p, n, nt, sinal)
    return p, familia, sinal, n, nt


def validar_previsoes(arquivo):
    import os
    from concurrent.futures import ProcessPoolExecutor

    with Path(arquivo).open(encoding="ascii", newline="") as f:
        linhas = csv.reader(f)
        exigir(next(linhas) == ["p", "forma", "sinal"], "cabeçalho")
        dados = list(linhas)
    exigir([int(l[0]) for l in dados] ==
           [p for p in range(8192, 65536) if p % 12 == 7 and primo(p)], "faixa")
    trabalhadores = min(9, int(os.getenv("OMP_NUM_THREADS", "1")))
    print("p,forma,sinal,base_n,torcao_n")
    with ProcessPoolExecutor(max_workers=trabalhadores) as pool:
        for linha in pool.map(conferir_ordens, dados, chunksize=8):
            print(*linha, sep=",")


if __name__ == "__main__":
    if sys.argv[1:] == ["--prever"]:
        prever()
    elif len(sys.argv) == 3 and sys.argv[1] == "--ordens":
        validar_previsoes(sys.argv[2])
    elif len(sys.argv) == 2:
        validar(sys.argv[1])
    else:
        raise SystemExit("Uso: sexticas.py sexticas.csv | --prever | --ordens previsao.csv")
