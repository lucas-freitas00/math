"""Confere os dois tetos e a distribuição por expoente com inteiros."""
from math import isqrt

def verificar(n):
    L = (n-1).bit_length()
    k = 1 + isqrt((L-1)//12)
    a = 1 + isqrt(n-1)
    d = 1 + isqrt((12*n-1)//L)
    if not (k-1)*d < a <= k*d:
        raise ArithmeticError(n)

for n in range(2, 2**20+1):
    verificar(n)
for L in range(1, 4097):
    verificar(2**(L-1)+1)
    verificar(2**L)

for K in (4, 16, 64, 256):
    faixas = [0]*6
    for L in range(1, 12*K*K+1):
        k = 1 + isqrt((L-1)//12)
        faixas[6*k-1-isqrt(3*L-1)] += 1
    for j, total in enumerate(faixas):
        soma = sum((6*k-j)**2//3 - (6*k-j-1)**2//3 for k in range(1, K+1))
        if soma != total:
            raise ArithmeticError((K, j))
    print(K, sum(faixas), *faixas)
