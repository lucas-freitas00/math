"""Gera os dados públicos do teste 1 do artigo 10. Requer NumPy apenas nesta etapa."""
import numpy as np

rng = np.random.default_rng(20261216)
p = 10007


def linha(nome, minimo, tamanho):
    print(nome, *rng.integers(minimo, p, size=tamanho), sep=",")


print("t", 0, p-1, *rng.integers(1, p, size=5), sep=",")
for e in range(4):
    linha(f"W{e}", 1, 7)
print("inverso", pow(int(rng.integers(1, p)), -1, p), sep=",")
for e in range(4):
    for j in range(13):
        linha(f"H{e}_{j}", 0, 15)
