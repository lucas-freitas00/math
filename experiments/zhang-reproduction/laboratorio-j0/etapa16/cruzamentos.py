"""Conferências posteriores às previsões. Rode com python3 -IBS a partir de etapa16."""
from collections import Counter
from itertools import combinations, product
from math import comb
from runpy import run_path


def checar(teste):
    if not teste:
        raise ArithmeticError("Falha na revisão independente")


def recorrencia():
    # Em Z[a,b], compare D_n em ordem crescente da potência de a.
    pols = [[], [1]]
    for n in range(2, 53):
        v = [0]*n
        for i, x in enumerate(pols[n-1]):
            v[i] += 2*x
            v[i+1] += 2*x
        for i, x in enumerate(pols[n-2]):
            v[i] -= x
            v[i+1] += 2*x
            v[i+2] -= x
        checar(v == [comb(2*n, 2*j+1)//2 for j in range(n)])
        pols.append(v)
    casos = testes = altos = 0
    for p in (3, 11, 13):
        for x, y in product(range(p), repeat=2):
            if x == y:
                continue
            primeiro = None
            for n in range(1, 53):
                # Substitua b=y. A ordem em t é a multiplicidade da raiz a=x.
                v = [u*pow(y, n-1-i, p) % p for i, u in enumerate(pols[n])]
                casos += 1
                if not x*y:
                    continue
                ordem = 0
                while len(v) > 1:
                    for j in range(len(v)-2, -1, -1):
                        v[j] = (v[j]+x*v[j+1]) % p
                    if v[0]:
                        break
                    ordem += 1
                    v = v[1:]
                if primeiro is None and ordem:
                    primeiro, nu = n, ordem
                if primeiro is not None:
                    testes += 1
                    prevista = 0
                    if not n % primeiro:
                        q, prevista = n//primeiro, nu
                        while not q % p:
                            q //= p
                            prevista *= p
                    checar(prevista == ordem)
                    altos += ordem > nu
    checar((casos, testes, altos) == (14144, 10724, 104))
    print("A2 → A1 | pares e índices, multiplicidades, aumentos", casos, testes, altos)


def grafos():
    # Subconjuntos de arestas. Os sinais válidos são cortes que contêm o grafo.
    total = bipartidos = 0
    for n in range(2, 7):
        arestas = list(combinations(range(n), 2))
        cortes = [sum((((s >> i) ^ (s >> j)) & 1) << k
                      for k, (i, j) in enumerate(arestas)) for s in range(1, 1 << (n-1))]
        for g in range(1 << len(arestas)):
            if any(g & corte == 0 for corte in cortes):
                continue
            # Independência do controle por sinais. Propague as duas cores.
            cor = [0]*n
            cor[0] = 1
            adj = [[] for _ in cor]
            for k, (i, j) in enumerate(arestas):
                if g >> k & 1:
                    adj[i].append(j)
                    adj[j].append(i)
            pilha = [0]
            while pilha:
                i = pilha.pop()
                for j in adj[i]:
                    if not cor[j]:
                        cor[j] = -cor[i]
                        pilha.append(j)
            ok = all(cor[i] != cor[j] for i in range(n) for j in adj[i])
            checar(sum(g & c == g for c in cortes) == int(ok))
            bipartidos += ok
            total += 1
    checar((total, bipartidos) == (27475, 3249))
    print("A2 → A1 | conexos, bipartidos", total, bipartidos)


def colisao():
    # Revisão A1 → A2. Em vez de escolher pontas, reduza cada fator na íntegra
    # em Z[t]/(t³), com Y_i²=(1+3i²t)³−1. Bit i−1 significa um fator Y_i.
    arestas = ((1, 3), (1, 5), (2, 4), (2, 5), (2, 7), (3, 6), (4, 6), (5, 6), (6, 7))
    f = {(0, 0): 1}
    for i, j in arestas:
        g = Counter()
        a, b = 3*i*i, 3*j*j
        for (masc, k), v in f.items():
            if k < 2:
                g[masc, k+1] += 10*(b-a)*v
            for x, sinal, y, z in ((i, 1, a, b), (j, -1, b, a)):
                bit = 1 << (x-1)
                rel = (0, 3*y, 3*y*y) if masc & bit else (1,)
                for r, u in enumerate(rel):
                    for s, w in enumerate((1, z)):
                        if k+r+s <= 2:
                            g[masc ^ bit, k+r+s] += v*sinal*u*w
        f = {m: v for m, v in g.items() if v}
    checar({m: v for m, v in f.items() if m[1] < 2} == {(127, 1): -1818})
    checar(f[31, 2] == 729081)
    nu = min(k for (_, k), v in f.items() if v % 101)
    checar(nu == 2)
    print("A1 → A2 | 9 fatores | termos decisivos em Z e F101 |",
          f"{f[127,1]} → {f[127,1]%101} | {f[31,2]} → {f[31,2]%101} | polo={9-nu}")


def planos():
    # Revisão A4 → A3. Sistematize cada par de pivôs. Para linha (a,b)
    # de norma −1 a outra precisa ser ±(−b,a). Deduplique por menores.
    for p in (5, 7, 11, 13, 17, 19, 23, 29):
        planos = {}
        for i, j in combinations(range(4), 2):
            k, l = sorted(set(range(4))-{i, j})
            for a, b in product(range(p), repeat=2):
                if (1+a*a+b*b) % p:
                    continue
                for s in (1, -1):
                    u, v = [0]*4, [0]*4
                    u[i], u[k], u[l] = 1, a, b
                    v[j], v[k], v[l] = 1, -s*b, s*a
                    d = [(u[r]*v[t]-u[t]*v[r]) % p for r, t in combinations(range(4), 2)]
                    inv = pow(next(z for z in d if z), -1, p)
                    chave = tuple(z*inv % p for z in d)
                    duplo = a*b == 0
                    checar(planos.setdefault(chave, duplo) == duplo)
        n = sum(planos.values())
        checar(len(planos) == 2*(p+1) and n == (12 if p % 4 == 1 else 0))
        print(f"A4 → A3 | p={p} planos={len(planos)} duas fases={n}")


def seletor():
    # Revisão A3 → A4. Compare a previsão do primeiro desvio com o traço direto.
    traco = run_path("a4/conferir.py")["tracos"]
    erros = Counter()
    for p, n in product((4, 8, 9), (2, 3, 4)):
        for coef in product(range(p), repeat=n):
            f = coef+(1,)
            df = [i*f[i] % p for i in range(1, n+1)]
            for a in range(p):
                x = sum(c*a**i for i, c in enumerate(f)) % p
                y = sum(c*a**i for i, c in enumerate(df)) % p
                d = max((i for i, c in enumerate(df) if x*c % p), default=-1)
                obtido = next((k for k, t in enumerate(traco(f, a, p))
                               if (t - y*a**k) % p), None)
                checar(obtido == (n-d if d >= 0 else None))
                erros[obtido or 0] += 1
    checar(sum(erros.values()) == 105059)
    print("A3 → A4 | primeiro desvio (0 = nenhum)", sorted(erros.items()))


def subgrade():
    for s in ((1, 2, 3, 4), (0, 1, 2, 3)):
        pontos = list(product(s, repeat=4))
        a = {x for x in pontos if (x[0]**2-x[2]**2) % 5 == 0}
        b = {x for x in pontos if (x[0]**2+x[2]**2) % 5 == 0}
        dados = len(a), len(b), len(a & b), len(pontos)-len(a | b)
        checar(dados == ((128, 128, 0, 0) if s[0] else (96, 80, 16, 96)))
        print("A5 → A6 | F5 | zeros, interseção e resto", s, dados)


if __name__ == "__main__":
    recorrencia()
    grafos()
    colisao()
    planos()
    seletor()
    subgrade()
