"""Contraprova opcional para a versão v1 de Nakamura, com seis entradas fixadas.

Uso: python3 -ISB reproduzir.py /caminho/do/checkout-v1
O teste local independente (series.py) não precisa destes arquivos.
"""
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

# enkynakamura/ec-dlog-sqrt12-verifier @ 1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6
FONTES = {
    'attach_min.py': '631034732162aa5abf19f9c763146aa00aec6b5b481c06ad830ae9ba4a3dbdbb',
    'ecmine.py': '3cca952a21cf0d2bb01a4a5f9b20e4beb7bb9e85186a83be91c42c74eed76e47',
    'famdet.py': 'cc7666da3a1ed38abf877240c4d6089ade945df73506a273e615251cc1c2d6b5',
    'net2.py': '597b6f96d7fe315fc64da25a6860d55a578f8f006e7b03531f320edfb5e337c6',
    'run_attach3.py': '4b7a7b29b938284bdc29418c9ab6202e9abe6f83473cc1bfea19e7f49da36fdd',
    'theta_eval.py': '7b1eff72ed117b887d0c6ec5805bfd70056efe9e5b2e6686e0dba290c92ac7c6',
}


def copia(origem, pasta):
    for nome, esperado in FONTES.items():
        fonte = (origem / nome).read_bytes()
        if hashlib.sha256(fonte).hexdigest() != esperado:
            raise ValueError(f'Arquivo diferente do commit de referência: {nome}')
        (pasta / nome).write_bytes(fonte)


def executar(pasta, falhas):
    # A pasta contém somente os seis módulos de hashes conhecidos.
    codigo = ("import sys,runpy; sys.path.append('.'); "
              "runpy.run_path('run_attach3.py',run_name='__main__')")
    saida = subprocess.run([sys.executable, '-ISB', '-c', codigo], cwd=pasta,
                           env={}, stdout=subprocess.PIPE, check=True, timeout=90).stdout
    linhas = saida.decode('ascii').splitlines()
    marcadores = [re.findall(r'!!|==', l) for l in linhas if l.startswith('  v=')]
    if len(marcadores) != 63 or any(len(m) != 8 for m in marcadores):
        raise ValueError('Cobertura incompleta')
    erros = [sum(m.count('!!') for m in marcadores[i:i+21]) for i in (0, 21, 42)]
    veredito = 'FAIL' if sum(falhas) else 'PASS'
    if erros != falhas or linhas[-1] != 'VERDICT ' + veredito:
        raise ValueError((linhas[-2:], erros))
    print(f'  comparações = 504, falhas (101, 257, 103) = {erros}, veredito = {veredito}')
    print('  SHA-256 da saída original desta execução =', hashlib.sha256(saida).hexdigest())


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Informe o diretório do código v1 de Nakamura.')
    with TemporaryDirectory() as pasta:
        alvo = Path(pasta)
        copia(Path(sys.argv[1]), alvo)
        print('Seis arquivos conferidos. Versão publicada')
        executar(alvo, [48, 48, 48])
        fonte = alvo / 'famdet.py'
        linhas = fonte.read_bytes().splitlines(keepends=True)
        if linhas[34].strip() != b'b[hh]=acc*Z*Z.inv()*_c(sign,p,K)':
            raise ValueError('Linha 35 inesperada')
        linhas[34] = b'            b[hh]=acc*Z.inv()\n'
        fonte.write_bytes(b''.join(linhas))
        print('Uma única linha alterada na cópia temporária, famdet.py L35')
        executar(alvo, [0, 0, 0])


if __name__ == '__main__':
    main()
