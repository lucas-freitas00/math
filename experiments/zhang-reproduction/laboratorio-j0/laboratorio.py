"""Auditoria finita dos dois conjugados de Frobenius em curvas j=0 pequenas."""

from argparse import ArgumentParser
from collections import Counter
from csv import DictWriter
from io import StringIO
import json
from math import comb, gcd, isqrt
from pathlib import Path

PASTA = Path(__file__).resolve().parent
CAMPOS = range(131, 4096)
O = None  # ponto no infinito


def exigir(condicao, *contexto):
    if not condicao:
        raise ValueError(contexto)


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def coorte(p, n):
    if not primo(n):
        return 'composta'
    if p == n:
        return 'anomala'
    if n < p and p % 24 == 7 and n % 24 == 1:
        return 'estrita'
    return 'prima_ampliada'


def afins(p, c):
    """Pontos afins de y² = x³ + c, cada raiz listada exatamente uma vez."""
    raizes = [[] for _ in range(p)]
    for y in range(p):
        raizes[y * y % p].append(y)
    return [(x, y) for x in range(p) for y in raizes[(x**3 + c) % p]]


def traco_binomial(p):
    """Coeficiente de x^(p-1) em (x³ + 7)^((p-1)/2), centrado módulo p."""
    m = (p - 1) // 2
    r = comb(m, (p - 1) // 3) * pow(7, (p - 1) // 6, p) % p
    return r if r <= m else r - p


def parametros(p, t):
    """Escolha pelo diferencial, sem consultar pontos ou suas ordens."""
    beta = next(u for u in range(2, p) if (u*u + u + 1) % p == 0)
    b = isqrt((4*p - t*t) // 3)
    exigir(3*b*b == 4*p - t*t and (t+b) % 2 == 0, p, 'discriminante')
    candidatos = [((t+k)//2, k) for k in (b, -b)]
    certos = [(a, k) for a, k in candidatos if (a + k*beta) % p == 0]
    exigir(len(certos) == 1, p, 'orientação')
    a, b = certos[0]
    exigir(2*a - b == t and a*a - a*b + b*b == p, p, 'traço e norma')
    return beta, a, b


def oposto(p, ponto):
    if ponto is O:
        return O
    x, y = ponto
    return x, -y % p


def somar(p, u, v):
    if u is O:
        return v
    if v is O:
        return u
    x, y = u
    z, w = v
    if x == z:
        if (y + w) % p == 0:
            return O
        m = 3*x*x * pow(2*y, -1, p) % p
    else:
        m = (w-y) * pow(z-x, -1, p) % p
    r = (m*m - x - z) % p
    return r, (m*(x-r) - y) % p


def multiplo(p, k, ponto):
    """Somente coeficientes pequenos e públicos da experiência."""
    exigir(p in CAMPOS and abs(k) <= p, p, k)
    if k < 0:
        ponto = oposto(p, ponto)
    r = O
    for bit in bin(abs(k))[2:]:
        r = somar(p, r, r)
        if bit == '1':
            r = somar(p, r, ponto)
    return r


def phi(p, beta, ponto):
    if ponto is O:
        return O
    x, y = ponto
    return beta*x % p, y


def verificar_lado(p, sinal, pontos, beta, a, b):
    """sinal +1 na curva original, -1 no modelo y²=x³-7 da torção."""
    n = len(pontos) + 1
    u = a - sinal
    exigir(u*u - u*b + b*b == n, p, sinal, 'norma de pi - sinal')
    d = gcd(u, b)
    exigir(n % (d*d) == 0, p, sinal, 'divisores elementares')
    # Contagem prevista pelo modelo de Smith, excluindo O.
    previsao = gcd(d, p-1) * gcd(n//d, p-1) - 1
    restantes = set(pontos)
    orbitas = Counter()
    cegos = 0
    testemunhas = {}
    for ponto in pontos:
        imagem = phi(p, beta, ponto)
        segunda = phi(p, beta, imagem)
        exigir(phi(p, beta, segunda) == ponto, p, sinal, ponto, 'phi³')
        exigir(somar(p, imagem, segunda) == oposto(p, ponto),
               p, sinal, ponto, '1 + phi + phi²')
        if ponto in restantes:
            trio = {ponto, imagem, segunda}
            orbita = trio | {oposto(p, v) for v in trio}
            exigir(len(orbita) in (2, 3, 6) and orbita <= restantes,
                   p, sinal, ponto, 'partição em órbitas')
            orbitas[len(orbita)] += 1
            restantes -= orbita

        esperado = ponto if sinal == 1 else oposto(p, ponto)
        termo_a = multiplo(p, a, ponto)
        termo_b = multiplo(p, b, ponto)
        orientado = somar(p, termo_a, phi(p, beta, termo_b))
        conjugado = somar(p, termo_a, phi(p, beta*beta % p, termo_b))
        exigir(orientado == esperado, p, sinal, ponto, 'Frobenius orientado')
        cego = conjugado == esperado
        exigir(cego == (multiplo(p, p-1, ponto) is O),
               p, sinal, ponto, 'critério de coincidência')
        cegos += cego
        if ponto[0] and ponto[1]:
            tipo = 'coincide' if cego else 'distingue'
            if tipo not in testemunhas:
                testemunhas[tipo] = {'P': ponto, 'pi': orientado, 'conjugado': conjugado}
    exigir(not restantes and sum(k*v for k, v in orbitas.items()) == n-1,
           p, sinal, 'cobertura')
    exigir(cegos == previsao, p, sinal, 'Smith', cegos, previsao)
    return {
        'n': n, 'd': d, 'orbitas_2': orbitas[2], 'orbitas_3': orbitas[3],
        'orbitas_6': orbitas[6], 'cegos': cegos, 'previsao': previsao,
    }, testemunhas


def ordem_extensao(p):
    """Conta E(F_{p²}) sem usar o traço ou a lei de grupo. i²=-1."""
    exigir(p in CAMPOS and p % 4 == 3, p, 'extensão')
    chi = [pow(x, (p-1)//2, p) for x in range(p)]
    chi = [-1 if v == p-1 else v for v in chi]
    quadrados = [v*v % p for v in range(p)]
    cubos = [x**3 % p for x in range(p)]
    total = p*p + 1
    # Para x=u+iv, N(x³+7)=(u²+v²)³+14u(u²-3v²)+49.
    for u, u2 in enumerate(quadrados):
        c = 14*u*u2 + 49
        k = 42*u
        total += sum(chi[(cubos[(u2+v2) % p] + c - k*v2) % p] for v2 in quadrados)
    return total


def executar():
    linhas = []
    resumo = {'intervalo_p': [CAMPOS.start, CAMPOS.stop - 1], 'coortes': {},
              'extensoes': [], 'testemunhas': {}}
    for p in CAMPOS:
        if p % 12 != 7 or not primo(p):
            continue
        t = traco_binomial(p)
        exigir(t != 0 and t*t <= 4*p, p, 'Hasse e ordinariedade')
        beta, a, b = parametros(p, t)
        base = afins(p, 7)
        torcao = afins(p, -7)
        exigir(len(base) == p-t and len(torcao) == p+t, p, 'contagens')
        grupo = coorte(p, len(base) + 1)
        linha = dict(p=p, coorte=grupo, t=t, beta=beta, A=a, B=b)
        totais = resumo['coortes'].setdefault(grupo, Counter())
        totais['curvas'] += 1
        for lado, sinal, pontos in (('base', 1, base), ('torcao', -1, torcao)):
            dados, exemplos = verificar_lado(p, sinal, pontos, beta, a, b)
            linha.update({f'{lado}_{k}': v for k, v in dados.items()})
            totais[lado + '_afins'] += len(pontos)
            totais[lado + '_cegos'] += dados['cegos']
            totais[lado + '_com_cegos'] += int(dados['cegos'] > 0)
            totais[lado + '_todos_cegos'] += int(dados['cegos'] == len(pontos))
            if len(exemplos) == 2:
                resumo['testemunhas'].setdefault(f'{grupo}_{lado}', dict(p=p, **exemplos))
        linha['ordem_fp2_medida'] = ''
        if grupo == 'estrita':
            exigir(6*linha['base_orbitas_6'] == len(base), p, 'órbitas livres')
            medida = ordem_extensao(p)
            produto = linha['base_n'] * linha['torcao_n']
            exigir(medida == produto == (p+1)**2 - t*t, p, 'extensão quadrática')
            linha['ordem_fp2_medida'] = medida
            resumo['extensoes'].append(dict(p=p, abscissas=p*p, ordem=medida))
        linhas.append(linha)
    resumo['campos'] = len(linhas)
    resumo['pontos_afins'] = sum(
        v['base_afins'] + v['torcao_afins'] for v in resumo['coortes'].values()
    )
    resumo['abscissas_fp2'] = sum(item['abscissas'] for item in resumo['extensoes'])
    tabela = StringIO()
    escritor = DictWriter(tabela, fieldnames=linhas[0].keys(), lineterminator='\n')
    escritor.writeheader()
    escritor.writerows(linhas)
    return {'curvas.csv': tabela.getvalue(),
            'resumo.json': json.dumps(resumo, indent=2, sort_keys=True) + '\n'}


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--gravar', action='store_true', help='substitui somente os dois registros locais')
    args = cli.parse_args()
    arquivos = executar()
    for nome, conteudo in arquivos.items():
        caminho = PASTA / nome
        if args.gravar:
            caminho.write_bytes(conteudo.encode('utf-8'))
        else:
            exigir(caminho.read_bytes() == conteudo.encode('utf-8'), 'registro divergente', nome)
    resumo = json.loads(arquivos['resumo.json'])
    print('Registros', 'gravados' if args.gravar else 'conferidos')
    print(resumo['campos'], 'campos,', resumo['pontos_afins'], 'pontos afins,',
          len(resumo['extensoes']), 'extensões quadráticas')


if __name__ == '__main__':
    main()
