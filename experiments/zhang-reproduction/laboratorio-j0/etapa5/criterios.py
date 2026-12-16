"""Contagens de grau 3 por polinômios, sem calcular a isogenia no grupo.

Entrada: CSV de isogenias.cpp e medições de orientação já publicadas.
Somente Python padrão. Polinômios em ordem crescente de grau, [] = 0.
"""
from collections import Counter, defaultdict
from csv import DictReader
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
ARQUIVO = BASE.parent / "bitcoin" / "duplo" / "registros"


def ler(arquivo):
    with arquivo.open(encoding="utf-8", newline="") as f:
        for linha in DictReader(f):
            yield {k: int(v) for k, v in linha.items()}


def primo(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def classes():
    """Representantes por órbitas de Fp* e ordens por uma soma de caracteres."""
    for p in range(7, 1001, 6):
        if not primo(p):
            continue
        sextas = {pow(i, 6, p) for i in range(1, p)}
        livres = set(range(1, p))
        quad = {i*i % p for i in range(1, p)}
        cubos = [i**3 % p for i in range(p)]
        while livres:
            b = min(livres)
            livres.difference_update(b*h % p for h in sextas)
            n = p+1 + sum(0 if r == 0 else (1 if r in quad else -1)
                          for r in ((c+b) % p for c in cubos))
            if n > 3 and n != p and primo(n):
                yield p, b, n


@lru_cache(None)
def coincidencias(p, beta):
    """Duas vezes o grau do mdc da nota, calculado no anel de polinômios."""
    def reduzir(v):
        v = [a % p for a in v]
        while v and not v[-1]:
            v.pop()
        return v

    def mult(f, g):
        v = [0]*(len(f)+len(g))
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                v[i+j] += a*b
        return reduzir(v)

    def resto(f, g):
        f = reduzir(f)
        inv = pow(g[-1], -1, p)
        while len(f) >= len(g):
            c = f[-1]*inv % p
            for i, a in enumerate(g):
                f[i-len(g)] -= c*a
            f = reduzir(f)
        return f

    def mdc(f, g):
        g = reduzir(g)
        while g:
            f, g = g, resto(f, g)
        return f

    def pot(f, e, modulo):
        v = [1]
        while e:
            if e % 2:
                v = resto(mult(v, f), modulo)
            f = resto(mult(f, f), modulo)
            e //= 2
        return v

    def deslocar(f, i, c):
        v = f + [0]*max(0, i+1-len(f))
        v[i] += c
        return reduzir(v)

    def H(u):
        esq = mult([-3, 7*beta, -2*beta**2, 1], [1, -2, 1])
        dir_ = mult([-3, 7, -2, 1], [1, -2*beta, beta**2])
        return reduzir([x-u*y for x, y in zip(esq, dir_, strict=True)])

    assert beta != 1 and pow(beta, 3, p) == 1
    h1, h2 = H(beta), H(beta*beta % p)
    assert (len(h1), len(h2)) == (4, 6)
    h = mult(h1, h2)
    um = deslocar(pot([0, 1], p, h), 1, -1)
    dois = deslocar(pot([1, 0, 0, -4], (p-1)//2, h), 0, 1)
    return 2*(len(mdc(mdc(h, um), dois))-1)


def prever(p, b, n):
    """Retorna ação pela convenção do laboratório, número de núcleos e C."""
    m = (p-1)//3
    gamma = pow(b, m, p)
    fator = pow(2, -m, p)
    assert gamma != 1 and pow(gamma, 3, p) == 1
    acao = {1: 0, gamma: 1, gamma**2 % p: -1}[fator]
    extras = pow(-4*b, m, p) == 1
    assert extras == ((2*p+2-n) % 9 == 0) == ((p+n) % 9 == 5) == (acao == -1)
    if not extras:
        return acao, 1, None
    c = coincidencias(p, gamma)
    assert c == coincidencias(p, gamma**2 % p)
    assert 0 <= c <= min(16, (n-1)//3)
    return acao, 4, c


def pequena(p, b, n):
    """Determina a rotação por duplicações afins em um ponto de ordem n."""
    x, y = next((x, y) for x in range(1, p) for y in range(1, p)
                if (y*y-x**3-b) % p == 0)
    x0, y0 = x, y
    for _ in range((n-1)//3):
        m = 3*x*x*pow(2*y, -1, p) % p
        xx = (m*m-2*x) % p
        x, y = xx, (m*(x-xx)-y) % p
    assert (x, y) == (x0*pow(2, -((p-1)//3), p) % p, y0)


def censo(arquivo):
    dados = defaultdict(list)
    for l in ler(arquivo):
        dados[l['p'], l['b'], l['n']].append(l)
    assert set(classes()) == set(dados)
    hist = Counter()
    acoes = Counter()
    pares, sim, nao, iguais = 0, 0, 0, 0
    for (p, b, n), linhas in dados.items():
        acao, nk, c = prever(p, b, n)
        pequena(p, b, n)
        acoes[acao] += 1
        assert len(linhas) == len({l['a'] for l in linhas}) == nk
        assert sum(l['a'] == 0 for l in linhas) == 1
        for l in linhas:
            a = l['a']
            assert 0 <= a < p and a*(a**3+4*b) % p == 0
            assert l['A'] == -30*a*a % p
            assert l['B'] == (-27*b if not a else -253*a**3*pow(4, -1, p)) % p
            assert l['j'] == (0 if not a else -12288000 % p)
            assert l['afins'] == l['iguais']+l['distintos'] == n-1
            assert l['iguais'] == (c if a else n-1)
            pares += n*n
            if a:
                hist[c] += 1
                nao += n-1
                iguais += c
            else:
                sim += n-1
    print(f"Campos = {len({i[0] for i in dados})}, curvas = {len(dados)}, "
          f"mapas = {len(dados)+hist.total()}, pares ordenados = {pares}")
    print("Ações medidas em curvas pequenas =", sorted(acoes.items()))
    print(f"a=0  afins = {sim}, todos iguais")
    print(f"a!=0 afins = {nao}, iguais = {iguais}, diferentes = {nao-iguais}")
    print(f"Triplas a!=0 = {nao//3}, com uma igualdade = {iguais}, sem = {nao//3-iguais}")
    print("C por mapa a!=0, histograma medido e previsto =", sorted(hist.items()))


def arquivo_anterior(varredura):
    """Compara uma previsão independente com as ações afins já registradas."""
    orientacoes = Counter()
    hist = Counter()
    perfis = set()
    for origem in ('perfis.csv', 'reserva.csv'):
        for l in ler(ARQUIVO / origem):
            if l['ord_p'] == 32*l['r'] and l['ord_2'] == 3*l['r']:
                perfis.add(l['p'])
    encontrados = []
    vistos = set()
    previsoes = {}
    for l in ler(ARQUIVO / 'geometria.csv'):
        p, n = l['p'], l['n']
        assert 2**20 <= p < 2**30 and p not in vistos
        vistos.add(p)
        acao, nk, c = prever(p, 7, n)
        assert acao == l['acao']
        orientacoes[acao] += 1
        if nk == 4:
            hist[c] += 1
            previsoes[p] = n, c
        if p in perfis:
            encontrados.append((p, n, acao, nk, c))
    assert len(vistos) == 1900 and len(perfis) == len(encontrados) == 6
    # Três campos do perfil inverso e todos os que maximizam C no arquivo.
    maior = max(hist)
    controle = {p for p, (_, c) in previsoes.items() if c == maior or p in perfis}
    medidas = list(ler(varredura))
    assert len(controle) == len(medidas) == 4 and controle == {l['p'] for l in medidas}
    for l in medidas:
        assert previsoes[l['p']] == (l['n'], l['C_observado'])
        assert l['C_observado'] == l['C_previsto'] == 2*l['t_validos']
    print("Varredura independente, valores de t =", sum(controle))
    print("Ações no arquivo de 1.900 curvas =", sorted(orientacoes.items()))
    print("Previsão de C por curva com quatro núcleos, sem enumerar imagens =", sorted(hist.items()))
    print("p,n,acao,nucleos,C_por_mapa_extra")
    for linha in sorted(encontrados):
        print(*('NA' if v is None else v for v in linha), sep=',')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Execute sem -O para manter as verificações.')
    censo(Path(sys.argv[1]))
    arquivo_anterior(Path(sys.argv[2]))
