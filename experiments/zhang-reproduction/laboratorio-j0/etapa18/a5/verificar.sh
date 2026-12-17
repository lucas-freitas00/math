#!/bin/sh
set -eu
exec python3 -IBS - <<'PY'
from itertools import combinations, permutations, product

def exigir(condicao, contexto):
    if not condicao:
        raise AssertionError(contexto)

# Os seis monômios distintos de xy(z+w+t) + zw(x+y+t).
suportes = [set(m) for m in ("xyz", "xyw", "xyt", "zwx", "zwy", "zwt")]
pares = [set(p) for p in combinations("xyzwt", 2)]
exigir(all(any(p <= s for s in suportes) for p in pares), "par ausente")
exigir(not set.intersection(*suportes), "variável comum")

avaliacoes = mascara = erro = ambos = 0
for ponto in product(range(2), repeat=5):
    x, y, z, w, t = ponto
    l = sum(ponto) % 2
    h = (x*y*(z+w+t) + z*w*(x+y+t)) % 2
    u = (1+l) % 2
    ativos = {v for v, bit in zip("xyzwt", ponto) if bit}
    exigir(h == sum(s <= ativos for s in suportes) % 2, ponto)
    exigir(h == l*(x*y+z*w) % 2, ponto)
    exigir(h*u == 0, ponto)
    avaliacoes += 1
    mascara += h
    erro += u
    ambos += h*u
exigir(avaliacoes == 32 and mascara > 0 and erro > 0 and ambos == 0, "controle F_2")
print(f"F_2: {avaliacoes} pontos, H != 0 em {mascara}, U != 0 em {erro}, HU != 0 em {ambos}.")
print(f"Suportes de H: {len(pares)} pares presentes, nenhuma variável comum.")

# Para cada linha, liste as colunas disponíveis no suporte aumentado.
# Um termo do determinante escolhe uma coluna por linha, sem repetições.
for b in range(2, 8):
    total = 0
    for perm in permutations(range(b)):
        for i, j in product(range(b), repeat=2):
            if perm[i] == j:
                continue
            linhas = [(c,) for c in perm]
            linhas[i] = (perm[i], j)
            possiveis = [p for p in product(*linhas) if len(set(p)) == b]
            exigir(possiveis == [perm], (b, perm, i, j, possiveis))
            total += 1
    esperado = b * (b-1)
    for fator in range(2, b+1):
        esperado *= fator
    exigir(total == esperado, (b, total, esperado))
    print(f"b = {b}: {total} suportes aumentados, sempre uma única permutação.")
PY
