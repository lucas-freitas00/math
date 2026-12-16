"""Controle finito da ordem de reconstrução. Somente polinômios de grau até três."""
from itertools import product


def exigir(ok, contexto):
    if not ok:
        raise ValueError(contexto)


def lagrange(xs, mod):
    # Polinômios completos em ordem crescente. Não usa a divisão do painel.
    for x in xs:
        base = [1]
        for y in xs:
            if x == y:
                continue
            novo = [0]*(len(base)+1)
            inverso = pow(x-y, -1, mod)
            for i, v in enumerate(base):
                novo[i] = (novo[i]-v*y*inverso) % mod
                novo[i+1] = (novo[i+1]+v*inverso) % mod
            base = novo
        yield base


def ensaio(p, e, desloc):
    pe = p**e
    mod = p*pe
    xs = [x+p*desloc for x in range(1, 5)]
    bases = list(lagrange(xs, mod))
    mu = (6, 5, 1)  # W=(1-S)^(-2), t=SW, K=2
    pesos = [sum(u*v for u, v in zip(mu, b)) % mod for b in bases]
    fator = 2
    inv = pow(fator, -1, p)
    errados = 0
    for a, b, c in product(range(p), repeat=3):
        # Coeficientes baixos divisíveis por p^e. O termo alto é uma unidade.
        ys = [(pe*fator*(a+b*x+c*x*x)+x**3) % mod for x in xs]
        exigir(all(y % p for y in ys), "nós devem ser unidades")
        coefs = [sum(y*L[i] for y, L in zip(ys, bases)) % mod for i in range(4)]
        exigir(coefs == [(pe*fator*h) % mod for h in (a,b,c)]+[1], "reconstrução")
        apos = sum(u*(h//pe)*inv for u, h in zip(mu, coefs)) % p
        antes = sum(u*y for u, y in zip(pesos, ys)) % mod
        exigir(antes % pe == 0, "divisibilidade da soma")
        direto = (6*a+5*b+c) % p
        exigir(apos == antes//pe*inv % p == direto, (p, e, desloc, a, b, c))
        errados += (antes % p)//pe*inv % p != direto
    return p**3, errados


def controles():
    total = erros = 0
    for p, e, desloc in product((5,7), (1,2), (0,1)):
        casos, perdidos = ensaio(p,e,desloc)
        exigir(perdidos == p**3-p**2, (p,e,desloc))
        total += casos
        erros += perdidos
    print(f"{total} polinômios com escolhas de anel e nós, reconstrução e projeção concordam")
    print(f"{4*total} avaliações individuais sem divisibilidade por p")
    print(f"{erros} erros quando a soma é reduzida módulo p antes da divisão")

    # Mesmos nós e amostras não bastam para partilhar o funcional linear.
    xs = (1,2,3)
    L = list(lagrange(xs, 7))

    def projetar(grau, mu):
        return sum(x**grau*sum(u*v for u,v in zip(mu,b)) for x,b in zip(xs,L)) % 7

    # t=S. Primeiro W=1 com cortes 1 e 2. Depois K=2 com W=1 e W=1+S.
    cortes = (projetar(2,(1,1)), projetar(2,(1,1,1)))
    pesos = (projetar(1,(1,1,1)), projetar(1,(2,2,1)))
    exigir(cortes == (0,1) and pesos == (1,2), "funcionais incompatíveis")
    print(f"Cortes distintos para H=t² em F7, {cortes}")
    print(f"Pesos distintos para H=t em F7, {pesos}")


if __name__ == "__main__":
    controles()
