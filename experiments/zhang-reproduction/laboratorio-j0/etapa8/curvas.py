"""Curvas sintéticas e trios de avaliação para a família da seção 5."""
import csv
from itertools import islice
from math import isqrt
import sys


BITS = (12, 15, 18, 21, 24, 27, 30)
CAMPOS = 4
TRIOS = 8


def exigir(condicao, motivo):
    if not condicao:
        raise ArithmeticError(motivo)


def primo(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def candidatos(bits):
    """Representações 4p=t²+27v² em ordem de (v, |t|)."""
    minimo, maximo = 1 << (bits-1), (1 << bits)-1
    for v in range(1, isqrt(4*maximo//27)+1, 2):
        z = 27*v*v
        inicio = isqrt(max(0, 4*minimo-z-1))+1
        fim = isqrt(4*maximo-z)
        for x in range(inicio | 1, fim+1, 2):
            if x % 3 == 0:
                continue
            t = x if x % 3 == 1 else -x
            p = (x*x+z)//4
            n = p+1-t
            if p % 12 != 7 or n == p or n <= 3 or n.bit_length() != bits:
                continue
            if primo(p) and pow(28, (p-1)//6, p) == p-1 and primo(n):
                exigir(p.bit_length() == bits and t % 3 == 1, "faixa ou sinal")
                exigir(t*t+z == 4*p, "norma")
                yield p, n


def soma(p, P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    u, v = Q
    if x == u:
        if (y+v) % p == 0:
            return None
        m = 3*x*x * pow(2*y, -1, p) % p
    else:
        m = (v-y) * pow(u-x, -1, p) % p
    X = (m*m-x-u) % p
    return X, (m*(x-X)-y) % p


def ordem(p, n, P):
    """Certificado pelo ponto afim P, pelo primo n e pelo intervalo de Hasse."""
    exigir((P[1]**2-P[0]**3-7) % p == 0, "testemunha fora da curva")
    R = None
    for bit in bin(n)[2:]:
        R = soma(p, R, R)
        if bit == "1":
            R = soma(p, R, P)
    exigir(R is None and p+1+isqrt(4*p) < 2*n, "certificado de Hasse")
    if p < (1 << 15):
        quadrados = {y*y % p for y in range(1, (p+1)//2)}
        total = 1
        for x in range(p):
            r = (x**3+7) % p
            total += 1 if r == 0 else 2*int(r in quadrados)
        exigir(total == n, "contagem direta")


def admitem_produto(p, pontos):
    (x, y), (u, v), (z, w) = pontos
    U = 2*y*(y+v)+3*x*x*(u-x)
    B = (u-x)*(w+y)+(z-x)*(v-y)
    return U % p != 0 and B % p != 0


def conferir_colisao(p, pontos, nos):
    """Confere, sem substituir o caso, as hipóteses locais da etapa 7."""
    x, u, z = (pt[0] for pt in pontos)
    r, s, t = nos
    h = (s-r) * pow((s-r)-(u-x), -1, p) % p
    X = (r+h*(x-r)) % p
    eta = (t+h*(z-t)-X) % p
    a1, a6 = (1-h) % p, (h+6*h*h) % p
    E = ((a1*X)**2+4*(X**3+a6)) % p
    psi3 = (3*X**4+a1*a1*X**3+12*a6*X+a1*a1*a6) % p
    exigir(h not in (0, 1) and eta*E*psi3 % p != 0, "colisão degenerada")


def trios(p):
    """Oito trios disjuntos em x, todos com ordenadas não nulas."""
    nos = [u*pow(1-u, -2, p) % p for u in (2, 3, 4)]
    exigir(len(set(nos)) == 3, "nós coincidentes")
    pontos, declives = [], set()
    for j in range(1, p):
        x = j*(p//29) % p
        inclinacao = (x-nos[len(pontos)]) % p
        if x in nos or inclinacao in declives:
            continue
        rhs = (x**3+7) % p
        raiz = pow(rhs, (p+1)//4, p)
        if not raiz or raiz*raiz % p != rhs:
            continue
        y = raiz if j % 2 else p-raiz
        pontos.append((x, y))
        declives.add(inclinacao)
        if len(pontos) == 3:
            if admitem_produto(p, pontos):
                conferir_colisao(p, pontos, nos)
                yield tuple(pontos)
            pontos, declives = [], set()


def gerar():
    for bits in BITS:
        campos = sorted(islice(candidatos(bits), CAMPOS))
        exigir(len({p for p, _ in campos}) == CAMPOS, "quantidade de campos")
        for p, n in campos:
            casos = list(islice(trios(p), TRIOS))
            exigir(len({x for trio in casos for x, _ in trio}) == 3*TRIOS,
                   "quantidade de abscissas disjuntas")
            ordem(p, n, casos[0][0])
            for k, trio in enumerate(casos, 1):
                yield (bits, p, n, k, *(valor for par in trio for valor in par))


if __name__ == "__main__":
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow("bits,p,n,trio,x1,y1,x2,y2,x3,y3".split(","))
    saida.writerows(gerar())
