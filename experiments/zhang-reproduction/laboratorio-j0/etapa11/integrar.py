"""Ensaio de confirmação no caminho público. Altera somente cópias temporárias."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

BASE = Path(__file__).resolve().parent
METODOS = ("oficial", "controle", "alt1", "alt2", "alt3", "alt4")
FLAGS = ["-std=gnu99", "-DENABLE_MODULE_EXTRAKEYS", "-DENABLE_MODULE_SCHNORRSIG"]


def trocar_blocos(original, codigo, metodo):
    trecho = codigo.split(f"static int {metodo}(", 1)[1].split("    t = x223;", 1)[0]
    declaracao = trecho.splitlines()[1].replace(", t;", ", t1;")
    passos = trecho.split("    int j;\n", 1)[1]
    a = original.index("    secp256k1_fe x2, x3, x6")
    b = original.index("\n", a)
    i = original.index("    secp256k1_fe_sqr(&x2, a);", b)
    j = original.index("    /* The final result is then assembled", i)
    # Preserva assinatura, qualificadores, verificações e montagem final da biblioteca.
    return original[:a] + declaracao + original[b:i] + passos + "\n" + original[j:]


def compilar(tmp, opt, metodo):
    nome = f"{opt}-{metodo}"
    pasta = tmp / nome
    shutil.copytree(tmp / "upstream", pasta)
    h = pasta / "src/field_impl.h"
    if metodo != "oficial":
        h.write_text(trocar_blocos(h.read_text(), (tmp / "potencias.h").read_text(), metodo))
    obj = pasta / "lib.o"
    exe = pasta / "painel"
    flags = ["gcc", f"-{opt}", *FLAGS, "-I.", "-Isrc", "-Iinclude", f"-I{tmp}"]
    subprocess.run([*flags, "-fstack-usage", "-c", "src/secp256k1.c", "-o", obj],
                   cwd=pasta, check=True)
    subprocess.run([*flags, "-DSO_API", BASE / "painel.c", obj, tmp / "ecmult.o",
                    tmp / "ecmult_gen.o", "-o", exe], cwd=pasta, check=True)
    linhas = (pasta / "lib.su").read_text().splitlines()
    # Algumas compilações incorporam a raiz na rotina que constrói o ponto.
    uso = next((l.split("\t")[1] for l in linhas if ":secp256k1_fe_sqrt\t" in l), "")
    subprocess.run(["objcopy", "-O", "binary", "--only-section=.text", exe, "texto"],
                   cwd=pasta, check=True)
    return exe, uso, hashlib.sha256((pasta / "texto").read_bytes()).hexdigest()


def principal(tmp, destino):
    esperado = (BASE / "registros/conformidade.txt").read_text().splitlines()[1:]
    chaves = [(o, m) for o in ("O3", "O2") for m in METODOS]
    with ThreadPoolExecutor(max_workers=4) as pool:
        dados = dict(zip(chaves, pool.map(lambda x: compilar(tmp, *x), chaves)))
    with (tmp / "binarios.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["compilacao", "metodo", "pilha_bytes", "sha256_text"])
        for (opt, metodo), (_, uso, h) in dados.items():
            w.writerow([opt, metodo, uso, h])
            if metodo == "controle" and h != dados[opt, "oficial"][2]:
                raise ValueError(f"{opt} gerou código diferente no controle")
    if os.environ.get("CPU"):
        os.sched_setaffinity(0, {int(os.environ["CPU"])})
    with (tmp / "api.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["compilacao", "serie", "rodada", "posicao", "metodo",
                    "ponto_6000_ns", "verificar_2000_ns", "completa_2000_ns"])
        for opt, serie in (("O3", "A"), ("O2", "A"), ("O2", "B"), ("O3", "B")):
            for r in range(12):
                for p in range(6):
                    m = METODOS[(r + (p if r < 6 else -p)) % 6]
                    linhas = subprocess.check_output([dados[opt, m][0]], text=True).splitlines()
                    if linhas[:-3] != esperado:
                        raise ValueError((opt, serie, r, m))
                    w.writerow([opt, serie, r+1, p+1, m, *map(int, linhas[-3:])])
            print(f"API {opt}-{serie} concluída.", flush=True)
    for nome in ("binarios.csv", "api.csv"):
        shutil.copyfile(tmp / nome, destino / nome)


if __name__ == "__main__":
    principal(Path(sys.argv[1]), Path(sys.argv[2]))
