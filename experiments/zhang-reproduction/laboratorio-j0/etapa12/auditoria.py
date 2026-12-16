"""Projeção transposta em polinômios finitos e controles fixos das etapas 5 e 6."""
import csv
from collections import Counter
from itertools import product
from math import comb, gcd, log2, prod
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / "etapa6"))
import interpolacao as anterior
from series import anel, familia, via_theta


def avaliar(c, x, p):
    a = 0
    for v in reversed(c):
        a = (a*x + v) % p
    return a


def jato(c, p):
    """Valor, derivada em 1 e termo constante do representante truncado."""
    return sum(c) % p, sum(i*a for i, a in enumerate(c)) % p, c[0] % p


def bases(p, k, nos):
    if len(nos) < 1 or any(gcd(x, p) != 1 for x in nos):
        raise ValueError("nó não invertível")
    F = anel(p, k)
    t = F((0, 1) + (0,)*(k-1)) if k else F(0)
    P = prod((t-x for x in nos), start=F(1))
    linhas = []
    for i, x in enumerate(nos):
        w = prod(x-y for j, y in enumerate(nos) if j != i) % p
        if gcd(w, p) != 1:
            raise ValueError("diferença não invertível")
        u = pow(x, -1, p)
        a, q = 0, []
        for b in P:
            a = (a-b)*u % p
            q.append(a)
        assert (t-x)*F(q) == P
        linhas.append((x, w, F(q)*pow(w, -1, p)))
    return linhas


def matriz(p, t, w, linhas, falha=""):
    if t[0] != 0:
        raise ValueError("a substituição não preserva o corte")
    momentos = []
    termo = w
    for m in range(len(t)):
        if falha == "sem_corte":
            momentos.append((sum(w)*pow(sum(t), m, p) % p, 0, 0))
        else:
            momentos.append(jato(termo, p))
        termo *= t
    return [tuple(sum(x*y for x, y in zip(q, coluna)) *
                  (den if falha == "sem_peso" else 1) % p for coluna in zip(*momentos))
            for _, den, q in linhas]


def contrair(p, mat, dados):
    assert len(mat) == len(dados)
    return tuple(sum(a*b for a, b in zip(dados, coluna)) % p for coluna in zip(*mat))


def interpolar(p, linhas, h):
    assert len(h) <= len(linhas)
    v = [avaliar(h, x, p) for x, _, _ in linhas]
    c = sum(y*q for y, (_, _, q) in zip(v, linhas))
    assert c == type(c)((h + [0]*len(c))[:len(c)])
    return v


def artigo():
    p, k = 10007, 6
    F = anel(p, k)
    with (BASE / "registros/entrada.csv").open() as f:
        d = {nome: list(map(int, itens)) for nome, *itens in csv.reader(f)}
    t, inv = F(d["t"]), d["inverso"][0]
    linhas = bases(p, k, range(1, 16))
    # Resultados obtidos na execução do teste #1 upstream, revisão ac9166a1.
    esperados = [
        [4975,4422,8199,5474,1700,4911,170,5613,6930,4845,2759,3564,9518],
        [343,7458,4301,1587,1151,4346,6806,3510,6632,2266,2681,8010,3288],
        [5840,1769,2419,3509,6343,826,3551,6307,5153,4237,2398,6018,9446],
    ]
    for a, falha in enumerate(("", "sem_corte", "sem_peso")):
        saidas = [0]*13
        for e in range(4):
            w = F(d[f"W{e}"])*inv
            mat = matriz(p, t, w, linhas, falha)
            for j in range(13):
                h = d[f"H{e}_{j}"]
                valores = interpolar(p, linhas, h)
                obtido = contrair(p, mat, valores)
                if not falha:
                    # Horner inclui também os graus acima do corte.
                    ref = F(0)
                    for c in reversed(h):
                        ref = ref*t+c
                    assert jato(w*ref, p) == obtido
                saidas[j] = (saidas[j]+obtido[0]) % p
        assert saidas == esperados[a]
        print(f"artigo10={falha or 'original'} saidas={len(saidas)} "
              f"divergencias={sum(x != y for x,y in zip(saidas,esperados[0]))}")
    print("n a texto modelo_continuo teste_1 diferenca_log2")
    for n, a, dado in [(256,10,52.5), (2048,26,160.2), (16384,72,459.3)]:
        continuo = log2(a)+2*n/a-2
        teste = log2(a)+2*(n/a+1)-2
        assert round(continuo, 1) == dado and abs(teste-continuo-2) < 1e-10
        print(n, a, dado, f"{continuo:.6f} {teste:.6f} {teste-continuo:.1f}")


