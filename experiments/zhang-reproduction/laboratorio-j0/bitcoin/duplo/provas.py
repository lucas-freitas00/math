"""Compila as dependências e verifica os axiomas dos novos teoremas públicos."""
import os
from pathlib import Path
import re
import subprocess
import sys

LAB = Path(__file__).resolve().parents[2]
LEAN = LAB/"lean"
DEST = Path(sys.argv[1]).resolve()
DEST.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, LEAN_PATH=str(DEST))
MODULOS = {
    "Periodo": [],
    "Duplo": ["parametros", "primosM", "decomposicao", "retorno", "residuos",
              "periodo", "periodo_x", "sem_negacao", "periodo_x3", "raiz_cubica",
              "periodo_sobre_ciclos"],
    "Composicao": ["parametros_compostos", "periodo_mais", "periodo_menos",
                   "projecoes", "soma_nove", "orientacao"],
}
versao = (LEAN/"lean-toolchain").read_text().strip().split(":v")[-1]
if not subprocess.check_output(["lean", "--version"], text=True, cwd=LEAN).startswith(
        f"Lean (version {versao},"):
    raise RuntimeError(f"Este teste usa Lean {versao}")
print("Lean", versao)
args = ["lean", "-j2", "-DwarningAsError=true"]
for modulo, nomes in MODULOS.items():
    raiz = LAB/"bitcoin" if modulo == "Periodo" else LAB/"bitcoin"/"duplo"
    subprocess.run([*args, "-R", raiz, "-o", DEST/(modulo+".olean"), raiz/(modulo+".lean")],
                   env=ENV, cwd=LEAN, check=True)
    if not nomes:
        continue
    ns = "BitcoinPeriodo.Duplo"
    comandos = [f"import {modulo}", *(f"#print axioms {ns}.{nome}" for nome in nomes)]
    log = subprocess.check_output([*args, "--stdin"], text=True, env=ENV,
                                  cwd=LEAN, input="\n".join(comandos)+"\n")
    for nome in nomes:
        res = re.search(re.escape(f"'{ns}.{nome}'") +
                        r" (?:depends on axioms: \[([^]]*)\]|does not depend on any axioms)", log)
        if not res:
            raise ValueError(log)
        axiomas = set((res[1] or "").replace(",", " ").split())
        if not axiomas <= {"Classical.choice", "propext", "Quot.sound"}:
            raise ValueError((nome, axiomas))
        print(f"{modulo}.{nome}  " + (", ".join(sorted(axiomas)) or "nenhum"))
