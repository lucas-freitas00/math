#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")"

if ! command -v lean >/dev/null 2>&1; then
    printf '%s\n' 'Lean 4 com Std é necessário no PATH.' >&2
    exit 127
fi
lean --version
if ! saida=$(lean -DwarningAsError=true Recursos.lean 2>&1); then
    printf '%s\n' "$saida" >&2
    exit 1
fi
printf '%s\n' "$saida"

for nome in metaTempo igualdadeTempo exigeMargemLocal limiteIntocado acimaDez \
            fronteira fronteiraDez metaPico metaPicoComBase somaSemPico picoSemSoma \
            reducaoLocalPicoInalterado; do
    if ! printf '%s\n' "$saida" | grep -Fqx "'Recursos.$nome' does not depend on any axioms"; then
        printf 'Auditoria de axiomas falhou para Recursos.%s\n' "$nome" >&2
        exit 1
    fi
done