def validar_hipoteses():
    F = anel(25, 1)
    linhas = bases(25, 1, (1, 2, 3, 4))
    # A fonte dos valores é o próprio polinômio, sem supor que o anel seja corpo.
    t, w = F([0, 5]), F([2, 7])
    mat = matriz(25, t, w, linhas)
    for a, b in product(range(25), repeat=2):
        h = [a, b, 4, 3]
        assert contrair(25, mat, interpolar(25, linhas, h)) == jato(w*(a+t*b), 25)
    falhas = (lambda: bases(7, 2, (0, 2)), lambda: bases(7, 2, (2, 2)),
              lambda: bases(25, 2, (1, 6)), lambda: bases(25, 1, (5, 2)),
              lambda: matriz(25, F(1), w, linhas))
    for f in falhas:
        try:
            f()
        except ValueError:
            continue
        raise AssertionError("faltou rejeitar a entrada")
    # Os mesmos valores nulos nos nós podem esconder um termo constante.
    alias = [1]
    for x in range(1, 5):
        alias = [(a-x*b) % 25 for a, b in zip([0]+alias, alias+[0])]
    assert all(avaliar(alias, x, 25) == 0 for x in range(1,5)) and alias[0] == 24
    print("anel_mod25=625 rejeicoes=5 grau_igual_numero_de_nos alias_constante=24")


def trocar_base(v, potencias, p):
    """Resolve o sistema triangular S -> t e guarda oito termos altos artificiais."""
    c, resto = [], v
    for m, coluna in enumerate(potencias):
        b = resto[m]*pow(coluna[m], -1, p) % p
        c.append(b)
        resto -= coluna*b
    assert not any(resto)
    return c+[1, 3, 5, 7, 11, 13, 17, 19]


def ordem_em_um(c, p):
    for m in range(len(c)):
        if sum(comb(i,m)*c[i] for i in range(m, len(c))) % p:
            return m
    raise ValueError("polinômio nulo")


def familia_anterior(p, aa, xs, unico=None):
    k = anterior.K
    F = anel(p, k)
    Dpol, numeradores, _ = anterior.quociente(p, aa, xs)
    D = F(anterior.projetar(p, Dpol, (0, 0, 0)))
    _, escala, t, ramos = familia(p, k, aa, xs)
    linhas = bases(p, k, range(1, k+10))
    potencias = [t**m for m in range(k+1)]
    por_ramo = []
    for pontos in product(*ramos):
        dados = anterior.expressoes(via_theta(v, pontos, escala, t) for v in anterior.INDICES)
        por_ramo.append([interpolar(p, linhas, trocar_base(v, potencias, p)) for v in dados])
    pares = [(y, (-aa[0]*x-aa[2]-y) % p) for y, x in zip(anterior.ORDENADAS[p], xs)]
    for ys in (product(*pares) if unico is None else [unico]):
        metas = [F(anterior.projetar(p, f, ys)) for f in numeradores]
        recebidos = [[0]*3 for _ in metas]
        for w, entradas in zip(anterior.pesos(ys, ramos), por_ramo):
            for e in (0, 1, 2):
                normalizar = pow(sum(D), -e, p)
                mat = matriz(p, t, w*D**e*normalizar, linhas)
                for j, exp in enumerate(anterior.EXPOENTES):
                    if e == exp:
                        for i, v in enumerate(contrair(p, mat, entradas[j])):
                            recebidos[j][i] = (recebidos[j][i]+v) % p
        for j, (c, exp) in enumerate(zip(metas, anterior.EXPOENTES)):
            assert tuple(recebidos[j]) == jato(c*pow(sum(D), -exp, p), p)
        # Erro da etapa 6, com escala constante D(1)^(-1).
        E = (metas[0]*metas[2]-metas[3])*pow(sum(D), -1, p)
        u, _, w, uw, _ = recebidos
        diferenca = ((u[0]*w[0]-uw[0]) % p, (u[1]*w[0]+u[0]*w[1]-uw[1]) % p,
                     (u[2]*w[2]-uw[2]) % p)
        assert diferenca == jato(E,p) and any(E)
        yield ys, E, diferenca


def controles():
    print("p,y1,y2,y3,grau,E1,derivada1,E0,ordem1,raizes_no_corpo")
    total = Counter()
    for p, _, aa, xs in anterior.CASOS:
        for ys, E, (fim, derivada, zero) in familia_anterior(p, aa, xs):
            grau = max(i for i,a in enumerate(E) if a)
            assert grau+2 <= anterior.K
            S = type(E)([0,1]+[0]*(anterior.K-1))
            duplo = E*(S-1)
            triplo = S*duplo
            assert ordem_em_um(E,p) == 1 and ordem_em_um(duplo,p) == 2
            assert jato(duplo,p) == (0,0,(-zero)%p)
            assert any(triplo) and jato(triplo,p) == (0,0,0)
            raizes = sum(avaliar(E,x,p) == 0 for x in range(p))
            assert 1 <= raizes <= grau
            print(p,*ys,grau,fim,derivada,zero,ordem_em_um(E,p),raizes,sep=",")
            total.update(casos=1,valor=int(bool(fim)),derivada=int(bool(derivada)),
                         origem=int(bool(zero)), duplo_origem=int(bool(duplo[0])),
                         triplo_coef=int(any(triplo)))
    assert total == dict(casos=32,valor=0,derivada=32,origem=32,duplo_origem=32,triplo_coef=32)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O")
    if sys.argv[1:] == ["controles"]:
        controles()
    elif sys.argv[1:] == ["artigo"]:
        artigo()
        validar_hipoteses()
    else:
        raise SystemExit("Uso: auditoria.py artigo|controles")
