"""Intervalos inteiros para o fator explícito da seção 10, em índices abstratos."""
from decimal import Decimal, localcontext
from math import isqrt

CASOS = (1, 2, 3, 4, 5, 8, 12, 16, 24, 32, 48, 64)
DIGITOS = 9
ESCALA = 10**DIGITOS


def exigir(cond):
    if not cond:
        raise ArithmeticError("Falha no certificado das escalas")


def formatar(x):
    sinal = "-" if x < 0 else ""
    return f"{sinal}{abs(x)//ESCALA}.{abs(x)%ESCALA:0{DIGITOS}d}"


def conferir_pequeno(n, L, g, d, h, limites):
    """Controle independente só nos três menores exemplos, por avaliação direta."""
    with localcontext() as ctx:
        ctx.prec = 50
        Y = Decimal(((1 << h)+1)**g)
        N = Decimal(n)
        F = Y**10+Y**6*(N**d).sqrt()
        logF = F.ln()/Decimal(2).ln()
        taxa = logF/(N*L).sqrt()
        residuo = logF/N.sqrt()-Decimal(12*L).sqrt()
        a, b, c, e = limites
        exigir(a <= residuo*ESCALA <= b and c <= taxa*ESCALA <= e)


def linha(k, familia, L):
    n = 1 << L
    a = 1+isqrt(n-1)
    d = 1+isqrt((12*n-1)//L)
    g = (a+d-1)//d
    h = 2*((n+2*a-1)//(2*a))
    exigir((a-1)**2 < n <= a*a and (d-1)**2*L < 12*n <= d*d*L)
    exigir((g-1)*d < a <= g*d and (h-2)*a < n <= h*a)
    exigir(g == (k if familia == "base" else k+1))

    # Para log₂ B = h + ε, temos 0 < ε < 2^(1-h).
    # A checagem abaixo dá 20 g ε < 1/ESCALA sem construir B.
    exigir((20*g*ESCALA).bit_length() <= h-1)
    a2, b2 = 20*g*h, 12*g*h+L*d
    maior = "externo" if a2 >= b2 else "local"
    m = max(a2, b2)

    # m ≤ 2 log₂ F < m + 2 + 1/ESCALA. Raízes e divisões inteiras
    # arredondam os extremos para fora, inclusive quando n não é quadrado.
    def intervalo(v):
        inf = isqrt((m*ESCALA)**2 // (4*v))
        sup = 1+isqrt(((m+2)*ESCALA+1)**2 // (4*v))
        return inf, sup

    lo, hi = intervalo(n)
    base = 12*L*ESCALA**2
    raiz = isqrt(base)
    inf = lo-raiz-int(raiz*raiz < base)
    sup = hi-raiz
    tlo, thi = intervalo(n*L)
    limites = inf, sup, tlo, thi
    exigir(inf <= sup and tlo <= thi)
    if k == 1:
        conferir_pequeno(n, L, g, d, h, limites)
    print(k, familia, L, g, maior, *(formatar(x) for x in limites), sep=",")


if __name__ == "__main__":
    print("k,familia,log2_n,g,termo,residuo_inf,residuo_sup,taxa_inf,taxa_sup")
    for k in CASOS:
        linha(k, "base", 12*k*k)
        linha(k, "salto", 12*k*k+1)
        linha(k, "meio", 12*k*k+12*k+3)
