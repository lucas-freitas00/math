"""Compila os módulos isolados e consulta a dependência de axiomas de cada teorema público."""
from pathlib import Path
import re
import subprocess
import sys

MODULOS = {
    "Criterio": ["divisibilidade_traco", "quocientes", "criterio_norma", "criterio"],
    "Contagem": ["mdc_tres", "mdc_primitivo", "contagem", "contagem_afim"],
    "Classificacao": ["divisor_elementar", "contagem_candidata"],
}
namespace = "LaboratorioJ0"
if sys.argv[1:] == ["--bitcoin"]:
    namespace = "BitcoinPeriodo"
    MODULOS = {"../bitcoin/Periodo": [
        "pot_ok", "ordem", "lucas", "certificado", "cadeia", "primos", "parametros",
        "classe_sete", "sem_coincidencia", "retorno", "sinal", "decomposicao",
        "residuos", "periodo", "periodo_x", "periodo_x3", "sem_rotacao",
    ]}
elif sys.argv[1:]:
    raise SystemExit("Uso: verificar.py [--bitcoin]")
padrao = {"propext", "Classical.choice", "Quot.sound"}
versao = Path("lean-toolchain").read_text().strip().split(":v")[-1]
if not subprocess.check_output(["lean", "--version"], text=True).startswith(
        f"Lean (version {versao},"):
    raise RuntimeError(f"Este teste usa Lean {versao}")
print(f"Lean {versao}")
for arquivo, nomes in MODULOS.items():
    modulo = Path(arquivo + ".lean")
    fonte = modulo.read_text(encoding="utf-8")
    comandos = [f"#print axioms {namespace}.{nome}" for nome in nomes]
    args = ["lean", "-j2", "-DwarningAsError=true"]
    subprocess.run([*args, str(modulo)], check=True)
    log = subprocess.check_output([*args, "--stdin"], text=True,
                                  input=fonte + "\n" + "\n".join(comandos) + "\n")
    for nome in nomes:
        padrao_nome = re.escape(f"'{namespace}.{nome}'")
        resposta = re.search(padrao_nome + r" (?:depends on axioms: \[([^]]*)\]"
                             r"|does not depend on any axioms)", log)
        if not resposta:
            raise ValueError(log)
        axiomas = set((resposta[1] or "").replace(",", " ").split())
        if not axiomas <= padrao:
            raise ValueError((nome, axiomas))
        print(f"{modulo.stem}.{nome}  " + (", ".join(sorted(axiomas)) or "nenhum"))
