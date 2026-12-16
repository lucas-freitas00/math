"""Checagens separadas dos registros da quarta rodada. Nenhuma entrada de carteira."""
from collections import Counter
import csv
from math import gcd, isqrt, lcm
from pathlib import Path
import runpy
import sys

BASE = Path(__file__).resolve().parent
ANT = runpy.run_path(str(BASE.parent/"conferir.py"))
P, N = ANT["P"], ANT["N"]
ordem = ANT["periodo"]
exigir = ANT["exigir"]
fatores = ANT["fatores_pequenos"]


def dados(pasta, nome, colunas):
    with (pasta/(nome+".csv")).open(encoding="ascii", newline="") as f:
        linhas = csv.reader(f)
        exigir(next(linhas) == colunas.split(","), "cabeçalho", nome)
        for r in linhas:
            yield tuple(map(int, r))


def composicoes(t, d, n):
    fs = tuple(fatores(n-1)) if n < 2**30 else ANT["certificados"](BASE.parent/"pratt.csv")[n]
    return tuple(ordem(z, n, fs) for z in (t, d, t*d, t*pow(d, -1, n)))


def carater(p, n, c):
    """Ação de 2^((n−1)/3) por caracteres na ordem de Eisenstein."""
    t = p+1-n
    b = isqrt((4*p-t*t)//3)
    a = (t+b)//2
    exigir(4*p == t*t+3*b*b and b%2 == 1 and 2*a == t+b, p, "norma")
    beta = -a * pow(b, -1, p) % p
    lam = (1-a) * pow(b, -1, n) % n
    e = 1+a%2
    exigir(pow(c, (p-1)//3, p) == pow(beta, e, p) != 1 and
           (lam*lam+lam+1) % n == 0, p, "orientação")
    w = pow(2, (n-1)//3, n)
    exigir(w == pow(lam, -b-e, n), p, "Jacobi")
    acao = 0 if w == 1 else 1 if w == pow(lam, e, n) else -1
    exigir((p+n)%9 in (2, 5) and (acao == -1) == ((p+n)%9 == 5), p, "módulo 9")
    if n < 2**30:
        # Segunda previsão, sem usar b, o sinal de a ou a exponenciação acima.
        representado = any(isqrt(n-27*y*y)**2 == n-27*y*y
                           for y in range(1, isqrt(n//27)+1))
        exigir((acao == 0) == representado, p, "x² + 27y²")
    return acao


def parametros():
    r = (N-1)//192
    exigir(192*r == N-1 and gcd(r, 6) == 1, "perfil aritmético")
    medidas = composicoes(P, 2, N)
    exigir(medidas == (32*r, 3*r, 96*r, 96*r), "ordens secp256k1")
    exigir(carater(P, N, 7) == -1 and pow(2, r, N) == pow(2, (N-1)//3, N), "rotação")
    print("secp256k1  R =", r)
    print("Resíduos de p, n e p+n módulo 9 =", P%9, N%9, (P+N)%9)
    for op, m in zip(("T", "D", "TD", "T/D"), medidas, strict=True):
        etapas = [m//gcd(m, h) for h in (1, 2, 6)]
        ciclos = [(N-1)//h//j for h,j in zip((1, 2, 6), etapas, strict=True)]
        print(op, "período/R =", [i//r for i in etapas], "ciclos =", ciclos)
    for t, d, n, esperado in [
        (54, 19, 2113, (352, 33, 96, 1056)),
        (27, 19, 2113, (352, 33, 1056, 1056)),
        (23, 2, 196033, (32672, 3063, 98016, 98016)),
        (7270, 2, 196033, (32672, 3063, 96, 98016)),
    ]:
        exigir(composicoes(t, d, n) == esperado, t, d, "controle abstrato")
        w = lcm(*esperado[:2])
        exigir(lcm(*esperado[2:]) == w, t, "grupo conjunto")
        # Percurso direto dos produtos, sem usar a decomposição da ordem.
        for z, k in zip((t*d, t*pow(d, -1, n)), esperado[2:], strict=True):
            u = 1
            for j in range(1, n):
                u = u*z % n
                if u == 1:
                    break
            exigir(u == 1 and j == k, t, d, k)
    print("Controles abstratos verificados = 4")


def anteriores(pasta):
    cab = "p,n,afins,periodo_ponto,ciclos_ponto,periodo_x,ciclos_x,periodo_x3,ciclos_x3,inversao"
    with (BASE.parent/"registros/ciclos.csv").open(encoding="ascii") as f:
        pares = [(int(x["p"]), int(x["n"])) for x in csv.DictReader(f)
                 if x["ciclos_ponto"] == "6" and x["ciclos_x"] == "6" and x["ciclos_x3"] == "2"]
    colunas = list(dados(pasta, "projecao", cab))
    exigir([linha[:2] for linha in colunas] == pares and len(pares) == 6, "modelos iniciais")
    inversoes = 0
    for p, n, afins, *medidas, oposto in colunas:
        m = ordem(2, n, tuple(fatores(n-1)))
        exigir(afins == n-1 and tuple(medidas) == ANT["perfil"](n, m)
               and oposto == (m%2 == 0), p, "projeções")
        inversoes += oposto
    print("Modelos anteriores =", len(pares), "afins =", sum(n-1 for p, n in pares),
          "com inversão ao retornar em x =", inversoes)
    acoes = Counter()
    with (BASE.parents[1]/"registros/sexticas.csv").open(encoding="ascii") as f:
        for linha in csv.DictReader(f):
            p, n, c = map(int, (linha["p"], linha["n"], linha["c"]))
            if n > 3 and all(n % j for j in range(2, isqrt(n)+1)):
                acoes[carater(p, n, c)] += 1
    print("Arquivo anterior, classes de ordem prima, outras constantes incluídas =", sorted(acoes.items()))


def censos(pasta):
    col = "p,n,r,ord_p,ord_2,ord_2p"
    inicial = list(dados(pasta, "perfis", col))
    reserva = list(dados(pasta, "reserva", col+",ord_p_div_2,soma_mod9"))
    classes = [Counter(), Counter()]
    comparacao, extensao, duplos = [], [], []
    anterior = passos = testes = 0
    for p,n,r,x,y,acao,repeticoes in dados(pasta, "geometria", "p,n,r,x,y,acao,duplicacoes_diretas"):
        exigir(2**20 <= p < 2**30 and p > anterior and n < p and n-1 == 192*r and
               gcd(r,6) == 1 and p%24 == 7 and (y*y-x*x*x-7)%p == 0 and x*y != 0, p, "domínio")
        anterior = p
        exigir(carater(p,n,7) == acao, p, "ação geométrica")
        k,m,s,q = composicoes(p,2,n)
        exigir(repeticoes == (r if 3*r%m == 0 and acao != 0 else 0), p, "repetições")
        passos += repeticoes
        testes += repeticoes > 0
        i = int(p >= 2**26)
        c = classes[i]
        c[acao] += 1
        c["T"] += k == 32*r
        c["D"] += m == 3*r
        c["TD"] += s == 96*r
        if not i:
            comparacao.append((p,n,r,k,m,s))
        if (k,m) == (32*r,3*r):
            c["ambos"] += 1
            c["quatro"] += s == q == 96*r
            c["com_orientacao"] += s == q == 96*r and acao == -1
            exigir(gcd(96*r//s, 96*r//q) == 1, p, "defeitos")
            duplos.append((p,n,r,k,m,s,q,acao))
            if i:
                extensao.append((p,n,r,k,m,s,q,(p+n)%9))
    exigir(inicial == comparacao and extensao == reserva, "seleção geométrica e algébrica")
    for faixa, c in zip(["20–26", "26–30"], classes, strict=True):
        print(faixa, "ações (-1,0,+1) =", [c[j] for j in (-1,0,1)],
              "T, D, TD, ambos, quatro, com orientação =",
              [c[j] for j in ("T", "D", "TD", "ambos", "quatro", "com_orientacao")])
    print("Abscissas por projeção iterada =", testes, "duplicações diretas =", passos)
    print("p,n,R,ord_T,ord_D,ord_TD,ord_T_div_D,acao")
    for row in duplos:
        print(*row, sep=",")
    return duplos[0][:3]


def grafo(pasta, perfil):
    p,n,r = perfil
    cab = ("p,n,r,d,valores,periodo_t,ciclos_t,periodo_d,ciclos_d,arestas,peso_min,peso_max,"
           "componentes,t_min,t_max,d_min,d_max,completas,periodo_td,ciclos_td,td_transitivo")
    for v, linha in zip((1,2,6), dados(pasta, "incidencia", cab), strict=True):
        pt, pd, pp = [j//gcd(j,v) for j in (32*r,3*r,96*r)]
        nt, nd = (n-1)//v//pt, (n-1)//v//pd
        esperada = (p,n,r,v,(n-1)//v,pt,nt,pd,nd,nt*nd//2,r,r,2,
                    nt//2,nt//2,nd//2,nd//2,1,pp,2,1)
        exigir(linha == esperada, v, "interseções")
    print("Grafos em ponto, x, x³ verificados em p =", p)


if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    parametros()
    anteriores(pasta)
    grafo(pasta, censos(pasta))
