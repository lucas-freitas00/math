#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d ./.verificar-a3.XXXXXXXX)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
python3 -IBS - <<'PY'
from hashlib import sha256
from pathlib import Path

esperado = "70fcf4d3b3c3eb7ea7c7cf53967f6947e016719c2e8109a80dcf1166c7fff176"
if sha256(Path("pre.md").read_bytes()).hexdigest() != esperado:
    raise SystemExit("O pré-registro mudou.")
PY
python3 -IBS conferir.py > "$tmp/obtido.txt"
diff -u referencia.txt "$tmp/obtido.txt"
cat "$tmp/obtido.txt"
