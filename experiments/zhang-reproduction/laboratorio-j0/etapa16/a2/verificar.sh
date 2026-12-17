#!/bin/sh
set -eu
cd "$(dirname "$0")"
printf '%s  pre.md\n' a2f830b7ae606260279b36e45c5c590b8460a55c1aa2e7827d1d05aadeba04f8 | sha256sum -c -
saida=$(mktemp ./.a2.XXXXXXXX)
trap 'rm -f "$saida"' 0
trap 'exit 1' HUP INT TERM
python3 -IBS ensaio.py > "$saida"
diff -u referencia.txt "$saida"
cat "$saida"
