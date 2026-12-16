"""Tempos de parede no Linux, incluindo início do processo, cálculo e escrita."""
import csv
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns


def main():
    exe = Path(sys.argv[1]).resolve(strict=True)
    cpus = sorted(os.sched_getaffinity(0))
    maximo = min(len(cpus), 9)
    equipes = sorted({1, min(4, maximo), min(8, maximo), maximo})
    env = dict(os.environ, OMP_DYNAMIC="FALSE", OMP_PROC_BIND="spread",
               OMP_PLACES=",".join("{%d}" % i for i in cpus[:maximo]),
               OMP_THREAD_LIMIT=str(maximo), OMP_MAX_ACTIVE_LEVELS="1")
    rel = csv.writer(sys.stdout, lineterminator="\n")
    rel.writerow(["rodada", "threads", "campos", "tempo_ns"])
    refs = {f: (Path("registros") / f).read_bytes()
            for f in ("curvas_8191.csv", "sexticas.csv")}
    # A validação dos arquivos fica fora do trecho cronometrado.
    for rodada in range(1, 4):
        for n in equipes:
            env["OMP_NUM_THREADS"] = str(n)
            with TemporaryDirectory() as pasta:
                t = perf_counter_ns()
                saida = subprocess.check_output([exe, "--completo", pasta], env=env)
                dt = perf_counter_ns() - t
                if saida.decode().strip() != f"campos=491 threads={n}":
                    raise RuntimeError(saida)
                for nome, padrao in refs.items():
                    if (Path(pasta) / nome).read_bytes() != padrao:
                        raise ValueError(f"saída divergente em {nome}")
                rel.writerow([rodada, n, 491, dt])
                sys.stdout.flush()
        equipes = equipes[1:] + equipes[:1]


if __name__ == "__main__":
    main()
