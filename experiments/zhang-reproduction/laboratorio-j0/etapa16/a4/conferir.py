"""Controles finitos de A4. Todos os conjuntos são percorridos por inteiro."""

from itertools import product
from math import gcd, prod


def conservadora():
    print("C modulo linhas avaliacoes linhas_com_perda avaliacoes_perdidas")
    for m in (4, 8, 9):
        pares = tuple(product(range(m), repeat=2))

        def anula(linha, par):
            return (linha[0] * par[0] + linha[1] * par[1]) % m == 0

        def ortogonal(nucleo):
            return {y for y in pares if all(anula(y, z) for z in nucleo)}

        def multiplos(a, b):
            return {(t * a % m, t * b % m) for t in range(m)}

        linhas = perdas = total = 0
        for a, b in product(range(-3, 4), repeat=2):
            g = gcd(a, b)
            if not g:
                continue
            linhas += 1
            u, v = a // g, b // g
            exato = ortogonal(multiplos(-v, u))
            modular = ortogonal([z for z in pares if anula((a, b), z)])
            assert exato == multiplos(u, v)
            assert modular == multiplos(a, b)
            assert modular <= exato and len(modular) * gcd(g, m) == len(exato) == m
            perdas += modular < exato
            total += len(exato - modular)
            if m == 4 and (a, b) == (2, 2):
                assert (1, 1) in exato - modular
                assert anula((a, b), (2, 0)) and not anula((1, 1), (2, 0))
        assert perdas > 0
        print("C", m, linhas, linhas * len(pares), perdas, total)


def determinante(linhas):
    """Determinante inteiro por expansão em menores com colunas já usadas."""
    parciais = {0: 1}
    for linha in linhas:
        novas = {}
        for usados, valor in parciais.items():
            for i, x in enumerate(linha):
                if not x or usados & (1 << i):
                    continue
                sinal = (-1) ** (usados >> (i + 1)).bit_count()
                chave = usados | (1 << i)
                novas[chave] = novas.get(chave, 0) + sinal * x * valor
        parciais = novas
    return parciais.get((1 << len(linhas)) - 1, 0)


def gera(tupla, p, m):
    """Base 1, z, ..., z^(dr-1) num produto de anéis de grau 1 ou 2."""
    d = len(tupla[0])

    def vezes(x, y):
        if d == 1:
            return (x[0] * y[0] % m,)
        # X² + X + 1 sobre F₂ ou X² + 1 sobre F₃ e os mesmos modelos em p².
        a, b = x
        c, e = y
        return (a * c - b * e) % m, (a * e + b * c - (p == 2) * b * e) % m

    atual = [(1,) + (0,) * (d - 1)] * len(tupla)
    matriz = []
    for _ in range(d * len(tupla)):
        matriz.append(tuple(t for x in atual for t in x))
        atual = [vezes(x, y) for x, y in zip(tupla, atual)]
    return gcd(determinante(matriz), m) == 1


def experimental():
    print("E primo grau fatores modulo tuplas bases previstas so_locais")
    for p, d in product((2, 3), (1, 2)):
        irreduziveis = p if d == 1 else p * (p - 1) // 2
        for r in range(1, irreduziveis + 2):
            previstas = d**r * prod(irreduziveis - i for i in range(r))
            residuos = {}
            for m in ((p, p**2) if r <= 2 else (p,)):
                elementos = tuple(product(range(m), repeat=d))
                locais = {x for x in elementos if gera((x,), p, m)}
                bases = so_locais = total = 0
                for z in product(elementos, repeat=r):
                    total += 1
                    global_ok = gera(z, p, m)
                    local_ok = all(x in locais for x in z)
                    assert not global_ok or local_ok
                    bases += global_ok
                    so_locais += local_ok and not global_ok
                    if m == p:
                        residuos[z] = global_ok
                    else:
                        reduzida = tuple(tuple(v % p for v in x) for x in z)
                        assert global_ok == residuos[reduzida]
                esperado = previstas * (m // p) ** (d * r)
                assert total == m ** (d * r) and bases == esperado
                assert (so_locais > 0) == (r > 1)
                print("E", p, d, r, m, total, bases, esperado, so_locais)


def tracos(f, a, m):
    """Traços das multiplicações por q(t) t^k para k de 0 a n."""
    n = len(f) - 1
    q = [1]
    for c in reversed(f[1:-1]):
        q.append((c + a * q[-1]) % m)
    colunas = [q[::-1]]
    # Cada coluna é o resto de q(t) t^i na base de potências de t.
    for _ in range(2 * n - 1):
        v = colunas[-1]
        colunas.append([(x - v[-1] * y) % m for x, y in zip([0] + v[:-1], f)])
    return [sum(colunas[k + i][i] for i in range(n)) % m for k in range(n + 1)]


def valor(f, a, m):
    return sum(c * a**i for i, c in enumerate(f)) % m


def radical():
    print("R modulo grau pares raizes falsos falsos_derivada_nao_nula falsos_unidade "
          "exigem_ultimo_com_unidade")
    for m, n in product((4, 8, 9), (2, 3, 4)):
        pares = raizes = falsos = nao_nula = unidade = ultimo = 0
        for coeficientes in product(range(m), repeat=n):
            f = coeficientes + (1,)
            derivada = [(i * c) % m for i, c in enumerate(f) if i]
            for a in range(m):
                pares += 1
                x = valor(f, a, m)
                y = valor(derivada, a, m)
                previsto = all((x * c) % m == 0 for c in derivada)
                direto = tracos(f, a, m)
                alvo = [y * a**k % m for k in range(n + 1)]
                assert (direto == alvo) == previsto, (m, f, a)
                raizes += x == 0
                if x and direto == alvo:
                    falsos += 1
                    nao_nula += any(derivada)
                    unidade += gcd(y, m) == 1
                if gcd(y, m) == 1 and direto != alvo and direto[:-1] == alvo[:-1]:
                    ultimo += 1
        assert pares == m ** (n + 1) and raizes == m**n and unidade == 0
        assert (nao_nula > 0) == (gcd(n, m) > 1)
        assert (ultimo > 0) == (gcd(n, m) > 1)
        print("R", m, n, pares, raizes, falsos, nao_nula, unidade, ultimo)
    assert tracos((1, 0, 1), 1, 4) == [2, 2, 2]
    assert tracos((2, 1, 1), 0, 4) == [1, 0, 2]


if __name__ == "__main__":
    conservadora()
    experimental()
    radical()
