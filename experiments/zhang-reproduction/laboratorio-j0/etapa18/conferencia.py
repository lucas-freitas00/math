"""Checagens independentes dos registros de multiplicações e do painel geométrico."""
from collections import Counter
from csv import DictReader, writer
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sys


def exigir(b, msg):
    if not b:
        raise ArithmeticError(msg)


def custos(destino):
    arq = Path("../etapa13/registros/custos.csv")
    exigir(sha256(arq.read_bytes()).hexdigest() ==
           "8bad952258c4992f56794003886f2df63315c7f49e9b1dbef86860f36ed76463", "fonte")
    dados = {}
    with arq.open(encoding="utf-8") as f:
        for row in DictReader(f):
            k, n, m, a, t, p = (int(row[x]) for x in
                               "K N M geracao tabela escalar".split())
            l = k+1
            c = a+n*l+comb(k+2, 3)+n*(n-1+40+2*l)
            exigir(2 <= l <= n and m > 0 and a == n*(n-1)*m, "domínio")
            exigir(t-c == (n+1)*l*m and p-c == n*(l+m), "decomposição")
            exigir((n-1)*t <= 2*n*c and t < 10*c, "limite formal")
            exigir((k,n,m) not in dados, "repetição")
            dados[k,n,m] = t,p,c,a
    exigir(len(dados) == 66, "cobertura")
    with destino.open("w", encoding="utf-8", newline="") as f:
        w = writer(f, lineterminator="\n")
        w.writerow("K N M tabela projecao comum geracao T_por_P T_por_C P_por_C T_por_A".split())
        razoes = {}
        for chave, (t,p,c,a) in dados.items():
            r = Fraction(t,p), Fraction(t,c), Fraction(p,c), Fraction(t,a)
            razoes[chave] = r
            w.writerow((*chave,t,p,c,a,*map(str,r)))
    for i, label in enumerate(["T/P", "T/C", "P/C", "T/A"]):
        z, chave = max((r[i],chave) for chave,r in razoes.items())
        dez = sum(r[i] >= 10 for r in razoes.values())
        print(label, "máximo", z, f"{float(z):.8f}", "em", chave, "atingem 10x", dez)
    t,p,c,a = dados[192,387,1024]
    print("lote 192 387 1024", t,p,c,a, "P-C", p-c,
          "economia adicional máxima", f"{100*(p-c)/p:.6f}%")


def mascaras():
    # Em F2, o suporte é um inteiro de 32 bits. Teste todas as funções afins
    # diretamente, sem calcular posto. Fatores irredutíveis são classificados
    # procurando partições de variáveis em que o suporte é produto cartesiano.
    pares = list(combinations(range(5),2))
    total = Counter()
    for e in (2,3):
        termos = [sum(1 << i for i in t) for t in combinations(range(5), e)]
        sup = [sum(1 << p for p in range(32) if p & t == t) for t in termos]
        afins = [sum(1 << p for p in range(32)
                     if ((p & a).bit_count()+b)%2)
                 for a in range(32) for b in (0,1) if a or b]
        for cod in range(1, 1 << len(termos)):
            h = set()
            pts = 0
            for j, t in enumerate(termos):
                if (cod >> j) & 1:
                    h.add(t)
                    pts ^= sup[j]
            red = False
            for s in range(1,16):
                a = {t & s for t in h}
                b = {t & (31 ^ s) for t in h}
                if 0 not in a and 0 not in b and len(a)*len(b) == len(h):
                    red = True
                    break
            total[e,red,any(pts & v == 0 for v in afins)] += 1
    # Cúbico do pentágono. Cálculo inteiro antes da redução no corpo.
    ciclos = [(i,j,1 if j-i in (1,4) else -1) for i,j in pares]
    visiveis = 0
    for x in product((0,1),repeat=5):
        h = sum(c*prod(x[k] for k in range(5) if k not in (i,j)) for i,j,c in ciclos)
        exigir((h != 0) == (sum(x) == 3) and h*(sum(x)-3) == 0, "pentágono")
        visiveis += int(h != 0)
    exigir(visiveis == 10, "suporte")
    print("Pentágono em inteiros, suporte", visiveis, "de 32, produto identicamente nulo na grade")
    return total


def contagem(p, e):
    # Número de classes redutíveis em grau 2 ou 3, por fatoração única.
    # Distribua os cinco índices em suportes disjuntos de formas lineares.
    def lineares(n, fatores):
        if fatores == 0:
            return 1
        return sum(comb(n,j)*(p-1)**(j-1)*lineares(n-j, fatores-1)
                   for j in range(1,n+1))
    if e == 2:
        return lineares(5,2)//2
    # Linear vezes quadrática irredutível, ou três lineares sem ordem.
    soma = lineares(5,3)//6
    for j in range(1,4):
        n = 5-j
        quad = (p**comb(n,2)-1)//(p-1)-lineares(n,2)//2
        soma += comb(5,j)*(p-1)**(j-1)*quad
    return soma


def comparar(arq):
    total = mascaras()
    chaves = set()
    with arq.open(encoding="utf-8") as f:
        for row in DictReader(f):
            p,e,n,ir,pi,r,pr = map(int,row.values())
            exigir((p,e) not in chaves, "repetição")
            chaves.add((p,e))
            exigir(n == ir+r == (p**10-1)//(p-1), "classes")
            exigir(r == pr == contagem(p,e), "redutíveis")
            if p == 2:
                exigir((ir-pi,pi,r) == (total[e,False,False],total[e,False,True],
                                          total[e,True,True]), "revisão binária")
            else:
                exigir(pi == 0, "extensão A5")
            print("Conferido",p,e,"redutíveis",r,"perdas irredutíveis",pi)
    exigir(chaves == set(product((2,3),repeat=2)), "painel incompleto")


if __name__ == "__main__":
    custos(Path(sys.argv[1]))
    comparar(Path(sys.argv[2]))
