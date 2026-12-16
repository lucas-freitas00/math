"""Repete os testes finitos e compara os resultados com as referências locais."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory

AQUI = Path(__file__).resolve().parent
EXPERIMENTOS = AQUI.parent
RAIZ = EXPERIMENTOS.parent
REGISTROS = AQUI / 'registros'
GRUPOS = ('net', 'spheres', 'tate', 'cones', 'lift', 'locality', 'gaussian')


def comparar(obtido, esperado, nome):
    if obtido != esperado:
        raise ValueError(f'Divergência em {nome}')
    print('OK ', nome, flush=True)


def executar(arquivo, *args, pacotes=False):
    with TemporaryDirectory() as tmp:
        saida = check_output([sys.executable, '-IB' if pacotes else '-IBS',
                              str(arquivo), *args], cwd=tmp)
    return saida.replace(b'\r\n', b'\n')


def curvas(essencial):
    for nome, saida, args in (
        ('teste_pesos.py', 'pesos.json', ()),
        ('tamanho_tabela.py', 'tamanho.json', ()),
        ('conferir_fontes.py', 'fontes.json', (str(RAIZ),)),
    ):
        obtido = json.loads(executar(AQUI / nome, *args))
        comparar(obtido, json.loads((REGISTROS / saida).read_bytes()), nome)
    pasta = EXPERIMENTOS / 'ec-dlog-lean'
    comparar(executar(pasta / 'check_examples.py'), (pasta / 'expected.txt').read_bytes(),
             'sete exemplos de ec-dlog-lean')
    if essencial:
        return
    pasta = EXPERIMENTOS / 'ec-dlog-sqrt12'
    texto = bytearray()
    for grupo in GRUPOS:
        programa = f'check_{grupo}.py'
        texto.extend(f'\n{programa}\n'.encode())
        texto.extend(executar(pasta / programa, pacotes=grupo == 'gaussian'))
    comparar(texto, (pasta / 'finite-tests.txt').read_bytes(),
             'sete grupos de ec-dlog-sqrt12')


def binarios():
    pasta = EXPERIMENTOS / 'binary-dlog'
    ambiente = dict(os.environ, OPENBLAS_NUM_THREADS='3', OMP_NUM_THREADS='3')
    # Os programas do autor usam imports relativos à pasta e verificações por assert.
    for chave in ('PYTHONPATH', 'PYTHONOPTIMIZE', 'PYTHONHOME'):
        ambiente.pop(chave, None)

    def rodar(*args, pacotes=False):
        return check_output([sys.executable, '-EB' if pacotes else '-EBS', *args],
                            cwd=pasta, env=ambiente).replace(b'\r\n', b'\n')

    comparar(rodar('tests/check_published.py'), (REGISTROS / 'certificados.txt').read_bytes(),
             '17 certificados')
    with TemporaryDirectory() as tmp:
        alvo = Path(tmp) / 'comparacao.json'
        rodar('-m', 'reference.check', '--extended', '--save', str(alvo))
        comparar(alvo.read_bytes(), (pasta / 'reference/checks.json').read_bytes(),
                 'reference.check --extended')
        alvo.unlink()
        # O programa valida os dois JSON internamente. Os tempos de execução variam.
        saida = rodar('tests/grid_hermite_d3.py', pacotes=True)
        comparar(saida.splitlines()[-5:], (REGISTROS / 'matrizes21.txt').read_bytes().splitlines()[-5:],
                 'matrizes de grau 21 e 75 rótulos')
        saida = rodar('tests/two_example.py', '--all-orbits', '--jobs', '5', '--save', str(alvo))
        comparar(alvo.read_bytes(), (pasta / 'tests/two_example_results.json').read_bytes(),
                 'grau 21 e órbitas de Frobenius')
        comparar(saida, (REGISTROS / 'orbitas21.txt').read_bytes(), 'transcrição das órbitas')


def main():
    parser = ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument('--essencial', action='store_true', help='Somente biblioteca padrão')
    grupo.add_argument('--com-binarios', action='store_true', help='Incluir os testes de campos binários')
    args = parser.parse_args()
    # Vincula as quatro referências do repositório aos bytes obtidos na reprodução.
    for linha in (REGISTROS / 'referencias.sha256').read_text(encoding='utf8').splitlines():
        esperado, caminho = linha.split('  ', 1)
        arquivo = (RAIZ / caminho).resolve()
        if not arquivo.is_relative_to(EXPERIMENTOS):
            raise ValueError(caminho)
        comparar(sha256(arquivo.read_bytes()).hexdigest(), esperado, caminho)
    curvas(args.essencial)
    if args.com_binarios:
        binarios()
    print('Verificação finita concluída. A prova Lean não foi recompilada.')


if __name__ == '__main__':
    main()
