#!/bin/sh
# Contabilidade sintética em bits. Nenhum tamanho representa a RAM do shell.
set -eu

falha() {
    printf 'Falha no caso %s: %s\n' "$casos" "$1" >&2
    exit 1
}

maximo() {
    maior=$1
    shift
    for tamanho do
        if [ "$tamanho" -gt "$maior" ]; then maior=$tamanho; fi
    done
}

base=1
casos=0
excesso_soma=0
falta_suspensa=0
excesso_maximos=0
while [ "$casos" -lt 729 ]; do
    # Seis dígitos ternários independentes.
    f=$((casos % 3))
    o=$((casos / 3 % 3))
    i1=$((casos / 9 % 3))
    u1=$((casos / 27 % 3))
    i2=$((casos / 81 % 3))
    u2=$((casos / 243 % 3))

    # Via 1. Registra o saldo depois de cada reserva e liberação.
    vivos=$base
    pico=$base
    for delta in "$f" "$((-f))" "$o" \
        "$i1" "$u1" "$((-u1))" "$((-i1))" \
        "$i2" "$u2" "$((-u2))" "$((-i2))" "$((-o))"
    do
        vivos=$((vivos + delta))
        [ "$vivos" -ge "$base" ] || falha 'saldo negativo'
        if [ "$vivos" -gt "$pico" ]; then pico=$vivos; fi
    done
    [ "$vivos" -eq "$base" ] || falha 'saldo final'

    # Via 2. Compara as três ocupações máximas de fase.
    maximo "$f" "$((o + i1 + u1))" "$((o + i2 + u2))"
    [ "$pico" -eq "$((base + maior))" ] || falha 'pico por fase'

    soma=$((base + f + o + i1 + u1 + i2 + u2))
    maximo "$f" "$o" "$((i1 + u1))" "$((i2 + u2))"
    sem_suspensa=$((base + maior))
    maximo "$i1" "$i2"
    imax=$maior
    maximo "$u1" "$u2"
    umax=$maior
    maximo "$f" "$((o + imax + umax))"
    separados=$((base + maior))

    [ "$sem_suspensa" -le "$pico" ] || falha 'omissão da chamada suspensa'
    [ "$pico" -le "$separados" ] || falha 'soma dos máximos'
    [ "$separados" -le "$soma" ] || falha 'soma das reservas'
    if [ "$soma" -gt "$pico" ]; then excesso_soma=$((excesso_soma + 1)); fi
    if [ "$sem_suspensa" -lt "$pico" ]; then falta_suspensa=$((falta_suspensa + 1)); fi
    if [ "$separados" -gt "$pico" ]; then excesso_maximos=$((excesso_maximos + 1)); fi
    casos=$((casos + 1))
done

[ "$excesso_soma" -eq 676 ] || falha 'previsão da soma'
[ "$falta_suspensa" -eq 472 ] || falha 'previsão do estado suspenso'
[ "$excesso_maximos" -eq 160 ] || falha 'previsão dos máximos'
printf 'A4 | %d picos conferidos | soma acima %d | sem estado suspenso abaixo %d | máximos separados acima %d\n' \
    "$casos" "$excesso_soma" "$falta_suspensa" "$excesso_maximos"
