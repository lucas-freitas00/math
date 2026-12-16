"""Compare as duas parcelas escritas na v1. Sem custo oculto e sem simular a máquina."""
import csv
from decimal import Decimal as D, localcontext
from math import isqrt
from pathlib import Path
import sys

AMOSTRA = {64, 73, 85, 111, 115, 128, 256, 1024, 2048, 4095, 4096, 4097,
           8192, 16384, 32768, 65536}
N0, N1 = 64, 65536


def parametros(n):
    # Cada teto é conferido por duas desigualdades inteiras.
    ell = (n-1).bit_length()
    a = 1+isqrt(n-1)
    d = 1+isqrt((12*n-1)//ell)
    g = (a+d-1)//d
    b = (n+2*a-1)//(2*a)
    if not (2**(ell-1) < n <= 2**ell and (a-1)**2 < n <= a*a
            and (d-1)**2*ell < 12*n <= d*d*ell and (g-1)*d < a <= g*d
            and 2*a*(b-1) < n <= 2*a*b):
        raise ValueError(n)
    B = 2**(2*b)+1
    Y = B**g
    M = 1+a*((B-1)//2)**2
    return a, d, g, B, Y, M


def log2(x):
    return D(x).ln()/D(2).ln()


def medidas(n, d, y, m):
    x = (n*log2(n)).sqrt()
    fator = D(n)**d
    externo = D(y)**10
    nos = D(y)**6*fator.sqrt()
    # Omitindo D_*, só para diagnosticar os tetos em n finito.
    return (log2(m), log2(4*y*y), log2(m)-log2(4*y*y),
            log2(externo)/x, log2(nos)/x, log2(externo+nos)/x)


def avaliar(pasta):
    linhas, blocos = [], []
    for n in range(N0, N1+1):
        a, d, g, B, y, m = parametros(n)
        if 4*m > a*B**2:
            raise ValueError(("número de saídas", n))
        # Após cancelar Y^6 e elevar ao quadrado, a comparação é exata.
        u, v = y**8, n**d
        termo = "externo" if u > v else ("nos" if u < v else "empate")
        if blocos and blocos[-1][2:] == [g, termo]:
            blocos[-1][1] = n
        else:
            blocos.append([n, n, g, termo])
        if n in AMOSTRA:
            with localcontext() as ctx:
                ctx.prec = 60
                valores = [f"{z:.9f}" for z in medidas(n, d, y, m)]
            linhas.append([n, a, d, g, *valores, termo])
    with (pasta/"escala.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq, lineterminator="\n")
        w.writerow(["n", "a", "d", "g", "log2_M", "log2_4Y2", "log2_M_sobre_4Y2",
                    "C_externo", "C_nos", "C_soma_sem_D", "maior_sem_D"])
        w.writerows(linhas)
    with (pasta/"intervalos.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq, lineterminator="\n")
        w.writerow(["inicio", "fim", "g", "maior_sem_D", "quantidade"])
        w.writerows(row+[row[1]-row[0]+1] for row in blocos)


if __name__ == "__main__":
    avaliar(Path(sys.argv[1]))
