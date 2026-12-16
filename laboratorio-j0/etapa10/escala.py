"""Custos de cadeias de expoentes em um modelo aritmético, sem cronometragem."""
import csv
from pathlib import Path
import sys

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB / "etapa9"))
from modelo import T, custo, exigir, inversao, ler, parametros, preparacao


def janela(s):
    """Base 2^w, tabela completa e operações já tabeladas sem custo duplicado."""
    n = s.bit_length()
    w = max(1, (n.bit_length()-1)//2)
    q = 1 << w
    k = (n+w-1)//w
    # Primeiro, obtém 1,2,...,q-1 por incrementos unitários.
    maior = q-1
    exigir(1 <= maior <= s, (s, w))
    passos = q-2
    atual = s >> ((k-1)*w)

    def somar(x, y):
        nonlocal maior, passos
        exigir((x < q or x == maior) and (y < q or y == maior), "operando ausente")
        z = x+y
        if z >= q:
            exigir(z > maior, "a cadeia deixou de ser crescente")
            passos += 1
            maior = z
        return z

    for j in reversed(range(k-1)):
        digito = (s >> (j*w)) & (q-1)
        for _ in range(w):
            atual = somar(atual, atual)
        if digito:
            atual = somar(atual, digito)
    exigir(atual == maior == s, (s, w))
    exigir((s-1).bit_length() <= passos <= q-2+(k-1)*(w+1), (s, passos))
    return w, passos


def percentual(p, q):
    """100*p/q com seis casas, arredondado apenas no fim."""
    v = (100_000_000*p + q//2)//q
    return f"{v//1_000_000}.{v%1_000_000:06d}"


def linha(h, nome, f, bs):
    r = 1 << h
    n = len(bs)
    s, t, e, m = parametros(f)
    binaria = s.bit_length()+s.bit_count()-2
    w, jan = janela(s)
    piso = (s-1).bit_length()
    exigir(m == binaria+t+e and piso <= min(binaria, jan), (h, nome))
    # O custo é afim no número de produtos por inversão, b.
    def total(rota):
        return n*custo(r, f, 0, rota, "local")+11*sum(bs)

    d, v = total("delta"), total("serie")
    g = (144*h+414)*r*r+(24*h-59)*r+h-5
    extra = preparacao(max(10*r, f), 0)-preparacao(f, 0)
    exigir(d-v == n*(g+extra), (h, nome))

    def ganho(nu, passos):
        alteracao = n*(nu*passos-8*binaria)*T(f)
        denominador = d+alteracao
        # Outra decomposição do mesmo denominador sem usar o contador binário.
        base = preparacao(max(10*r, f), 0)+(8*h+23)*T(10*r)+h+3
        alvo = n*(base+(nu*passos+8*(t+e)+7)*T(f))+11*sum(bs)
        exigir(denominador == alvo and v+alteracao > 0, (h, nome, nu, passos))
        return percentual(d-v, denominador)

    return [h, nome, s.bit_length(), s.bit_count(), w, (1 << w)-2, binaria, jan, piso,
            *(ganho(nu, l) for nu in (8, 4) for l in (binaria, jan, piso))]


def main():
    bs = [inversao(d["p"]) for d in ler(LAB / "etapa8/registros/curvas.csv")]
    exigir((len(bs), min(bs), max(bs)) == (224, 18, 47), "painel")
    for s in range(1, 88):
        janela(s)
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(("h familia bits_s uns_s largura pre_calculo L_bin L_jan piso_L "
                "pct_bin8 pct_jan8 teto_otima8 pct_bin4 pct_jan4 teto_otima4").split())
    for h in (5, 16, 64, 256, 1024, 4096):
        r = 1 << h
        for nome, f in (("8r", 8*r), ("9r", 9*r), ("10r", 10*r), ("10r+4", 10*r+4),
                        ("10r+4*2^(h//2)", 10*r+4*(1 << (h//2))), ("11r", 11*r)):
            w.writerow(linha(h, nome, f, bs))


if __name__ == "__main__":
    main()
