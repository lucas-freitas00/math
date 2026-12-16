"""Confere arquivos e importações da versão ec-dlog-lean-v1 já baixada.

O resultado desta etapa é estático. Ela não executa Lean, nem verifica provas.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
from graphlib import TopologicalSorter


def auditar(raiz):
    pasta = raiz/'lean'/'ec-dlog-lean'
    fontes = {}
    for d, nomes in [('certified', ['ECSolve','DLog']), ('formal',['ECIdentity'])]:
        for nome in nomes:
            for f in (pasta/d/nome).rglob('*.lean'):
                fontes['.'.join(f.relative_to(pasta/d).with_suffix('').parts)]=f
            f = pasta/d/(nome+'.lean')
            if f.is_file():
                fontes[nome] = f
    for f in (pasta/'certified'/'auxiliary').glob('*.lean'):
        if f.stem in fontes:
            raise ValueError(f.stem)
        fontes[f.stem]=f
    def conferir(caminho):
        validos=set()
        for linha in (pasta/caminho).read_text(encoding='utf8').splitlines():
            digest, nome = linha.split('  ', 1)
            arq = (pasta/nome).resolve()
            if (not arq.is_relative_to(pasta.resolve()) or arq in validos
                    or hashlib.sha256(arq.read_bytes()).hexdigest()!=digest):
                raise ValueError(nome)
            validos.add(arq)
        return validos
    exportados = conferir('checks/logs/modules.sha256')
    arquivos = conferir('verification/sources.sha256')
    deps = {}
    for nome,f in fontes.items():
        if f.resolve() not in arquivos:
            raise ValueError(nome)
        imports = re.findall(r'(?m)^(?:(?:private|public|meta)\s+)*import[ \t]+([\w.]+)', f.read_text(encoding='utf8'))
        deps[nome] = {m for m in imports if m.split('.')[0] not in {'Mathlib','Std','Init','Lean'}}
        if deps[nome] - fontes.keys():
            raise ValueError(deps[nome]-fontes.keys())
    ordem = list(TopologicalSorter(deps).static_order())

    def alcance(inicial):
        modulos = {inicial}
        for nome in reversed(ordem):
            if nome in modulos:
                modulos.update(deps[nome])
        return modulos

    declaracao = alcance('ECSolve.Specification')
    prova = alcance('ECSolve.Verification')
    if {fontes[m].resolve() for m in prova} != exportados or not declaracao <= prova:
        raise ValueError('Dependências e manifesto divergentes')
    if (len(fontes), len(prova), len(declaracao)) != (522,506,50):
        raise ValueError('Contagem inesperada')
    return dict(fontes_Lean=len(fontes), manifesto_geral=len(arquivos),
                dependencias_com_a_raiz=len(prova),
                dependencias_da_especificacao_com_a_raiz=len(declaracao),
                conjunto_coincide_com_manifesto=True, prova_recompilada=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repositorio', type=Path)
    print(json.dumps(auditar(parser.parse_args().repositorio.resolve()), indent=2))
