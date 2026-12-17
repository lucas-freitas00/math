"""Conferência das somas e cobertura do placar. O mérito é avaliado no relatório."""
import csv
from collections import Counter
from pathlib import Path

with Path("placar.csv").open(encoding="utf8", newline="") as f:
    linhas = list(csv.DictReader(f))
esperados = [f"A{i}-{h}" for i in range(1, 7) for h in "CER"]
if [l["id"] for l in linhas] != esperados:
    raise ValueError("Cobertura do placar")
equipes, resultados = Counter(), Counter()
for l in linhas:
    campos = "previsao verificacao contraprova desempenho lean novidade".split()
    pontos = [int(l[x]) for x in campos]
    if any(v not in (0, teto) and not (i == 3 and v == 25)
           for i, (v, teto) in enumerate(zip(pontos, [5, 10, 20, 40, 50, 100]))):
        raise ValueError(l)
    if bool(l["enunciado_refutado"]) != bool(pontos[2]) or sum(pontos) != int(l["total"]):
        raise ValueError(l)
    if (l["veredito"] == "lean") != bool(pontos[4]) or not l["resultado"]:
        raise ValueError(l)
    equipes[l["id"].split("-")[0]] += sum(pontos)
    resultados[l["veredito"]] += 1
print("Equipes", sorted(equipes.items()))
print("Hipóteses", sorted(resultados.items()))
