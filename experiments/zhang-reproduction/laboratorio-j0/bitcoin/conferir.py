"""Conferência por aritmética inteira. Sem parâmetros de carteira ou dados de rede."""
import csv
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

PASTA = Path(__file__).resolve().parent
P = 2**256 - 2**32 - 977
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
LIMITE = 2**20 - 1
CABECALHO = "p,n,periodo_ponto,ciclos_ponto,periodo_x,ciclos_x,periodo_x3,ciclos_x3"


def exigir(condicao, *contexto):
    if not condicao:
        raise ValueError(contexto)


def certificados(caminho):
    """Cada linha fornece uma testemunha de ordem q-1 e usa só primos já verificados."""
    conhecidos = {}
    literais = []
    with caminho.open(encoding="ascii", newline="") as f:
        linhas = csv.reader(f)
        exigir(next(linhas) == ["q", "testemunha", "fatores_de_q_menos_um"], "cabeçalho")
        for texto, base, fatores in linhas:
            q, a = int(texto), int(base)
            exigir(q not in conhecidos and 1 < q <= P and 1 <= a < q, "certificado", q)
            partes = {}
            for termo in fatores.split():
                l, e = map(int, termo.split("^"))
                exigir(l in conhecidos and l not in partes and 1 <= e <= 255, q, l, e)
                partes[l] = e
            exigir(prod(l**e for l, e in partes.items()) == q-1, q, "produto")
            exigir(pow(a, q-1, q) == 1, q, "retorno")
            for l in partes:
                exigir(gcd(pow(a, (q-1)//l, q)-1, q) == 1, q, "ordem", l)
            conhecidos[q] = partes
            repetidos = [l for l, e in partes.items() for _ in range(e)]
            literais.append(f"⟨{q}, {a}, {repetidos}⟩")
    exigir(P in conhecidos and N in conhecidos, "p ou n não certificado")
    lean = (PASTA/"Periodo.lean").read_text(encoding="utf-8")
    exigir("def arvore : List Cert := [\n  " + ",\n  ".join(literais) + "]" in lean,
           "as duas versões dos certificados devem coincidir")
    return conhecidos


def classe_sete(p, t, b):
    """Testa a classe c=7 usando o diferencial e os pontos de ordens 2 e 3."""
    a = (t+b)//2
    if (a+b) % 3 != 2 or pow(7, (p-1)//2, p) != p-1:
        return False
    beta = -a * pow(b, -1, p) % p
    exigir((beta*beta+beta+1) % p == 0, "raiz cúbica", p)
    return pow(7, (p-1)//3, p) == pow(beta, 1+a%2, p)


def periodo(p, n, fatores):
    """Ordem de p módulo n por remoção sucessiva dos divisores de n−1."""
    k = n-1
    for l in fatores:
        while k % l == 0 and pow(p, k//l, n) == 1:
            k //= l
    exigir(pow(p, k, n) == 1, p, n, "retorno")
    exigir(all(pow(p, k//l, n) != 1 for l in fatores if k % l == 0), p, "minimalidade")
    return k


def perfil(n, k):
    linha = []
    for d in (1, 2, 6):
        passo = k // gcd(d, k)
        exigir((n-1) % (passo*d) == 0, "período", n, d)
        linha.extend([passo, (n-1)//(d*passo)])
    return tuple(linha)


def padrao():
    tabela = certificados(PASTA/"pratt.csv")
    t = P+1-N
    b = isqrt((4*P-t*t)//3)
    exigir(4*P == t*t+3*b*b and (t+b) % 2 == 0 and classe_sete(P, t, b),
           "norma e caracteres")
    k = periodo(P, N, tabela[N])
    exigir(P % 24 == 7 and N % 24 == 1 and N < P, "congruências")
    exigir(k*6 == N-1 and gcd(6, k) == 2 and pow(P, k//2, N) == N-1, "perfil")
    exigir(gcd(N, P**6-1) == 1, "coincidência imediata")
    print(f"Certificados de primalidade verificados = {len(tabela)}")
    print(f"p = {P}\nn = {N}\nt = {t}\nB = {b}\nK = {k}")
    print("Ponto, x e x³ (período e número de ciclos) =", perfil(N, k))
    print("Resíduos p^(K/q) mod n para cada primo q que divide K")
    for q in tabela[N]:
        if k % q == 0:
            print(q, pow(P, k//q, N))
    return perfil(N, k)[1::2]


def crivo():
    primo = bytearray(b"\1")*(LIMITE+1)
    primo[0:2] = b"\0\0"
    for l in range(2, isqrt(LIMITE)+1):
        if primo[l]:
            primo[l*l::l] = bytes((LIMITE-l*l)//l+1)
    return primo


def candidatos(primo):
    # O filtro inicial implica t=p+1−n=7 (mod 24) e t>1.
    # A norma de Eisenstein implica t² + 3B² = 4p com |B| ímpar.
    curva = {}
    for t in range(7, isqrt(4*LIMITE)+1, 24):
        for b in range(1, isqrt((4*LIMITE-t*t)//3)+1, 2):
            p = (t*t+3*b*b)//4
            n = p+1-t
            if p < 131 or p % 24 != 7 or not primo[p] or not primo[n]:
                continue
            if classe_sete(p, t, b):
                exigir(p not in curva, "mais de uma ordem", p)
                curva[p] = n
    return curva


def fatores_pequenos(n):
    l = 2
    while l*l <= n:
        if n % l == 0:
            yield l
            while n % l == 0:
                n //= l
        l += 1
    if n > 1:
        yield n


def conferir(caminho, alvo):
    primo = crivo()
    campos = sum(primo[p] for p in range(131, LIMITE+1) if p % 24 == 7)
    esperadas = candidatos(primo)
    hist = Counter()
    afins = previas = 0
    mesmas, parciais = [], []
    with caminho.open(encoding="ascii", newline="") as f:
        reader = csv.reader(f)
        exigir(next(reader) == CABECALHO.split(","), "cabeçalho")
        for p in sorted(esperadas):
            n = esperadas[p]
            k = periodo(p, n, tuple(fatores_pequenos(n-1)))
            pad = perfil(n, k)
            linha = tuple(map(int, next(reader, ())))
            exigir(linha == (p, n, *pad), "divergência", p, n, pad, linha)
            afins += n-1
            previas += p < 65536
            hist[gcd(k, 6)] += 1
            if pad[1::2] == alvo:
                mesmas.append((p, n))
            elif pad[1] == alvo[0]:
                parciais.append((p, n))
        exigir(next(reader, None) is None, "registros excedentes")
    print(f"Campos examinados = {campos}, curvas estritas = {len(esperadas)}")
    print(f"Até 65535 = {previas}, acima = {len(esperadas)-previas}, pontos afins = {afins}")
    print("Distribuição de mdc(K,6) =", sorted(hist.items()))
    print("Mesmas contagens dos três tipos de ciclos (p,n) =", mesmas)
    print("Seis ciclos de pontos, diferença em x³ (p,n) =", parciais)


if __name__ == "__main__":
    conferir(Path(sys.argv[1]), padrao())
