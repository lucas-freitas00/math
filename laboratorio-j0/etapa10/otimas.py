"""Cadeias mínimas para as potências de U no painel sintético da etapa 10."""
import csv
import sys


def pico(pares):
    """U sempre residente. Alocar o destino antes de liberar os operandos."""
    vivos = {1}
    maior = 1
    for a, b in reversed(pares):
        vivos.discard(a+b)
        vivos.update((a, b))
        maior = max(maior, len(vivos)+1)
    if vivos != {1}:
        raise ArithmeticError("dependência não satisfeita")
    return maior


def candidatas(s, passos):
    """Enumera as cadeias crescentes com esse comprimento e último valor s."""
    valores = [1]
    pares = []

    def visitar(faltam):
        if faltam == 0:
            if valores[-1] == s:
                yield tuple(pares)
            return
        depois = faltam-1
        minimo = max(valores[-1]+1, ((s-1) >> depois)+1)
        maximo = s-depois
        # Percurso descendente. Mesmo o maior par restante pode ser pequeno.
        for j in range(len(valores)-1, -1, -1):
            b = valores[j]
            if b+b < minimo:
                break
            for i in range(j, -1, -1):
                a = valores[i]
                if a+b < minimo:
                    break
                if a+b > maximo:
                    continue
                valores.append(a+b)
                pares.append((a, b))
                yield from visitar(depois)
                pares.pop()
                valores.pop()

    yield from visitar(passos)


def otima(s):
    if not 1 <= s <= 87:
        raise ValueError("fora do painel")
    binaria = s.bit_length()+s.bit_count()-2
    for n in range((s-1).bit_length(), binaria+1):
        escolha = min(((pico(c), c) for c in candidatas(s, n)), default=None)
        if escolha is not None:
            return escolha
    raise ArithmeticError(s)


def validar(s, limite, pares):
    """Segunda contagem de memória, agora direta e com os últimos usos."""
    fim = {v: i for i, par in enumerate(pares) for v in par}
    vivos = {1}
    topo = anterior = 1
    for i, (a, b) in enumerate(pares):
        if not (a in vivos and b in vivos and a <= b and anterior < a+b <= s):
            raise ArithmeticError((s, i))
        anterior = a+b
        vivos.add(anterior)
        topo = max(topo, len(vivos))
        for v in {a, b}:
            if v != 1 and fim[v] == i:
                vivos.remove(v)
    if vivos != {1, s} or anterior != s or topo != limite:
        raise ArithmeticError((s, topo, pares))


if __name__ == "__main__":
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow(("s", "passos", "pico", "pares"))
    for s in range(1, 88):
        limite, pares = otima(s)
        validar(s, limite, pares)
        saida.writerow((s, len(pares), limite, ";".join(f"{a}+{b}" for a, b in pares)))
