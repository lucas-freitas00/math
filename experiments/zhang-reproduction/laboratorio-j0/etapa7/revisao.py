"""Verificações independentes do lema de grau e de sua família extrema."""
from itertools import product
from math import comb


def exigir(condicao):
    if not condicao:
        raise ArithmeticError("Inconsistência na verificação do grau")


def determinante(a):
    """Bareiss sobre os inteiros. Aceita matrizes singulares."""
    anterior = sinal = 1
    for i in range(len(a)-1):
        linha = a[i]
        if not linha[i]:
            k = next((k for k in range(i+1, len(a)) if a[k][i]), None)
            if k is None:
                return 0
            sinal = -sinal
            a[i], a[k] = a[k], a[i]
            linha = a[i]
        for outra in a[i+1:]:
            for j in range(i+1, len(a)):
                num = outra[j]*linha[i]-outra[i]*linha[j]
                exigir(num % anterior == 0)
                outra[j] = num // anterior
        anterior = linha[i]
    return sinal*a[-1][-1]


def matriz(m, x1, x2, alfa):
    # Coeficientes de Hasse de X^j e X^j Y nos dois ramos no infinito.
    a = []
    for x, c in ((x1, 0), (x2, -alfa)):
        for h in range(m):
            f = [comb(j, h)*x**(j-h) if j >= h else 0 for j in range(m+1)]
            a.append(f+[c*t for t in f[1:m]])
    return a


def peso(v):
    u = sum(map(abs, v))
    colunas = [0]+[i//2+i%2 for i in range(2, u+1)]
    linhas = sum(comb(abs(k), 2) for k in v)
    diferencas = sum(max(a*b, 0) for i, a in enumerate(v) for b in v[i+1:])
    return sum(colunas)+linhas-diferencas


def main():
    total = 0
    for v in product(range(-4, 5), repeat=4):
        h = sum(map(abs, v))
        if not h:
            continue
        q = sum(t*t for t in v)
        k4 = 4-h%2
        exigir(4*peso(v) == 4*q-sum(v)**2-k4)
        exigir(4*peso(v)+2*(h*h-q) <= 3*(h*h-1))
        total += 1
    print("Índices de quatro coordenadas conferidos", total)
    for m in range(2, 21):
        a = determinante(matriz(m, 1, 2, 3))
        exigir(abs(a) == 3**(m-1)*(2**m-1))
        exigir(bool(determinante(matriz(m, 1, -1, 3))) == bool(m%2))
        exigir(determinante(matriz(m, 1, 2, 0)) == 0)
    print("Determinantes líderes inteiros para m = 2 a 20 e dois controles por m")


if __name__ == "__main__":
    main()
