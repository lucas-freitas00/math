"""Colisões simultâneas em y² = x³ - 1. Todos os dados são sintéticos."""

from collections import Counter
from itertools import combinations, permutations, product, zip_longest

P = 101
K = 6
UM = (1,)
ZERO = ()


def conferir(condicao, *caso):
    if not condicao:
        raise ArithmeticError(caso)


# Coeficientes em ordem crescente. Só a via dos ramos usa corte.
def pol(*a):
    b = [x % P for x in a]
    while b and not b[-1]:
        b.pop()
    return tuple(b)


def somar(*a):
    return pol(*(sum(linha) for linha in zip_longest(*a, fillvalue=0)))


def escalar(a, c):
    return pol(*(c * x for x in a))


def vezes(a, b):
    if not a or not b:
        return ZERO
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return pol(*r)


def cubica(x):
    return somar(vezes(x, vezes(x, x)), (-1,))


def ordem(a):
    for i, x in enumerate(a):
        if x:
            return i
    raise ArithmeticError("Ordem indeterminada, todos os coeficientes nulos")


# Primeira via. Máscaras registram quais Y_i ocorrem em cada monômio.
def aplicar(f, g, relacoes):
    h = {}
    for m, a in f.items():
        for n, b in g.items():
            c = vezes(a, b)
            repetidos = m & n
            while repetidos:
                bit = repetidos & -repetidos
                c = vezes(c, relacoes[bit.bit_length() - 1])
                repetidos ^= bit
            h[m ^ n] = somar(h.get(m ^ n, ZERO), c)
    return {m: a for m, a in h.items() if a}


def fatores(i, j, x, relacoes, c, d):
    xi, xj = x[i], x[j]
    delta = somar(xj, escalar(xi, -1))
    u = {0: somar(escalar(relacoes[i], 2),
                  escalar(vezes(vezes(xi, xi), delta), 3)),
         (1 << i) | (1 << j): (2,)}
    b = {0: escalar(delta, d),
         1 << i: somar(xj, (-c,)),
         1 << j: somar((c,), escalar(xi, -1))}
    return u, b, ordem(delta)


# Segunda via. Nas fibras ramificadas o parâmetro local é u com t = u².
def cortar(a):
    return pol(*a[:K + 1])


def raiz(x, inicial, ramificado):
    a = cubica(x)
    deslocamento = int(ramificado)
    conferir(all(z == 0 for z in a[:2 * deslocamento]), x)
    a = a[2 * deslocamento:] + (0,) * (K + 1)
    conferir(inicial**2 % P == a[0], x, inicial)
    y = [inicial]
    inverso = pow(2 * inicial, -1, P)
    for h in range(1, K + 1):
        soma = sum(y[j] * y[h - j] for j in range(1, h))
        y.append((a[h] - soma) * inverso % P)
    r = pol(*((0,) * deslocamento + tuple(y))[:K + 1])
    conferir(cortar(vezes(r, r)) == cortar(cubica(x)), x, r)
    return r


def menos_det(linhas):
    parcelas = []
    for perm in permutations(range(3)):
        inversoes = sum(perm[i] > perm[j] for i, j in combinations(range(3), 2))
        termo = UM
        for i, j in enumerate(perm):
            termo = vezes(termo, linhas[i][j])
        parcelas.append(escalar(termo, -((-1) ** inversoes)))
    return cortar(somar(*parcelas))


def dilatar(p, ramificado):
    if not ramificado:
        return p
    return pol(*(c for v in p for c in (v, 0)))


def tabela_ramos(i, j, x, y, c, d, ramificado, fatores_livres):
    resultado = {}
    for e, f in product((1, -1), repeat=2):
        yi, yj = escalar(y[i], e), escalar(y[j], f)
        primeira = (UM, x[i], yi)
        tangente = (ZERO, escalar(yi, 2), escalar(vezes(x[i], x[i]), 3))
        u = menos_det((primeira, tangente, (UM, x[j], escalar(yj, -1))))
        b = menos_det((primeira, (UM, x[j], yj), (UM, (c,), (-d,))))
        for fator, det in zip(fatores_livres[:2], (u, b)):
            termos = []
            for mascara, coef in fator.items():
                termo = dilatar(coef, ramificado)
                if mascara & (1 << i):
                    termo = vezes(termo, yi)
                if mascara & (1 << j):
                    termo = vezes(termo, yj)
                termos.append(termo)
            conferir(cortar(somar(*termos)) == det, i, j, e, f, fator, det)
        delta = somar(x[j], escalar(x[i], -1))
        resultado[e, f] = -ordem(u), ordem(delta) - ordem(b)
    return resultado


