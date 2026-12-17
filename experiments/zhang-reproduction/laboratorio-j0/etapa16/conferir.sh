#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
export OMP_NUM_THREADS=2
export ELAN_TOOLCHAIN=$(cat ../lean/lean-toolchain)
lean --version | grep -q '^Lean (version 4\.30\.0-rc2,'
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
sha256sum -c registros/pre.sha256
sha256sum -c registros/tempos.sha256
for nome in a1 a2 a3 a4 a5 a6; do
    (cd "$nome" && sh verificar.sh)
done
lean -j2 -DwarningAsError=true Limite.lean > "$tmp/limite.txt"
cmp registros/limite.txt "$tmp/limite.txt"
for arq in "$tmp/limite.txt" a4/registros/lean.txt a6/registros/lean.txt; do
    test -s "$arq"
    if grep -Ev "^'.+' (depends on axioms: \\[(propext|Quot.sound|Classical.choice)(, (propext|Quot.sound|Classical.choice))*\\]|does not depend on any axioms)$" "$arq"; then exit 1; fi
done
for ensaio in contraste cruzamentos placar; do
    python3 -IBS "$ensaio.py" > "$tmp/$ensaio.txt"
    cmp "registros/$ensaio.txt" "$tmp/$ensaio.txt"
    cat "$tmp/$ensaio.txt"
done
python3 -IBS a5/conferir.py resumo registros/medicao9.csv > "$tmp/resumo9.txt"
python3 -IBS a5/conferir.py resumo registros/replica2.csv > "$tmp/replica2.txt"
cmp registros/resumo9.txt "$tmp/resumo9.txt"
cmp registros/replica2.txt "$tmp/replica2.txt"
printf '%s\n' 'Etapa 16 conferida. O controle com assinaturas exige make etapa16-bitcoin.'
