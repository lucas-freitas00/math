"""Auditoria por eliminação reversa e execução em F_101[X]/(X^9)."""
import csv
from functools import cache
import sys

METODOS = ("otima", "binaria", "janela", "compacta")
P, N, LARGURA = 101, 9, 17


def exigir(ok, onde):
    if not ok:
        raise ArithmeticError(onde)


# O estado contém apenas os expoentes >1 ainda necessários. Desfazer a última
# soma é diferente de enumerar as continuações de um prefixo crescente.
@cache
def retroceder(fila, saldo, extra, teto):
    if not fila:
        if saldo == 0:
            return 0, ()
        return None
    if len(fila) > saldo or any(v > (1 << (saldo-j)) for j, v in enumerate(fila)):
        return None
    maior = fila[0]
    resto = set(fila[1:])
    melhor = None
    for x in range(max(1, maior-(1 << (saldo-1))), maior//2+1):
        y = maior-x
        m = extra*int(x != y)
        anterior = (resto | {x, y})-{1}
        if len(anterior)+2 > teto or saldo < 1+m:
            continue
        rec = retroceder(tuple(sorted(anterior, reverse=True)), saldo-1-m, extra, teto)
        if rec is not None:
            atual = rec[0]+m, rec[1]+((x, y),)
            if melhor is None or atual < melhor:
                melhor = atual
    return melhor


def buscar(s, extra):
    fim = s.bit_length()-1+(1+extra)*(s.bit_count()-1)
    fila = (s,) if s > 1 else ()
    for peso in range((s-1).bit_length(), fim+1):
        candidatas = []
        # k expoentes pendentes, fora o 1, requerem ao menos k−1
        # bifurcações entre operandos distintos e ainda k instruções.
        teto = min(peso+1, (peso+extra+1)//(extra+2)+2)
        for p in range(1, teto+1):
            rec = retroceder(fila, peso, extra, p)
            if rec is not None:
                candidatas.append((rec[0], p, rec[1]))
                if not extra:
                    break
        if candidatas:
            return min(candidatas)[1:]
    raise ArithmeticError(s)


def ler(arquivo, nomes):
    cabecalho = ["s", "passos", "pico", "pares"]
    if len(nomes) != 1:
        cabecalho.insert(1, "metodo")
    tabela = {}
    with open(arquivo, encoding="utf-8", newline="") as f:
        linhas = csv.DictReader(f)
        exigir(linhas.fieldnames == cabecalho, arquivo)
        for row in linhas:
            exigir(None not in row and None not in row.values(), row)
            s, nome = int(row["s"]), row.get("metodo", "otima")
            par = row["pares"]
            pares = tuple(tuple(map(int, item.split("+"))) for item in par.split(";")) if par else ()
            exigir((s, nome) not in tabela and len(pares) == int(row["passos"]), row)
            tabela[s, nome] = int(row["pico"]), pares
    exigir(tabela.keys() == {(s, m) for s in range(1, 88) for m in nomes}, arquivo)
    return tabela


def referencias():
    # Forma escolar em ordem crescente do grau. Inclui um divisor de zero.
    for base in ((0, 1, 1, 0, 0, 0, 0, 0, 0),
                 (1, 1, 0, 0, 0, 0, 0, 0, 0),
                 (7, 11, 100, 15, 97, 33, 27, 70, 24),
                 (100,)*N):
        pot = [(1,)+(0,)*(N-1)]
        for _ in range(87):
            a = pot[-1]
            pot.append(tuple(sum(a[j]*base[i-j] for j in range(i+1)) % P for i in range(N)))
        yield pot


def empacotar(a):
    return sum(v << (j*LARGURA) for j, v in enumerate(a))


def checar(s, pico, pares, refs):
    # Cada vetor está vivo do nascimento ao último uso, inclusive.
    nascimento = {1: 0}
    fim = {1: len(pares)}
    ultimo = 1
    for j, (a, b) in enumerate(pares, 1):
        exigir(a in nascimento and b in nascimento and a <= b and ultimo < a+b <= s, (s, j))
        ultimo = a+b
        nascimento[ultimo] = j
        for v in (a, b):
            if v != 1:
                fim[v] = j
    fim[s] = len(pares)
    exigir(ultimo == s and nascimento.keys() == fim.keys(), (s, pares))
    calculado = max(sum(i <= j <= fim[v] for v, i in nascimento.items())
                    for j in range(len(pares)+1))
    exigir(calculado == pico, (s, pares, pico, calculado))
    for pot in refs:
        dados = {1: empacotar(pot[1])}
        for a, b in pares:
            mul = dados[a]*dados[b]
            saida = tuple(((mul >> (j*LARGURA)) & ((1 << LARGURA)-1)) % P for j in range(N))
            exigir(saida == pot[a+b], (s, a, b))
            dados[a+b] = empacotar(saida)
        exigir(dados[s] == empacotar(pot[s]), s)
    m = sum(a != b for a, b in pares)
    return len(pares), pico, len(pares)+m


def piso_distintos(s):
    # Cada soma não duplicada pode no máximo dobrar o número de bits 1.
    # Com só duas somas, quatro bits exigem duas cópias do mesmo binômio.
    pos = [i for i in range(s.bit_length()) if (s >> i) & 1]
    if len(pos) == 4 and pos[0]+pos[3] != pos[1]+pos[2]:
        return 3
    return (len(pos)-1).bit_length()


def principal(otimas, metodos):
    exigir(N*(P-1)**2 < (1 << LARGURA), "transporte de dígitos")
    dados = ler(otimas, METODOS[:1]) | ler(metodos, METODOS[1:])
    refs = list(referencias())
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow(["s"]+[m+"_"+c for m in METODOS for c in ("passos", "pico", "peso")])
    for s in range(1, 88):
        linha = [s]
        for m in METODOS:
            registro = dados[s, m]
            passos, pico, peso = checar(s, *registro, refs)
            if m in ("otima", "compacta"):
                exigir(registro == buscar(s, int(m == "compacta")), (s, m, registro))
            if m == "binaria":
                exigir(pico <= 3 and passos == s.bit_length()+s.bit_count()-2, (s, m))
                exigir(peso == passos+s.bit_count()-1, (s, peso))
            if m == "compacta":
                exigir(pico <= 4 and (passos, pico) == tuple(linha[1:3]), (s, m))
                exigir(peso-passos == piso_distintos(s), (s, m, peso))
            linha.extend((passos, pico, peso))
        saida.writerow(linha)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Uso: python3 -IBS auditar.py otimas.csv metodos.csv")
    principal(*sys.argv[1:])
