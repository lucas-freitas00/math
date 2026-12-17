#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")"
export LC_ALL=C
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT HUP TERM
ELAN_TOOLCHAIN=$(cat ../lean/lean-toolchain)
export ELAN_TOOLCHAIN
if ! lean --version | grep -q '^Lean (version 4\.30\.0-rc2,'; then
    echo "Use $ELAN_TOOLCHAIN" >&2
    exit 1
fi
for i in a1 a2 a3 a4 a5 a6; do
    (cd "$i" && sh verificar.sh) > "$tmp/$i.txt"
    if test "$i" = a6; then
        tail -n +2 "registros/$i.txt" > "$tmp/esperado"
        tail -n +2 "$tmp/$i.txt" > "$tmp/obtido"
        cmp "$tmp/esperado" "$tmp/obtido"
    else
        cmp "registros/$i.txt" "$tmp/$i.txt"
    fi
    echo "$i conferido"
done
lean -j2 -DwarningAsError=true Perfil.lean > "$tmp/perfil.txt"
cmp registros/perfil.txt "$tmp/perfil.txt"
test "$(grep -c 'axioms' "$tmp/perfil.txt")" -eq 11
if grep -Eq 'sorryAx|ofReduceBool|implementedBy' "$tmp/perfil.txt"; then
    exit 1
fi
"${CXX:-g++}" -std=c++20 -O3 -Wall -Wextra -Wpedantic -Werror -fopenmp mascaras.cpp -o "$tmp/mascaras"
OMP_NUM_THREADS=1 "$tmp/mascaras" > "$tmp/serial.csv"
OMP_NUM_THREADS=${OMP_NUM_THREADS:-9} "$tmp/mascaras" > "$tmp/mascaras.csv"
cmp "$tmp/serial.csv" "$tmp/mascaras.csv"
cmp registros/mascaras.csv "$tmp/mascaras.csv"
python3 -IBS conferencia.py "$tmp/custos.csv" "$tmp/mascaras.csv" > "$tmp/conferencia.txt"
cmp registros/custos.csv "$tmp/custos.csv"
cmp registros/conferencia.txt "$tmp/conferencia.txt"
cat "$tmp/conferencia.txt"
echo 'Etapa 18 conferida.'
