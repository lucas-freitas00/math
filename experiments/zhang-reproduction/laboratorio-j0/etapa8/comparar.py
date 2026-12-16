"""Razões por largura primeiro. Medianas entre as sete larguras depois."""
import csv
from statistics import median
from pathlib import Path
import sys


def resultados(pasta, nome):
    with (pasta / "resumo.csv").open(encoding="utf-8") as f:
        z = {(int(d["threads"]), int(d["bits"]), int(d["r"]), d["metodo"]): d
             for d in csv.DictReader(f)}
    for t in (1, 9):
        for r in (1, 2, 4, 8, 16, 32):
            def dados(m, col="mediana_ns", equipe=t):
                return [float(z[equipe, b, r, m][col]) for b in range(12, 31, 3)]

            def proporcao(i, j, col="mediana_ns"):
                return [a/b for a, b in zip(dados(i, col), dados(j, col))]

            razao = proporcao("delta", "P2")
            us = [median(dados(m))/1000 for m in ("D", "delta", "P2", "P2_controle")]
            economia = [100*(1-median(proporcao("P2", "delta", col)))
                        for col in ("mediana_ns", "produtos_por_trio", "pico_bytes")]
            fixo = [100*(median(proporcao("P2_controle", "delta", col))-1)
                    for col in ("mediana_ns", "produtos_por_trio")]
            paralela = median(x/y for x, y in zip(dados("P2", equipe=1), dados("P2")))
            valores = [*us, min(razao), median(razao), max(razao), *economia, *fixo, paralela]
            yield [nome, t, r, *(f"{v:.5f}" for v in valores)]


if __name__ == "__main__":
    base = Path(sys.argv[1])
    csvout = csv.writer(sys.stdout, lineterminator="\n")
    csvout.writerow(("serie threads r D_us delta_us P2_us controle_us razao_min razao_med razao_max "
                     "menos_tempo_pct menos_produtos_pct menos_bytes_pct mais_tempo_fixo_pct "
                     "mais_produtos_fixo_pct vazao_relativa_P2").split())
    csvout.writerows(resultados(base, "principal"))
    csvout.writerows(resultados(base / "replica", "replica"))
