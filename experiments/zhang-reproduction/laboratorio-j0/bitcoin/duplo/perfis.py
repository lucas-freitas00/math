"""Censo por norma e caracteres para y² = x³ + 7, com 2²⁰ ≤ p < 2²⁶."""
import csv
from math import gcd, isqrt
import sys


MINIMO = 2**20
MAXIMO = 2**26 - 1


def divisores():
    """Basta testar os divisores primos até a raiz de MAXIMO."""
    limite = isqrt(MAXIMO)
    crivo = bytearray(b"\1") * (limite + 1)
    for q in range(2, limite + 1):
        if crivo[q]:
            yield q
            for i in range(q*q, limite + 1, q):
                crivo[i] = 0


PRIMOS = tuple(divisores())


def primo(m):
    for q in PRIMOS:
        if q*q > m:
            break
        if m % q == 0:
            return False
    return m >= 2


def candidatos():
    # t = p+1-n > 1 é 7 mod 24. Escreva 4p = t² + 3b², com b ímpar positivo.
    # Dividir 4(n-1) = t(t-4) + 3b² por 3 dá b² + t(t-4)/3 = 256r.
    # Como r = ±1 mod 6, basta consultar duas classes de quadrados mod 1536.
    # O quadrado de b não muda módulo 1536 quando somamos 768 a b.
    residuos = {}
    for b in range(1, 768, 2):
        residuos.setdefault(b*b % 1536, []).append(b)
    for t in range(7, isqrt(4*MAXIMO) + 1, 24):
        teto = isqrt((4*MAXIMO - t*t)//3)
        for sinal in (1, -1):
            resto = (sinal*256 - t*(t-4)//3) % 1536
            for inicio in residuos.get(resto, ()):
                for b in range(inicio, teto+1, 768):
                    p = (t*t + 3*b*b)//4
                    n = p + 1 - t
                    # Ordem prima n > 7 exclui pontos de ordem 3 em x=0.
                    # Logo (7/p) = -1 e, como p = 3 mod 4, (p/7) = 1.
                    if p >= MINIMO and p % 7 in (1, 2, 4) and n % 7:
                        yield p, n, t, b


def classe_sete(p, t, b):
    """Identifica a unidade de Eisenstein pelas ações nas torções de 3 e 2."""
    a = (t+b)//2
    if (a+b) % 3 != 2 or pow(7, (p-1)//2, p) != p-1:
        return False
    # β = −a/b. Em E[2], a+bφ age como β se a par e como β² = −1−β se ímpar.
    z = pow(7, (p-1)//3, p)
    return (b*z - (a-b if a % 2 else -a)) % p == 0


def fatores(m):
    for q in PRIMOS:
        if q*q > m:
            break
        if m % q == 0:
            yield q
            while m % q == 0:
                m //= q
    if m > 1:
        yield m


def ordem(a, n, base):
    k = n-1
    for q in base:
        while k % q == 0 and pow(a, k//q, n) == 1:
            k //= q
    if pow(a, k, n) != 1 or any(k % q == 0 and pow(a, k//q, n) == 1 for q in base):
        raise ArithmeticError((a, n, k))
    return k


def perfis():
    vistos = set()
    for p, n, t, b in candidatos():
        r, resto = divmod(n-1, 192)
        if resto or gcd(r, 6) != 1 or p % 24 != 7 or not 1 < n < p <= MAXIMO:
            raise ArithmeticError((p, n, t, b))
        if not (primo(p) and primo(n) and classe_sete(p, t, b)):
            continue
        if p in vistos:
            raise ValueError(f"mais de uma ordem para p={p}")
        vistos.add(p)
        base = tuple(fatores(n-1))
        yield p, n, r, *(ordem(a, n, base) for a in (p, 2, 2*p))


if __name__ == "__main__":
    csv_saida = csv.writer(sys.stdout, lineterminator="\n")
    csv_saida.writerow(("p", "n", "r", "ord_p", "ord_2", "ord_2p"))
    csv_saida.writerows(sorted(perfis()))
