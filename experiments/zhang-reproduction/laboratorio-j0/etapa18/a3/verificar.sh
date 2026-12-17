#!/bin/sh
set -eu
# Somente Python padrão. -I ignora PYTHONOPTIMIZE e -B evita caches locais.
exec python3 -I -B -S - <<'PY'
from itertools import product
from math import prod


def contabilidade():
    casos = erros_detectados = 0
    for d in (1, 2, 3):
        for niveis in product((1, 2), repeat=d):
            opcoes = [range(1 + 2*j) for j in niveis]
            grupos = prod(map(len, opcoes))
            for f, m, D in product((1, 3), (1, 2, 3), (1, 2, 4)):
                # A diagonal dos índices de nós é o conjunto compartilhado.
                compartilhados = independentes = 0
                for _ in range(f):
                    for _ in product(*opcoes):
                        for nos in product(range(m), repeat=d):
                            independentes += 1
                            compartilhados += len(set(nos)) == 1
                T = f * grupos * m
                assert compartilhados == T
                assert independentes == f * grupos * m**d
                assert (independentes > T) == (d > 1 and m > 1)
                erros_detectados += independentes > T

                # Cobramos uma unidade por folha e por passo de uma amostra.
                custo = compartilhados
                for _ in range(D):
                    custo += compartilhados
                    for _ in range(D):
                        for _ in range(D):
                            custo += 1
                assert custo == T + D * (T + D**2)
                casos += 1
    print(f"arvores={casos} divergencias_nos_independentes={erros_detectados}")


def classes_ate_dois():
    # Um representante por classe a menos de escalar em F_5.
    for i in range(6):
        for resto in product(range(5), repeat=5-i):
            yield (0,)*i + (1,) + resto


def grades():
    # x, y livres. A mesma máscara é mantida ao ampliar a grade.
    casos = atingem = 0
    for a, b, c, u, v, w in classes_ate_dois():
        grau = 2 if a or b or c else int(bool(u or v))
        for fatores in (False, True):
            e = grau + 2 * fatores
            s = 4
            h = s - e
            for inicio in (0, 1):  # grade menor com ou sem zero
                atuais = ampliados = 0
                for i, j in product(range(s+1), repeat=2):
                    x, y = (i+inicio) % 5, (j+inicio) % 5
                    z = a*x*x + b*x*y + c*y*y + u*x + v*y + w
                    if fatores:
                        z *= x*y
                    if z % 5:
                        ampliados += 1
                        atuais += i < s and j < s
                assert 0 <= ampliados - atuais <= (s+1)**2 - s**2
                assert atuais >= h*s
                if fatores:
                    assert atuais >= (h+1)*(s-1)
                    atingem += atuais == (h+1)*(s-1)
                casos += 1
    assert casos == 4 * (5**6-1)//4 and atingem > 0
    print(f"grades_F5={casos} igualdades_com_dois_fatores={atingem}")


def exemplos():
    casos = 0
    for s in range(2, 9):
        for e, r in product(range(2, s+1), (2, 3, 4)):
            h = s-e
            def contar(lado):
                return sum(x*y*prod(x-j for j in range(1, e-1)) != 0
                           for x, y, *_ in product(range(lado), repeat=r))
            G, H = contar(s), contar(s+1)
            assert G == (h+1)*(s-1)*s**(r-2)
            assert H == (h+2)*s*(s+1)**(r-2)
            assert H-G <= (s+1)**r-s**r
            if r == 2 and h == 1:
                assert 2*(s-1)*H == 3*s*G
            casos += 1
    print(f"familias_inteiras_com_igualdade={casos}")


contabilidade()
grades()
exemplos()
PY
