#!/bin/sh
set -eu
cd "$(dirname "$0")"
temporario=$(mktemp -d ./.verificar-a4.XXXXXXXX)
trap 'rm -rf -- "$temporario"' EXIT
trap 'exit 1' HUP INT TERM

printf '%s  pre.md\n' c4917521d4024f6562dce8163d2594d1239f38d35304670c7009ea66e621d35a |
    sha256sum --check --status
python3 -IBS conferir.py > "$temporario/controles.txt"
lean -j2 -DwarningAsError=true Seletor.lean > "$temporario/lean.txt"
cmp registros/controles.txt "$temporario/controles.txt"
cmp registros/lean.txt "$temporario/lean.txt"
printf '%s\n' 'A4 passou nos controles C, E e R.'
