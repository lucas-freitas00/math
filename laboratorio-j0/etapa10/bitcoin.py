"""Confere só a reconstrução pública de pontos nas abscissas fixas do BIP 340."""
from collections import Counter
import csv
from hashlib import sha256
from itertools import groupby
from pathlib import Path
import sys

P = 2**256 - 2**32 - 977
EXPOENTE = (P+1)//4
# Comprimentos matemáticos documentados em secp256k1_fe_sqrt. Ver bitcoin.md.
COMPRIMENTOS = (1, 2, 3, 6, 9, 11, 22, 44, 88, 176, 220, 223)
CSV_SHA = "01c8cabba63b4c9b2f44c975902990086a4fe56eee9d265b187d1e2c1d98ccfb"


def conferir(condicao, mensagem):
    if not condicao:
        raise ArithmeticError(mensagem)


def contar(limite):
    """Enumera decomposições por pares não ordenados, nunca ultrapassando 22 sem produzi-lo."""
    custos = Counter()

    def visitar(seq, restantes, quadraturas):
        topo = seq[-1]
        if topo == 223:
            custos[quadraturas] += 1
            return
        if restantes == 0 or (topo << restantes) < 223:
            return
        alvo = 22 if topo < 22 else 223
        if topo < 22 and (restantes < 4 or (topo << (restantes-4)) < 22):
            return  # De 22 até 223 são necessárias pelo menos quatro junções.
        for i, maior in enumerate(seq):
            for menor in seq[:i+1]:
                proximo = maior+menor
                if topo < proximo <= alvo:
                    visitar(seq+(proximo,), restantes-1, quadraturas+menor)

    visitar((1,), limite, 0)
    return custos


def potencia_binaria(c):
    y, q, m = c, 0, 0
    for bit in bin(EXPOENTE)[3:]:
        y = y*y % P
        q += 1
        if bit == "1":
            y = y*c % P
            m += 1
    return y, q, m


def potencia_blocos(c):
    """Compõe as sequências de uns do expoente a partir dos comprimentos públicos."""
    tabela = {1: c}
    q, m = 0, 0
    for a, n in zip(COMPRIMENTOS, COMPRIMENTOS[1:]):
        b = n-a
        conferir(1 <= b <= a and b in tabela, n)
        y = tabela[a]
        for _ in range(b):
            y = y*y % P
        tabela[n] = y*tabela[b] % P
        q, m = q+b, m+1
    grupos = [(bit, len(list(g))) for bit, g in groupby(bin(EXPOENTE)[2:])]
    conferir(grupos == [("1", 223), ("0", 1), ("1", 22), ("0", 4),
                        ("1", 2), ("0", 2)], "decomposição do expoente")
    y = tabela[grupos[0][1]]
    for bit, tamanho in grupos[1:]:
        for _ in range(tamanho):
            y = y*y % P
        q += tamanho
        if bit == "1":
            y = y*tabela[tamanho] % P
            m += 1
    return y, q, m


def principal():
    dados = (Path(__file__).resolve().parents[1] / "etapa8" / "bip0340.csv").read_bytes()
    conferir(sha256(dados).hexdigest() == CSV_SHA, "versão dos vetores")
    entradas = [(int(d["index"]), int(d["public key"], 16))
                for d in csv.DictReader(dados.decode("ascii").splitlines())]
    conferir([i for i, _ in entradas] == list(range(19)), "índices")
    stats = Counter()
    for i, x in entradas:
        if x >= P:
            resultado = "fora_do_campo"
        else:
            c = (x*x*x+7) % P
            u, q, m = potencia_binaria(c)
            v, qb, mb = potencia_blocos(c)
            conferir(u == v == pow(c, EXPOENTE, P), ("potência", i))
            conferir((q, m, qb, mb) == (253, 246, 253, 13), ("operações", i))
            if v*v % P != c:
                resultado = "sem_raiz"
            else:
                par = P-v if v % 2 else v
                conferir(0 <= par < P and par % 2 == 0 and par*par % P == c, ("ponto", i))
                resultado = "ponto_par"
        conferir(resultado == {5: "sem_raiz", 14: "fora_do_campo"}.get(i, "ponto_par"), i)
        stats[resultado] += 1
        print(f"vetor={i:02d} lift_x={resultado}")
    print(f"linhas={len(entradas)} x_distintos={len(set(x for _, x in entradas))} "
          f"potencias={len(entradas)-stats['fora_do_campo']} pontos={stats['ponto_par']} "
          f"sem_raiz={stats['sem_raiz']} fora_do_campo={stats['fora_do_campo']}")
    print("potencia_binaria quadraturas=253 produtos_gerais=246")
    print("potencia_blocos quadraturas=253 produtos_gerais=13")
    conferir(not contar(10), "cadeia curta inesperada")
    custos = contar(11)
    conferir(sum(custos.values()) == 378 and min(custos) == 222 and custos[222] == 268,
             "enumeração de cadeias")
    print("juncoes_ate_10=0 juncoes_11=378 minimo_quadraturas_blocos=222 empates=268")
    for custo, total in sorted(custos.items()):
        print(f"quadraturas_blocos={custo} sequencias={total}")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("Este ensaio usa apenas o CSV público fixo.")
    principal()
