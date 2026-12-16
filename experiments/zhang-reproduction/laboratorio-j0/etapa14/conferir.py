"""Referência independente para somas, caudas e perfis. Só inteiros e frações."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys


def exigir(condicao, dado):
    if not condicao:
        raise ValueError(dado)


def escrever(pasta, nome, cabecalho, linhas):
    with (pasta/nome).open("w", encoding="utf-8", newline="") as arq:
        w = csv.writer(arq, lineterminator="\n")
        w.writerow(cabecalho.split())
        w.writerows(linhas)


def ler(caminho):
    with caminho.open(encoding="utf-8", newline="") as arq:
        linhas = csv.reader(arq)
        next(linhas)
        yield from linhas


def acima(limite, h, G, V, L):
    """Conta por inversão do limite em g. Máximos parciais permitem parar cada soma."""
    t = limite//h
    soma = 0
    for n in range(V, -1, -1):
        if (G+n+1)*(1+V+h)+n*(L+1)*(1+h) <= t:
            break
        for a in range(h, -1, -1):
            if (G+n+1)*(1+V+a)+n*(L+1)*(1+a) <= t:
                break
            for s in range(V, -1, -1):
                if (G+n+1)*(1+s+a)+n*(L+1)*(1+a) <= t:
                    break
                for l in range(L, -1, -1):
                    ultimo = (t-n*(l+1)*(1+a))//(1+s+a)-n-1
                    if ultimo >= G:
                        break
                    soma += G-max(-1, ultimo)
    return soma


def caixas(pasta):
    grade = {(h, u, v, w) for h in range(1, 9) for u in range(1, 5)
             for v in range(1, u+1) for w in range(1, 5)}
    rel = {h: [0, 0, 0, 0, F(0)] for h in range(1, 9)}
    for linha in ler(pasta/"caixas.csv"):
        h, u, v, w, q, soma, igual, falha, quarta, maior = map(int, linha)
        chave = h, u, v, w
        grade.remove(chave)
        G, V, L = h*u, h*v, h*w
        exigir(q == (G+1)*(V+1)**2*(L+1)*(h+1), linha)
        # A expressão é afim em cada coordenada. A média na caixa é o
        # valor no ponto médio, e o máximo fica no vértice superior.
        oito = h*(2*(G+V+2)*(2+V+h)+V*(L+2)*(2+h))
        exigir(8*soma == oito*q, (chave, "média"))
        exigir(maior == h*((G+V+1)*(1+V+h)+V*(L+1)*(1+h)), (chave, "vértice"))
        a = 5*h**3+5*h*h+h
        b = h**4+h**3
        escala = v*(u+w)
        dupla = v*(a*u+b*w)
        exigir(maior <= dupla, (chave, "cota dupla"))
        exigir(igual == acima(dupla-1, h, G, V, L), (chave, "igualdade"))
        exigir(falha == acima(b*escala, h, G, V, L), (chave, "fator comum"))
        exigir(quarta == acima(h**4*escala, h, G, V, L), (chave, "quarta potência"))
        r = rel[h]
        for i, z in enumerate([q, igual, falha, quarta]):
            r[i] += z
        r[4] = max(r[4], F(maior, escala))
    exigir(not grade, "faltam caixas")
    for h, (_, _, f, g, _) in rel.items():
        exigir((f == 0) == (h >= 6) and g > 0, ("limiares", h))
    escrever(pasta, "resumo.csv", "H casos atinge_dupla acima_B acima_H4 maior_razao",
             [[h, *r] for h, r in rel.items()])
    print(sum(r[0] for r in rel.values()), "tuplas em 320 caixas")
    print(sum(r[0] for h, r in rel.items() if h >= 6), "tuplas com H >= 6, zero violações de B")
    print(sum(r[1] for r in rel.values()), "igualdades na cota com dois termos")


def tracos(pasta):
    pares = sum(2**i*(2**i-1) for i in range(1, 9))
    impar = sum(2**(2*i-1) for i in range(1, 9))
    esperado = {"local": [0, 0, 0, 0], "ler": [0, 0, 0, pares],
                "parada": [0, impar, impar, pares], "misturar": [impar, 0, 0, pares]}
    for nome, *xs in ler(pasta/"localidade.csv"):
        exigir(list(map(int, xs)) == [pares]+esperado.pop(nome), nome)
    exigir(not esperado, "faltam modos")
    print(pares, "pares por modo de leitura, quatro modos")


def perfis(pasta):
    # Todas as comparações com raízes são feitas sobre os quadrados positivos.
    linhas = []
    for r in (2, 1):
        for escala in (2, 1):
            x2 = F(escala, 24)
            externo = 100*x2
            nos = (24*x2+r)**2/(16*x2)
            total = max(externo, nos)
            exigir(total >= 6*r and (total == 6*r) == (r == escala), (r, escala))
            linhas.append([r, x2, externo, nos, total, "nos" if nos > externo else "externo"])
    escrever(pasta, "perfis.csv", "r x2 externo2 nos2 total2 dominante", linhas)
    # n=2^(m^4), X=m²√n, log₂ F=(m/2)√n. A última coluna tende a zero.
    fatores = []
    for j in range(1, 11):
        m = 2**j
        ell = m**4
        # k=√n/m³ é inteiro. Não materializamos n ou F.
        exigir(ell % 2 == 0 and ell//2 >= 3*j, j)
        log_sobre_raiz = F(ell, 2*m**3)
        log_sobre_x = log_sobre_raiz/m**2
        exigir(log_sobre_raiz == F(m, 2) and log_sobre_x == F(1, 2*m), m)
        fatores.append([m, ell, F(1, m), log_sobre_raiz, log_sobre_x])
    escrever(pasta, "fatores.csv", "m log2_n k_sobre_d0 log2_F_sobre_raiz_n log2_F_sobre_X",
             fatores)
    # Testemunha racional de que qualquer b-1 é insuficiente, inclusive em H=16.
    for h in range(6, 1001):
        b = h**3*(h+1)
        for q in (1, 2, 7, 1000):
            p = b*q-1
            w = p+1
            t = h*((2*h+1)**2+h*(h*w+1)*(1+h))
            exigir(p*(1+w) < q*t <= q*b*(1+w), (h, q))
    print("4 perfis, 10 escalas simbólicas e 3980 testemunhas racionais")


if __name__ == "__main__":
    destino = Path(sys.argv[1])
    caixas(destino)
    tracos(destino)
    perfis(destino)
