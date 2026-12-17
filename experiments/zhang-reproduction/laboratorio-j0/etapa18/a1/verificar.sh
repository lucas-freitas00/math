#!/bin/sh
# Somente recursos internos de sh. Cada vetor tem coeficientes em ordem crescente.
set -efu

conferir() {
    if [ "$1" != "$2" ]; then
        printf 'FALHA em %s. Obtido [%s], esperado [%s].\n' "$3" "$1" "$2" >&2
        exit 1
    fi
}

# Convolução inteira. Cada linha fecha um coeficiente e deixa os demais
# para a soma com a linha seguinte. A ordem inicial do produto é a soma
# dos deslocamentos de índices informados nos próprios casos de teste.
multiplicar() {
    fator=$2
    prontos=''
    parciais=''
    for x in $1; do
        set -- $parciais
        linha=''
        for y in $fator; do
            linha="$linha $((${1:-0} + x * y))"
            if [ "$#" -gt 0 ]; then shift; fi
        done
        set -- $linha
        prontos="$prontos $1"
        shift
        parciais=$*
    done
    produto="${prontos# }${parciais:+ $parciais}"
}

# H=t, H1=1+t, U(B)=B²+2B+3. B=t^(-1)+1 tem ordem -1.
# Calcula H²U(B) = H1² + 2 H H1 + 3 H².
h='0 1'
h1='1 1'
multiplicar "$h1" "$h1"
set -- $produto
p0=$1 p1=$2 p2=$3
multiplicar "$h" "$h1"
set -- $produto
p0=$((p0+2*$1)) p1=$((p1+2*$2)) p2=$((p2+2*$3))
multiplicar "$h" "$h"
set -- $produto
j="$((p0+3*$1)) $((p1+3*$2)) $((p2+3*$3))"
conferir "$j" '1 4 6' 'homogeneização com H(0)=0'

# S começa em t^(-2) e termina em t^3. O cálculo direto guarda graus 0,1,2.
multiplicar "$j" '1 2 3 4 5 6'
set -- $produto
direto="$3 $4 $5"
conferir "$direto" '17 28 39' 'produto de Laurent'
# K0=2, M=3. O vetor de t³ S é reduzido módulo t^6 antes do produto.
multiplicar "$j" '0 1 2 3 4 5'
set -- $produto
conferir "$4 $5 $6" "$direto" 'leitura após deslocamento'
printf 'OK  H=t, graus 0 a 2 por duas vias [%s]\n' "$direto"

# L=1+t, Q=-1, J=2 em (14.1). O inverso é truncado no grau 5.
inverso='1 -1 1 -1 1 -1'
multiplicar '1 1' "$inverso"
conferir "$produto" '1 0 0 0 0 0 -1' 'produto 1-t^6'
no=0
for a in $produto; do no=$((no+a)); done
conferir "$no" '0' 'produto dos representantes em t=1'
multiplicar "$produto" "$inverso"
set -- $produto
conferir "$1 $2 $3 $4 $5 $6" "$inverso" 'potência deslocada'
printf 'OK  (14.1) módulo t^6. O produto dos representantes vale 0 em t=1.\n'

# Em Q × Q, L=(1,t) tem coeficiente inicial não nulo, mas não invertível.
# A constante (0,1) anula L(0), embora não anule a série.
multiplicar '0' '1'
primeiro=$produto
multiplicar '1' '0 1'
set -- $produto
conferir "$primeiro $1" '0 0' 'anulador do coeficiente inicial'
conferir "$2" '1' 'termo positivo no segundo ramo'
printf 'OK  Em (1,t), só o primeiro ramo admite inversão em séries de potências.\n'

# t^3 S é t^6. Com J=t^(-1), a leitura no grau 5 usa o grau 6.
multiplicar '1' '0 0 0 0 0 0 1'
set -- $produto
retido="$1 $2 $3 $4 $5 $6"
com_polo=$7
conferir "$retido" '0 0 0 0 0 0' 'termo descartado'
conferir "$com_polo" '1' 'coeficiente trazido pelo polo'
multiplicar '1' "$retido 0"
set -- $produto
conferir "$7" '0' 'perda após truncamento indevido'
printf 'OK  Com polo externo, o coeficiente exato é %s e o truncado é %s.\n' "$com_polo" "$7"

# H=t, módulo t³. R e R+t² têm produtos por H iguais nesse quociente.
multiplicar '0 1' '1 0 1'
set -- $produto
conferir "$1 $2 $3" '0 1 0' 'produto de t por 1+t² módulo t³'
conferir "$4" '1' 'coeficiente perdido no cancelamento'
printf 'OK  Multiplicar por H=t apaga a diferença t² módulo t³.\n'