class Painel:
    def __init__(self, x, iniciais, q=(0, 10), ramificado=False):
        n = len(x)
        c, d = q
        conferir((d*d - c**3 + 1) % P == 0 and c != x[0][0], q)
        self.relacoes = [cubica(xi) for xi in x]
        self.pares = tuple(combinations(range(n), 2))
        self.sinais = tuple(product((1, -1), repeat=n))
        xx = [dilatar(xi, ramificado) for xi in x]
        yy = [raiz(xi, a, ramificado) for xi, a in zip(xx, iniciais)]
        self.livres = {}
        self.ramos = {}
        for i, j in self.pares:
            dados = fatores(i, j, x, self.relacoes, c, d)
            self.livres[i, j] = dados
            self.ramos[i, j] = tabela_ramos(i, j, xx, yy, c, d, ramificado, dados)

    def medir(self, arestas):
        numerador = {0: UM}
        den = 0
        polos = [0] * len(self.sinais)
        for i, j, r, s in arestas:
            u, b, contato = self.livres[i, j]
            for _ in range(r):
                numerador = aplicar(numerador, u, self.relacoes)
            for _ in range(s):
                numerador = aplicar(numerador, b, self.relacoes)
            den += s * contato
            for k, eps in enumerate(self.sinais):
                pu, pw = self.ramos[i, j][eps[i], eps[j]]
                polos[k] += r * pu + s * pw
        conferir(numerador, arestas)
        livre = max(0, den - min(map(ordem, numerador.values())))
        return livre, polos

    def corte(self, arestas, positivo=False):
        pesos = [(i, j, (s - 2 * r) * self.livres[i, j][2])
                 for i, j, r, s in arestas]
        return max(sum(max(0, h) if positivo else h
                       for i, j, h in pesos if eps[i] != eps[j])
                   for eps in self.sinais)


def nao_ramificado(n, duplo=False):
    x = [pol(5, i % 2, i) if duplo else pol(5, i) for i in range(1, n + 1)]
    return Painel(x, [15] * n)


def completos():
    print("A2-C  n  pares  livre  maior_polo_dos_ramos")
    for n in range(2, 9):
        painel = nao_ramificado(n)
        grafo = [(i, j, 0, 1) for i, j in painel.pares]
        livre, polos = painel.medir(grafo)
        conferir(livre == max(polos) == n * n // 4, n, livre, polos)
        print(f"      {n}  {len(grafo):5}  {livre:5}  {max(polos):20}")


def mistos():
    for duplo in (False, True):
        painel = nao_ramificado(4, duplo)
        falhas = mudancas = total = 0
        for codigos in product(range(4), repeat=len(painel.pares)):
            grafo = [(i, j, k // 2, k % 2)
                     for (i, j), k in zip(painel.pares, codigos) if k]
            livre, polos = painel.medir(grafo)
            correto = painel.corte(grafo)
            ingenuo = painel.corte(grafo, positivo=True)
            conferir(livre == max(polos) == correto, duplo, grafo, livre, polos)
            falhas += ingenuo != livre
            mudancas += ingenuo > 0 == livre
            total += 1
        conferir(falhas >= mudancas > 0 and total == 4096, total, falhas)
        print(f"A2-E  contato_max={1 + duplo}  produtos={total}  "
              f"erros_corte_positivo={falhas}  falsos_polos={mudancas}")
    painel = nao_ramificado(3)
    grafo = [(0, 1, 0, 1), (0, 2, 1, 0), (1, 2, 1, 0)]
    livre, polos = painel.medir(grafo)
    conferir(livre == max(polos) == painel.corte(grafo) == 0
             and painel.corte(grafo, True) == 1, livre, polos)
    print(f"A2-E  triângulo  livre={livre}  corte_positivo={painel.corte(grafo, True)}")
    flexao = Painel([pol(0, i) for i in (1, 2)], [10, 10], (5, 15))
    grafo = [(0, 1, 1, 3)]
    livre, polos = flexao.medir(grafo)
    conferir(livre == max(polos) == 0 and flexao.corte(grafo) == 1, livre, polos)
    print(f"A2-E  flexão  livre={livre}  corte_assinado={flexao.corte(grafo)}")


def criterio(n, grafo):
    adj = [[] for _ in range(n)]
    for i, j, _, _ in grafo:
        adj[i].append(j)
        adj[j].append(i)
    cor = [None] * n
    for raiz_componente in range(n):
        if cor[raiz_componente] is not None:
            continue
        cor[raiz_componente] = 0
        fila = [raiz_componente]
        graus = 0
        for i in fila:
            graus += len(adj[i])
            for j in adj[i]:
                if cor[j] is None:
                    cor[j] = 1 - cor[i]
                    fila.append(j)
                elif cor[i] == cor[j]:
                    return False
        if graus > 2 * len(fila):
            return False
    return True


def ramificados():
    for n in range(2, 9):
        painel = Painel([pol(1, 3*i*i) for i in range(1, n + 1)],
                        [3*i for i in range(1, n + 1)], ramificado=True)
        if n <= 5:
            contagem = Counter()
            for bits in product((0, 1), repeat=len(painel.pares)):
                grafo = [(i, j, 0, 1)
                         for (i, j), b in zip(painel.pares, bits) if b]
                livre, polos = painel.medir(grafo)
                m = len(grafo)
                conferir((livre == m) == criterio(n, grafo), n, grafo, livre)
                conferir(set(polos) == {m}, n, grafo, polos)
                contagem["grafos"] += 1
                contagem["polo_m"] += livre == m
                contagem["teto_insuficiente"] += livre > (m + 1) // 2
            print(f"A2-R  n={n}  " + "  ".join(f"{k}={v}" for k, v in contagem.items()))
        if n >= 3:
            ciclo = [(i, i+1, 0, 1) for i in range(n-1)] + [(0, n-1, 0, 1)]
            livre, polos = painel.medir(ciclo)
            conferir(livre == n - n % 2 and set(polos) == {n}, n, livre, polos)
            print(f"A2-R  ciclo={n}  livre={livre}  polo_em_u={polos[0]}  "
                  f"teto_em_t={(polos[0] + 1) // 2}")


if __name__ == "__main__":
    completos()
    mistos()
    ramificados()
