#!/usr/bin/env bash
# Execute a partir do laboratório. Cada compilação usa uma cópia das fontes verificadas.
set -euo pipefail
export LC_ALL=C
origem=$(realpath "$1")
destino=$(realpath -m "$2")
modo=$3
base=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$destino"
tmp=$(mktemp -d "$destino/compilacao.XXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
u=$tmp/upstream
mkdir -p "$u/src"
while IFS=$'\t' read -r sha arquivo; do
    case "$arquivo" in src/precomputed_ecmult.c|src/precomputed_ecmult_gen.c) continue;; esac
    install -Dm644 "$origem/$arquivo" "$u/$arquivo"
    if [[ $(git hash-object --no-filters "$u/$arquivo") != "$sha" ]]; then
        echo "Fonte divergente em $arquivo" >&2
        exit 1
    fi
done < "$base/fontes.tsv"
flags=(-std=gnu99 -I"$u" -I"$u/src" -I"$u/include" -I"$tmp")
for gerador in ecmult ecmult_gen; do
    gcc -O2 "${flags[@]}" "$u/src/precompute_$gerador.c" -o "$tmp/$gerador"
    (cd "$u" && "$tmp/$gerador")
done
while IFS=$'\t' read -r sha arquivo; do
    [[ $(git hash-object --no-filters "$u/$arquivo") == "$sha" ]] || exit 1
done < "$base/fontes.tsv"
python3 -IBS "$base/cadeias.py" "$tmp"
cmp "$base/registros/cadeias.csv" "$tmp/cadeias.csv"
flags+=(-DENABLE_MODULE_EXTRAKEYS -DENABLE_MODULE_SCHNORRSIG)
for a in ecmult ecmult_gen; do
    gcc -O3 "${flags[@]}" -c "$u/src/precomputed_$a.c" -o "$tmp/$a.o"
done
tabelas=("$tmp/ecmult.o" "$tmp/ecmult_gen.o")
if [[ $modo == integrar ]]; then
    python3 -IBS "$base/integrar.py" "$tmp" "$destino"
    exit 0
fi
if [[ $modo == sanitizar ]]; then
    gcc -O1 -g -DVERIFY -fno-omit-frame-pointer -fno-pie -no-pie \
        -fsanitize=address,undefined -fno-sanitize-recover=all "${flags[@]}" \
        "$base/painel.c" "$base/campo.c" "${tabelas[@]}" -o "$tmp/san"
    ASAN_OPTIONS=detect_leaks=0 "$tmp/san" > "$destino/san.txt"
    cmp "$destino/san.txt" "$base/registros/conformidade.txt"
    echo "Conformidade com VERIFY, ASan e UBSan concluída."
    exit 0
fi
[[ $modo == medir ]] || exit 2
for opt in O3 O2; do
    gcc "-$opt" "${flags[@]}" -Wall -Wextra -Werror -c "$base/painel.c" -o "$tmp/painel.o"
    gcc "-$opt" "${flags[@]}" -fstack-usage -c "$base/campo.c" -o "$tmp/$opt.o"
    gcc "$tmp/painel.o" "$tmp/$opt.o" "${tabelas[@]}" -o "$tmp/painel-$opt"
    "$tmp/painel-$opt" > "$tmp/conformidade.txt"
    cmp "$tmp/conformidade.txt" "$base/registros/conformidade.txt"
done
gcc -O3 "${flags[@]}" "$u/src/bench_internal.c" "${tabelas[@]}" -o "$tmp/bench_internal"
gcc -O3 "${flags[@]}" "$u/src/bench.c" "$u/src/secp256k1.c" "${tabelas[@]}" -o "$tmp/bench"
if [[ -n "${CPU:-}" ]]; then taskset -pc "$CPU" $$; fi
{
    gcc --version | head -n 1
    uname -m
    grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs
    echo "cpu=${CPU:-livre}"
} > "$tmp/ambiente.txt"
echo 'compilacao,metodo,bytes,tipo' > "$tmp/pilha.csv"
for opt in O3 O2; do
    awk -v opt="$opt" -F '\t' '{
        n=split($1,a,":")
        if (a[n] ~ /^(secp256k1_fe_sqrt|controle|alt[1-4]|binaria)$/) {
            sub(/^secp256k1_fe_sqrt$/,"oficial",a[n])
            print opt "," a[n] "," $2 "," $3
        }
    }' "$tmp/$opt.su" | sort >> "$tmp/pilha.csv"
done
echo 'compilacao,serie,rodada,posicao,metodo,chamadas,total_ns' > "$tmp/tempos.csv"
for ensaio in O3-A O2-A O2-B O3-B; do
    opt=${ensaio%-*}
    serie=${ensaio#*-}
    "$tmp/painel-$opt" --medir > "$tmp/bruto.txt"
    sed '/^rodada,/,$d' "$tmp/bruto.txt" | cmp - "$tmp/conformidade.txt"
    sed -n '/^rodada,/,$p' "$tmp/bruto.txt" | tail -n +2 | \
        sed "s/^/$opt,$serie,/" >> "$tmp/tempos.csv"
    echo "Painel $ensaio concluído."
done
echo 'serie,metodo,min_us,media_us,max_us' > "$tmp/oficiais.csv"
for s in {1..7}; do
    {
        SECP256K1_BENCH_ITERS=12000 "$tmp/bench_internal" mul sqr sqrt
        SECP256K1_BENCH_ITERS=1000 "$tmp/bench" schnorrsig_verify
    } | awk -v s="$s" -F, '/^(field_(mul|sqr|sqrt)|schnorrsig_verify) / {
         gsub(/[[:space:]]/,""); print s "," $0
    }' >> "$tmp/oficiais.csv"
done
for f in ambiente.txt conformidade.txt tempos.csv pilha.csv oficiais.csv; do
    cp "$tmp/$f" "$destino/$f"
done
