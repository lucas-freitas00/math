#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
printf '%s  pre.md\n' 75aabe5ba6dc57612146b600fd0092e82551057910c6337e030e7a1b76c97207 | sha256sum -c -
python3 -IBS ensaio.py > "$tmp/saida"
diff -u esperado.txt "$tmp/saida"
cat "$tmp/saida"
