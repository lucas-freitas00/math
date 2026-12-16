"""Controle negativo fechado em F_211: todas as curvas curtas com 225 pontos."""
from collections import Counter
from math import gcd

P = 211
N = 225


def contar_coincidencias(a, pontos):
    """Conta diretamente os pontos com [210]Q=O por somas sucessivas."""
    acertos = 0
    for x, y in pontos:
        q = None
        for _ in range(P-1):
            if q is None:
                q = (x, y)
                continue
            u, v = q
            if u == x:
                if (v + y) % P == 0:
                    q = None
                    continue
                m = (3*x*x + a)*pow(2*y, -1, P) % P
            else:
                m = (v-y)*pow(u-x, -1, P) % P
            z = (m*m - u - x) % P
            q = z, (m*(x-z) - y) % P
        acertos += q is None
    return acertos


def executar():
    # Um modelo por classe de isomorfismo via (x,y) -> (u²x,u³y).
    raizes = [[] for _ in range(P)]
    for y in range(P):
        raizes[y*y % P].append(y)
    vistos = set()
    classes = Counter()
    modelos = Counter()
    j_zero = []
    for a in range(P):
        for b in range(P):
            if (a, b) in vistos or (4*a**3 + 27*b*b) % P == 0:
                continue
            orbita = {(a*pow(u, 4, P) % P, b*pow(u, 6, P) % P) for u in range(1, P)}
            vistos.update(orbita)
            pontos = [(x, y) for x in range(P) for y in raizes[(x**3+a*x+b) % P]]
            if len(pontos) + 1 != N:
                continue
            c = contar_coincidencias(a, pontos)
            classes[c] += 1
            modelos[c] += len(orbita)
            if a == 0:
                j_zero.append(c)
    if len(vistos) != P*P-P or j_zero != [gcd(N, (P-1)**2)-1] or len(classes) < 2:
        raise ValueError('Falha na cobertura ou no controle negativo')
    print(f'p={P}, N={N}, modelos não singulares examinados por classes={len(vistos)}')
    print(f'Com N={N}: {classes.total()} classes e {modelos.total()} modelos')
    print('C afim | classes | modelos | classes com j=0')
    for c in sorted(classes):
        print(c, classes[c], modelos[c], j_zero.count(c), sep=' | ')

    # Quatro exemplos explícitos, contados novamente independentemente do representante.
    for a, b in [(0, -7), (1, 74), (1, 132), (2, 116)]:
        pontos = [(x, y) for x in range(P) for y in range(P)
                  if (x**3 + a*x + b - y*y) % P == 0]
        c = contar_coincidencias(a, pontos)
        if len(pontos) + 1 != N or c not in classes:
            raise ValueError((a, b, c))
        print(f'a={a}, b={b}, N={len(pontos)+1}, C={c}')


if __name__ == '__main__':
    executar()
