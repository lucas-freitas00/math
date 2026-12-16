"""Testa a hipótese cíclica nos registros do laboratório e emite Markdown."""

from argparse import ArgumentParser
from collections import namedtuple
from csv import DictReader, Error
from math import gcd
from pathlib import Path

Grupo = namedtuple('Grupo', 'p lado n d g observada')


def conferir(linha, lado, s):
    p, t, a, b = (int(linha[k]) for k in ('p', 't', 'A', 'B'))
    n, d, c, previsao = (int(linha[f'{lado}_{k}'])
                         for k in ('n', 'd', 'cegos', 'previsao'))
    m = p - 1
    if not (131 <= p <= 8191 and p % 12 == 7 and a*a - a*b + b*b == p
            and 2*a - b == t and n == p + 1 - s*t
            and d == gcd(a-s, b) and d > 0 and n % (d*d) == m % d == 0):
        raise ValueError((p, lado, 'parâmetros incompatíveis com a família'))

    g = gcd(n, m)
    h = gcd(d, n // g)
    smith = gcd(d, m) * gcd(n // d, m) - 1
    if not (c == previsao == smith == g*h - 1):
        raise ValueError((p, lado, 'contagens divergentes', c, previsao, smith, g*h - 1))
    acerto = c == g - 1
    if acerto != (h == 1) or acerto != (m % (d*d*gcd(d, 3)) == 0):
        raise ValueError((p, lado, 'falha do critério de acerto', n, d, m))
    return Grupo(p, 'base' if s == 1 else 'torção', n, d, g, c)


def ler(caminho):
    grupos = []
    campos = set()
    with caminho.open(encoding='utf-8', newline='') as arquivo:
        for linha in DictReader(arquivo, strict=True):
            p = int(linha['p'])
            if p in campos:
                raise ValueError((p, 'campo repetido'))
            campos.add(p)
            grupos.append(conferir(linha, 'base', 1))
            grupos.append(conferir(linha, 'torcao', -1))
    if not grupos:
        raise ValueError('CSV sem registros')
    return sorted(grupos)


def totais(faixa, grupos):
    ciclicos = sum(r.d == 1 for r in grupos)
    erros = sum(r.observada != r.g - 1 for r in grupos)
    acertos = len(grupos) - ciclicos - erros
    print(f'| {faixa} | {len(grupos)} | {ciclicos} | {acertos} | {erros} |')


def relatorio(grupos):
    print(r"""# Quando a hipótese cíclica acerta por acaso?

Na família do laboratório ($j=0$, $p$ primo e $p\equiv7\pmod{12}$), tome $s=1$ na base e $s=-1$ na torção. Escreva $\pi=A+B\phi$, $N=p+1-st$, $m=p-1$ e $d=\gcd(A-s,B)$. **A contagem cíclica é exata se e somente se $d^2\gcd(d,3)\mid m$.**

## Demonstração

Como $A\equiv s$ e $B\equiv0\pmod d$, a norma $p=A^2-AB+B^2$ dá $d\mid m$. Ponha $g=\gcd(N,m)$ e $h=\gcd(d,N/g)$. Seja $C_s$ o número de pontos afins onde os conjugados coincidem. A forma de Smith $(d,N/d)$ dá, incluindo o ponto no infinito,

$$
C_s+1=d\gcd(N/d,m)=\gcd(N,dm)=gh,
$$

pois $N/g$ e $m/g$ são coprimos. A hipótese cíclica prevê $g-1$ pontos afins. Faltam $g(h-1)$ pontos nessa previsão. O acerto ocorre exatamente quando $h=1$, ou seja, quando $v_\ell(m)\ge v_\ell(N)$ para todo primo $\ell\mid d$.

Como $d^2\mid N$, o acerto exige $d^2\mid m$. Suponha então $d^2\mid m$. Nesta família $p\equiv7\pmod{12}$, logo $4\nmid m$ e $d$ é ímpar. Escreva $u=(A-s)/d$, $b=B/d$ e $T=2u-b$. As identidades

$$
m=N+sdT,\qquad 4N/d^2=T^2+3b^2
$$

dão $d\mid T$. Para todo primo $\ell\mid d$, temos $\ell\nmid b$, pois do contrário $\ell$ dividiria também $u$, contra $\gcd(u,b)=1$. Assim $v_\ell(N/d^2)=0$ para $\ell\ne3$. Se $3\mid d$, então $9\mid T^2$ e $v_3(3b^2)=1$, logo $v_3(N/d^2)=1$. Isso explica o fator extra $\gcd(d,3)$.

## Verificação nos registros

Cada campo contribui com dois grupos. Quando $d=1$, o grupo é cíclico e o acerto é garantido. Conferimos os dois critérios de acerto com as contagens afins observadas em cada grupo.

| Faixa de $p$ | Grupos | Cíclicos | Acertos com $d>1$ | Erros com $d>1$ |
| --- | ---: | ---: | ---: | ---: |""")
    for inicio, fim in ((131, 4095), (4096, 8191)):
        faixa = [r for r in grupos if inicio <= r.p <= fim]
        if faixa:
            totais(f'{inicio}–{fim}', faixa)
    totais('**Total**', grupos)

    acertos = [r for r in grupos if r.d > 1 and r.observada == r.g - 1]
    erros = [r for r in grupos if r.observada != r.g - 1]
    contra = sum((r.p - 1) % (r.d*r.d) == 0 for r in erros)
    if contra:
        print(f'\nEm {contra} dos {len(erros)} erros, $d^2\\mid m$. '
              'Nesses casos faltou um fator 3 em $m$.')
    if not acertos:
        return
    print(r"""
### Exemplos

**Acertar a contagem não prova que o grupo é cíclico.** Para $d=3$, por exemplo, é preciso que $27\mid m$. A tabela reúne todos os acertos com $d>1$ e, quando disponível, o primeiro erro em ordem de $p$ com o mesmo par $(N,d)$. As duas últimas colunas excluem o ponto no infinito.

| $p$ | Grupo | $N$ | $d$ | $m$ | Hipótese cíclica | Observação |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |""")
    for r in acertos:
        par = next((e for e in erros if (e.n, e.d) == (r.n, r.d)), None)
        for caso in (r, par):
            if caso is not None:
                print(f'| {caso.p} | {caso.lado} | {caso.n} | {caso.d} | '
                      f'{caso.p - 1} | {caso.g - 1} | {caso.observada} |')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('arquivo', type=Path, help='CSV no formato de curvas.csv')
    args = cli.parse_args()
    try:
        relatorio(ler(args.arquivo))
    except (OSError, Error, KeyError, TypeError, ValueError) as erro:
        cli.exit(1, f'Falha na conferência do CSV: {erro}\n')
