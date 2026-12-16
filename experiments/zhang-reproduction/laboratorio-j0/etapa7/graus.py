"""Verifica graus em pontos independentes, sem usar a cota 3/4 na interpolação."""
from itertools import product

P = 1303
FIM = (201, 620)
M = 8


def exigir(cond):
    if not cond:
        raise ArithmeticError('certificado de grau inválido')


def determinante(a):
    n = len(a)
    d = 1
    for k in range(n):
        i = next((i for i in range(k, n) if a[i][k]), None)
        if i is None:
            return 0
        if i != k:
            a[k], a[i] = a[i], a[k]
            d = -d
        d = d*a[k][k] % P
        inv = pow(a[k][k], -1, P)
        for r in a[k+1:]:
            c = r[k]*inv % P
            if c:
                for j in range(k+1, n):
                    r[j] = (r[j]-c*a[k][j]) % P
    return d


def bloco(a, x, y):
    # Coeficientes em w das funções 1, x+w, y(w), (x+w)^2, (x+w)y(w), ...
    z = (2*y+a*x) % P
    Y = [y]
    for i in range(1, M):
        rhs = {1: 3*x*x, 2: 3*x, 3: 1}.get(i, 0)
        t = rhs-a*Y[-1]-sum(Y[j]*Y[i-j] for j in range(1, i))
        Y.append(t*pow(z, -1, P) % P)
    col = [[1]+[0]*(M-1), [x, 1]+[0]*(M-2), Y]
    while len(col) < 2*M:
        u = col[-2]
        col.append([(x*u[i]+(0 if i == 0 else u[i-1])) % P for i in range(M)])
    return z, tuple(zip(*col))


def nos():
    quadrados = {j*j % P: j for j in range(1, (P+1)//2)}
    xi2 = 3*pow(4, -1, P) % P
    for s in range(P):
        a, b = (1-s) % P, (s+6*s*s) % P
        x1, x2 = (2-s) % P, (xi2+(2-xi2)*s) % P
        if x1 == x2 or b*(a**6+432*b) % P == 0:
            continue
        es = [(a*a*x*x+4*(x**3+b)) % P for x in (x1, x2)]
        if not all(e in quadrados for e in es):
            continue
        dados = []
        for x, e, y in zip((x1, x2), es, FIM):
            ys = [((sinal*quadrados[e]-a*x)*pow(2, -1, P)) % P for sinal in [1, -1]]
            peso = (y-ys[1])*pow(ys[0]-ys[1], -1, P) % P
            dados.append(([peso, (1-peso) % P], [bloco(a, x, Y) for Y in ys]))
        yield s, (x2-x1) % P, dados


def avaliar(m, delta, dados):
    # Os índices usam os mesmos quatro determinantes. Para o segundo,
    # a ordenada da coluna 2 é a oposta e o denominador desaparece.
    (w, A), (v, B) = dados
    h = m*(m-1)//2
    mais = menos = 0
    for i, j in product(range(2), repeat=2):
        z1, r1 = A[i]
        z2, r2 = B[j]
        matriz = [list(linha[:2*m]) for linha in r1[:m]+r2[:m]]
        base = determinante(matriz)*pow(z1*z2, h, P)*w[i] % P
        mais += v[j]*base
        menos += v[1-j]*base
    minimo = (mais*pow(delta, -1, P)+menos*pow(delta, m*m-1, P)) % P
    return menos % P, minimo, minimo*delta % P


def newton(xs, ys, n):
    # Diferenças divididas. Usamos a cota mais folgada B*−h₀.
    coef = ys[:n]
    for j in range(1, n):
        for k in range(n-1, j-1, -1):
            coef[k] = (coef[k]-coef[k-1])*pow(xs[k]-xs[k-j], -1, P) % P
    for x, y in zip(xs[n:], ys[n:]):
        r = 0
        for k in reversed(range(n)):
            r = (coef[k]+(x-xs[k])*r) % P
        exigir(r == y)
    return max(j for j, c in enumerate(coef) if c)


def main():
    exigir(all((y*y-x**3-7) % P == 0 for x, y in zip((1, 2), FIM)))
    amostra = list(nos())
    xs = [s for s, _, _ in amostra]
    exigir(len(xs) > 4*M*M and 1 in xs)
    print('m,nos,interpolacao,reserva,grau_menos,grau_minimo,grau_comum,cota_refinada')
    for m in range(2, M+1):
        n = 4*m*m
        colunas = zip(*(avaliar(m, delta, dados) for _, delta, dados in amostra))
        graus = tuple(newton(xs, list(ys), n) for ys in colunas)
        exigir(graus == (2*m*m-1, 3*m*m-2, 3*m*m-1))
        print(m, len(xs), n, len(xs)-n, *graus, 3*(n-1)//4, sep=',')


if __name__ == '__main__':
    main()
