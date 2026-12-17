#!/bin/sh
set -eu
ulimit -c 0
export LC_ALL=C
base=$(cd "$(dirname "$0")" && pwd)
lib=$(realpath "$1")
fontes=$(realpath "$2")
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
# Fontes de Core, da biblioteca e das especificações, fixadas na etapa anterior.
python3 -IBS "$base/../../etapa15/conferir.py" "$fontes" > "$tmp/origens"
cmp "$base/../../etapa15/registros/fontes.txt" "$tmp/origens"
mkdir "$tmp/u"
while read -r hash p; do
    install -Dm644 "$lib/$p" "$tmp/u/$p"
    test "$(git hash-object --no-filters "$tmp/u/$p")" = "$hash"
done < "$base/../../etapa11/fontes.tsv"
cd "$tmp/u"
gcc -O2 -std=gnu11 -Iinclude -Wall -Wextra -Werror -c "$base/conformidade.c" -o "$tmp/teste.o"
gcc -O2 -std=gnu11 -DENABLE_MODULE_EXTRAKEYS -DENABLE_MODULE_SCHNORRSIG \
    -I. -Iinclude -Isrc src/secp256k1.c src/precomputed_ecmult.c src/precomputed_ecmult_gen.c \
    "$tmp/teste.o" -o "$tmp/teste"
python3 -IBS "$base/conferir.py" "$tmp/teste" "$fontes/bitcoin/bips/bip-0340/reference.py" > "$tmp/saidas"
cat "$tmp/saidas"
cmp "$base/registros.txt" "$tmp/saidas"
