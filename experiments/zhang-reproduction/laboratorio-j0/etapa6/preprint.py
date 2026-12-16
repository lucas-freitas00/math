"""Auditoria estática da versão ec-dlog-sqrt12-v1. Nenhum código externo é executado."""
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile

RAIZ = Path(__file__).resolve().parents[4]
PAPEL = RAIZ / 'preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026'
ARQUIVO = RAIZ / 'lean/ec-dlog-lean'
SUPLEMENTO = RAIZ / 'lean/ec-dlog-sqrt12'


def ler(path, digest):
    dados = path.read_bytes()
    if sha256(dados).hexdigest() != digest:
        raise ValueError(f'SHA-256 divergente em {path.name}')
    return dados


def conferir(base, indice, digest):
    nomes = set()
    for linha in ler(base / indice, digest).decode().splitlines():
        soma, nome = linha.split('  ', 1)
        if nome in nomes or not (base / nome).resolve().is_relative_to(base):
            raise ValueError(nome)
        ler(base / nome, soma)
        nomes.add(nome)
    return nomes


def fontes():
    nomes = conferir(PAPEL, 'SHA256SUMS.txt',
                     '34699e9a48ac028a8c7af13865ae4b82c59a4b759553ded4dfbb25c730a0b589')
    pdf = 'fc682a2fe65856ab5a1b4a9f66a64c9dc8ff0909346977a341f211a921a86b80'
    ler(PAPEL / 'paper.pdf', pdf)
    print('ec-dlog-sqrt12-v1 PDF SHA-256', pdf)
    with ZipFile(PAPEL / 'hexagon-source.zip') as z:
        tex = {n[6:] for n in nomes if n.startswith('build/') and n.endswith('.tex')}
        if sorted(tex) != sorted(z.namelist()):
            raise ValueError('Lista de fontes divergente')
        for nome in tex:
            if z.read(nome) != (PAPEL / 'build' / nome).read_bytes():
                raise ValueError(nome)
    print('Manifesto do preprint', len(nomes), 'arquivos. Fontes iguais no ZIP', len(tex))


def locais():
    nomes = conferir(ARQUIVO, 'checks/logs/modules.sha256',
                     'f40c1b63809d2f07ea498fbbe4638f13a881c0e0e134e531b7ab92a44c0ea9fa')
    print('Manifesto modules.sha256', len(nomes), 'arquivos')
    modulos = {}
    for nome in nomes:
        partes = Path(nome).with_suffix('').parts
        modulo = '.'.join(partes[2:] if partes[1] == 'auxiliary' else partes[1:])
        if modulo in modulos:
            raise ValueError(modulo)
        modulos[modulo] = ARQUIVO / nome
    # Cabeçalhos observados na v1. Percurso textual, sem elaborar termos Lean.
    for inicio in ('ECSolve.Specification', 'ECSolve.Verification'):
        fila = [inicio]
        vistos, mathlib = set(), set()
        while fila:
            atual = fila.pop()
            if atual in vistos:
                continue
            vistos.add(atual)
            for linha in modulos[atual].read_text(encoding='utf-8').splitlines():
                if not linha.startswith('import '):
                    continue
                if not re.fullmatch(r'import [a-zA-Z0-9_.]+', linha):
                    raise ValueError(linha)
                imp = linha[7:]
                if imp.startswith('Mathlib.'):
                    mathlib.add(imp)
                elif imp in modulos:
                    fila.append(imp)
                else:
                    raise ValueError(f'Falta o módulo {imp}')
        print(inicio, len(vistos), 'locais na árvore de imports, incluindo a raiz,',
              len(mathlib), 'imports distintos de Mathlib')
        if 'ECSolve.Specification' not in vistos:
            raise ValueError('Especificação ausente')
    return modulos


def interface(modulos):
    dados = ler(SUPLEMENTO / 'v1-interface.txt',
                '44d3b0295c0cae49041f46b47b00129b276ec7d0b56d16f027e13fdeb8c3f659')
    restantes = {'ECSolve.Specification', 'ECIdentity.Rate', 'LocalTape',
                 'RateSqrtTwelve', 'AgainstV1'}
    for linha in dados.decode().splitlines():
        if ' SHA-256 ' not in linha:
            continue
        modulo, soma = linha.split(' SHA-256 ')
        restantes.remove(modulo)
        caminho = (modulos[modulo] if modulo == 'ECSolve.Specification' else
                   SUPLEMENTO / (modulo.replace('.', '/') + '.lean'))
        ler(caminho, soma)
        print('Interface', modulo, 'OK')
    if restantes:
        raise ValueError(restantes)


if __name__ == '__main__':
    fontes()
    interface(locais())
