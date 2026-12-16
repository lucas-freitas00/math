"""Reserva fixa para 2²⁶ ≤ p < 2³⁰, sem consultar os registros do censo anterior."""
import csv
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


def reserva():
    # Uma instância privada do censo, com o crivo recalculado para o novo teto.
    caminho = Path(__file__).resolve().with_name("perfis.py")
    spec = spec_from_file_location("perfis_reserva", caminho)
    if spec is None or spec.loader is None:
        raise ImportError(caminho)
    censo = module_from_spec(spec)
    spec.loader.exec_module(censo)
    censo.MINIMO = 2**26
    censo.MAXIMO = 2**30 - 1
    censo.PRIMOS = tuple(censo.divisores())

    # As duas ordens individuais são os únicos filtros adicionais. As ordens
    # dos produtos e o resíduo módulo 9 ficam disponíveis para comparação.
    for p, n, r, k, m, produto in censo.perfis():
        if k == 32*r and m == 3*r:
            quociente = p * pow(2, -1, n) % n
            ordem = censo.ordem(quociente, n, tuple(censo.fatores(n-1)))
            yield p, n, r, k, m, produto, ordem, (p+n) % 9


if __name__ == "__main__":
    saida = csv.writer(sys.stdout, lineterminator="\n")
    saida.writerow(("p", "n", "r", "ord_p", "ord_2", "ord_2p", "ord_p_div_2", "soma_mod9"))
    saida.writerows(sorted(reserva()))
