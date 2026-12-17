"""§15.1, conferência por divisibilidade de polinômios, sem eliminação matricial."""
import csv
from itertools import product
from math import comb
from pathlib import Path
import sys


def exigir(valor, *obs):
    if not valor:
        raise ValueError(obs)


def formas(p):
    # Ordem de monômios diferente da implementação C++.
    for i in range(6):
        for resto in product(range(p), repeat=5-i):
            yield (0,)*i + (1,) + resto


def candidatos(p, s):
    # Para haver defeito em s=d+2, a exclusão deve anular-se em 2s pontos.
    # Pré-contar raízes em y por linha, com igualdade exata no corpo.
    dados = {(a, b, c): sum((a*y*y+b*y+c) % p == 0 for y in range(s))
             for a, b, c in product(range(p), repeat=3)}
    total = 0
    lista = []
    for h, a, b, c, w, z in formas(p):
        total += 1
        zeros = 0
        for x in range(s):
            zeros += dados[z, (w*x+b) % p, (c*x*x+a*x+h) % p]
        exigir(zeros <= 2*s, p, s, zeros)
        if zeros == 2*s:
            exigir(c or w or z, p, s)
            lista.append({ij: v for ij, v in zip(
                ((0,0), (1,0), (0,1), (2,0), (1,1), (0,2)), (h,a,b,c,w,z)) if v})
    exigir(total == (p**6-1)//(p-1), p, total)
    return total, lista


def anulador(p, s, eixo):
    # A(T) = T(T-1)...(T-s+1) em cada uma das variáveis.
    a = [1]
    for t in range(s):
        a = [(x-t*y) % p for x, y in zip([0]+a, a+[0])]
    return {((i,0) if eixo == 0 else (0,i)): v for i, v in enumerate(a) if v}


def resto(f, g, p):
    # Divisão por um único polinômio em ordem lexicográfica x > y.
    a, b = max(g)
    inv = pow(g[a,b], -1, p)
    r = f.copy()
    while True:
        chave = max((ij for ij in r if ij[0] >= a and ij[1] >= b), default=None)
        if chave is None:
            return r
        i, j = chave
        coef = inv*r[chave] % p
        for (k, l), v in g.items():
            t = i-a+k, j-b+l
            valor = (r.get(t, 0) - coef*v) % p
            if valor:
                r[t] = valor
            else:
                r.pop(t, None)


def deficiente(g, ax, ay, p):
    # Há combinação linear não trivial de A(x) e A(y) divisível por g?
    a, b = resto(ax, g, p), resto(ay, g, p)
    exigir(a or b, "o mesmo fator não divide os dois anuladores")
    if not a or not b:
        return True
    i = next(iter(a))
    return all((a[i]*b.get(t, 0)-b.get(i, 0)*a.get(t, 0)) % p == 0 for t in a.keys() | b.keys())


def conferir(arquivo):
    with arquivo.open(newline="", encoding="ascii") as f:
        tabela = list(csv.reader(f))
    obtida = [list(map(int, linha)) for linha in tabela[1:]]
    esperada = []
    total = falhas = 0
    print("p d lado formas zeros_maximos deficientes")
    for p in (5, 7, 11):
        for d in range(2, 5):
            s = d+2
            if s+1 > p:
                continue
            formas_p, lista = candidatos(p, s)
            ax, ay = (anulador(p, s, i) for i in (0, 1))
            defeitos = sum(deficiente(g, ax, ay, p) for g in lista)
            n = comb(d+2, 2)
            # A(x) e A(y) são coprimos. O núcleo na fronteira tem dimensão ≤ 1.
            esperada.append([p, d, 2, s, formas_p, n, n-int(defeitos > 0), defeitos])
            esperada.append([p, d, 2, s+1, formas_p, n, n, 0])
            print(p, d, s, formas_p, len(lista), defeitos)
            total += formas_p
            falhas += defeitos
    exigir(esperada == obtida, "C++ divergiu", esperada, obtida)
    print(f"lado=d+2: {falhas}/{total} com núcleo não trivial")
    print(f"lado=d+3: 0/{total} com núcleo não trivial")


if __name__ == "__main__":
    conferir(Path(sys.argv[1]))
