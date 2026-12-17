#!/bin/sh
set -eu
export LC_ALL=C
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-2}
dir=$(mktemp -d ./.a5.XXXXXXXX)
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' HUP INT TERM
"${CXX:-c++}" -std=c++20 -O3 -fopenmp -Wall -Wextra -Werror -pedantic painel.cpp -o "$dir/painel"
case "${1:-verificar}" in
    verificar)
        sha256sum -c fontes.sha256
        python3 -IBS historico.py > "$dir/limites.csv"
        cmp limites.csv "$dir/limites.csv"
        python3 -IBS conferir.py verificar "$dir/painel" > "$dir/referencia.csv"
        cmp referencia.csv "$dir/referencia.csv"
        python3 -IBS conferir.py resumo medicao.csv > "$dir/resumo.txt"
        cmp resumo.txt "$dir/resumo.txt"
        cat "$dir/resumo.txt"
        ;;
    medir)
        python3 -IBS conferir.py medir "$dir/painel"
        ;;
    *) exit 2 ;;
esac
