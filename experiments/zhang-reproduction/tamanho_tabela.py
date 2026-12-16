"""Checagem aritmética do desvio de fluxo em ec-dlog-lean-v1, sem operar sobre pontos.

Tradução das definições de tamanho para inteiros. A contagem representa o número
de candidatos para a interpolação descrita na prova, não o custo de uma execução.
"""
from math import isqrt, log2, log, sqrt
import json


def conferir():
    # Para qualquer q com 2^255 < q < 2^256, incluindo todo primo de 256 bits.
    # TraceCRTScale.bitSpan e TraceCRTParams.columns, digitWidth e oddRadix.
    n = 3 + 256
    c = (n - 1).bit_length()
    d = isqrt((n - 1)//c) + 1
    largura = (n + d - 1)//d
    B = (1 << largura) + 1

    # DegreeEdge.radius, HeightControl.netBudget, NetHeight.cap,
    # QuotientHalveCommon.budget, DegreeFamily.order, Bounds.precision.
    s = 3*d - 1
    H = 100*(d+1)**3 * B**2
    limite = 16**(4*s+7)
    denominador = 2 * limite * (13 * 3**(s - 1)) * (8 * (H+1)**2)
    K = 2 * (denominador+1) * (4*d + d*B**2)

    # ExpandEdge, ExpandPowers, ExpandNodes, Bounds.poolSize e BoundsBits.tableSize.
    marcas = 3 + 3*s + 2*s*s
    deslocamento = (4*d+d)*(1+B*H+K)**2 + 20*d*B**2*H**2
    grau = (2+3*marcas)*deslocamento
    nos = (K+1)*grau + 1
    total = max(nos + (K+1)*(1+2*marcas), 2*s+4)

    # Checagem independente por desigualdades. Nem precisamos do K exato.
    if not (n == 259 and d == 6 and largura == 44 and
            total >= grau >= deslocamento >= (B*H)**2 >= B**6 > 2**264 > 2**256):
        raise ArithmeticError('A cadeia de limites inferiores falhou.')
    if total.bit_length() != 1909:
        raise ArithmeticError('Tamanho diferente do esperado.')
    # Artigo distinto. Só o termo principal, na aproximação q ≈ 2^256.
    lnq = 256 * log(2)
    estimativa = sqrt(12 * lnq * log(lnq))/log(2)
    return dict(n=n, d=d, largura=largura, B=B, tamanho_em_bits=total.bit_length(),
                log2_tableSize=round(log2(total),6),
                ramo_de_Algorithm_odd='finiteScan',
                outro_artigo_log2_termo_principal=round(estimativa,6))


if __name__ == '__main__':
    print(json.dumps(conferir(), indent=2))
