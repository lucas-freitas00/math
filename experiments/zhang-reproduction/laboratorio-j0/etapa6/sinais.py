"""Confere a cota de limite.md. Uso: python3 sinais.py todas.csv > sinais.csv"""
import csv
import sys
from collections import Counter
from math import isqrt

# Cada sinal duplo registra primeiro o discriminante, depois a norma.
PERDAS = {"+-": 0, "++": 1, "-+": 2, "--": 2}

# p -> (ordenada da primeira abscissa x=a*beta*z, raízes z elegíveis).
# Uma célula para cada par de sinais. Primeiro P3, depois P5.
CERTIFICADOS = {
    63707587: (22049174, (36896653, 44640613, 45877906, 16388484, 26002988, 29280202, 57794460, 61656625)),
    4355311: (1524049, (2192886, 2713801, 3803933, 659045, 2619451, 2860605, 3128660)),
    3924079: (1533113, (178924, 557474, 3187679, 1996967, 3155267, 3871976)),
    515323: (98936, (158649, 408213, 463782, 208603, 314820, 454405)),
    23376553: (10720324, (625642, 17939757, 9705574, 10693374, 14090328, 16986411, 18653970)),
    1523521: (74017, (752626, 1104057, 28625, 47190, 543065, 774279)),
    1936021: (122377, (1523611, 1833590, 148407, 1012068, 1735947)),
    93253: (2707, (9706, 21078, 49175, 78171, 80379)),
    5048977: (2275810, (4228868, 40124, 2157377, 2282849, 2391946, 3225656)),
    1741381: (641478, (265959, 36887, 234016, 276293, 1698826)),
    114661: (26747, (13021, 22374, 33634, 56567)),
    227653: (26979, (51942, 47058, 187649, 196830)),
    13337383: (297220, (5270915, 1349638, 2824878, 3766863, 5522618, 13210767)),
    967699: (473451, (468781, 487224, 593641, 806921, 905741)),
    144451: (27311, (129612, 121901, 125092, 126726)),
    386227: (188274, (381913, 190298, 324345, 378933)),
}


def exigir(condicao, p, teste):
    if not condicao:
        raise ValueError(f"p={p}, falha em {teste}")


def primo(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def soma(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y + v) % p == 0:
        return None
    if x == u:
        m = 3*x*x * pow(2*y, -1, p) % p
    else:
        m = (v-y) * pow(u-x, -1, p) % p
    X = (m*m-x-u) % p
    return X, (m*(x-X)-y) % p


def certificar(p, n, a, b, beta, v3, v5):
    """Bastam testemunhas da cota inferior. A superior decorre dos sinais."""
    exigir(p % 3 == 1 and primo(p) and n > 3 and n != p and primo(n), p, "primos")
    exigir(0 < a < p and 0 < b < p and (a**3 + 4*b) % p == 0, p, "núcleo")
    exigir((beta**2 + beta + 1) % p == 0, p, "rotação")
    y, raizes = CERTIFICADOS[p]
    x = a * beta * raizes[0] % p
    exigir((y*y-x**3-b) % p == 0, p, "ponto")
    R = None
    for bit in bin(n)[2:]:
        R = soma(R, R, p)
        if bit == "1":
            R = soma(R, (x, y), p)
    exigir(R is None and p + 1 + isqrt(4*p) < 2*n, p, "ordem por Hasse")
    exigir(len(raizes) == len({z % p for z in raizes}) == v3+v5, p, "raízes distintas")
    for i, z in enumerate(raizes):
        P3 = 2*z**3 + 4*z**2 + 2*z + 1
        P5 = z**5 + 2*z**4 + 3*z**3 + 11*z**2 + 7*z + 3
        exigir((P3 if i < v3 else P5) % p == 0, p, "raiz")
        exigir(pow(1-4*z**3, (p-1)//2, p) == p-1, p, "ordenadas")


def sinais(p, delta, norma):
    def sinal(t):
        r = pow(t, (p-1)//2, p)
        exigir(r in (1, p-1), p, "caráter não nulo")
        return "+" if r == 1 else "-"
    return sinal(delta) + sinal(norma)


def conferir_19(C, n, a, b, beta, r3, r5, v3, v5):
    p = 19
    exigir((a**3 + 4*b) % p == 0 and (beta**2 + beta + 1) % p == 0, p, "modelo")
    ordem = 1 + sum((y*y - x**3 - b) % p == 0 for x in range(p) for y in range(p))
    exigir(ordem == n == 13, p, "ordem")
    U = {z for z in range(p) if (2*z**3 + 4*z**2 + 2*z + 1) % p == 0}
    V = {z for z in range(p) if (z**5 + 2*z**4 + 3*z**3 + 11*z**2 + 7*z + 3) % p == 0}
    W = {z for z in U | V if pow(1-4*z**3, 9, p) == 18}
    exigir((U, V, W) == ({5, 6}, {6}, {5}), p, "raiz comum")
    exigir((r3, r5, v3, v5, C) == (2, 1, 1, 0, 2), p, "contagem excepcional")


def main(caminho):
    totais = Counter()
    iguais = Counter()
    exemplos = {}
    anterior = 0
    excecao = False
    with open(caminho, newline="", encoding="utf-8") as dados:
        linhas = csv.reader(dados)
        cabecalho = "C,p,n,traco,y,a,b,beta,r3,r5,v3,v5".split(",")
        exigir(next(linhas, None) == cabecalho, "-", "cabeçalho de censo --todas")
        for linha in linhas:
            C, p, n, _, _, a, b, beta, r3, r5, v3, v5 = map(int, linha)
            exigir(p > anterior and p != 13921, p, "campo crescente admissível")
            anterior = p
            if p == 19:
                conferir_19(C, n, a, b, beta, r3, r5, v3, v5)
                excecao = True
                continue
            s = sinais(p, -19, 3)
            t = sinais(p, 13921, 5)
            l3, l5 = PERDAS[s], PERDAS[t]
            exigir(0 <= v3 <= r3 <= 3 and 0 <= v5 <= r5 <= 5, p, "graus")
            exigir(v3 <= 3-l3 and v5 <= 5-l5, p, "cotas dos ramos")
            exigir(C == 2*(v3+v5) and 3*C <= n-1, p, "contagem")
            totais[s, t] += 1
            if C == 16-2*(l3+l5):
                iguais[s, t] += 1
            if p in CERTIFICADOS:
                exigir(C == 16-2*(l3+l5) and (s, t) not in exemplos, p, "igualdade")
                certificar(p, n, a, b, beta, v3, v5)
                exemplos[s, t] = p, n, a, b, beta, C
    exigir(excecao and len(exemplos) == 16, "-", "exceção e 16 células")
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow("s3,s5,campos,igualdades,p,n,a,b,beta,C".split(","))
    for s in PERDAS:
        for t in PERDAS:
            saida.writerow((s, t, totais[s, t], iguais[s, t], *exemplos[s, t]))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 sinais.py todas.csv")
    main(sys.argv[1])
