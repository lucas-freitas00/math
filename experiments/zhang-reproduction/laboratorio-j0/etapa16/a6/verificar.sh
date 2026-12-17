#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
tmp=$(mktemp -d ./confere.XXXXXXXX)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
lean --version | grep -q '^Lean (version 4\.30\.0-rc2,'
sha256sum --check --status registros/sha256.txt
lean -j2 -DwarningAsError=true Fronteira.lean > "$tmp/lean.txt" 2>&1 || {
    cat "$tmp/lean.txt" >&2
    exit 1
}
cmp registros/lean.txt "$tmp/lean.txt"
awk '$1 == "theorem" {print "A6." $2}' Fronteira.lean > "$tmp/nomes"
cut -d "'" -f 2 "$tmp/lean.txt" > "$tmp/saida"
cmp "$tmp/nomes" "$tmp/saida"
test "$(wc -l < "$tmp/nomes")" -eq 44
printf '%s\n' 'A6 OK. 44 teoremas conferidos, incluindo três controles negativos.'
