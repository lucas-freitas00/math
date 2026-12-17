#!/bin/sh
# Ensaio adicional de nove threads. A saída padrão contém somente o CSV.
set -eu
cd "$(dirname "$0")/a5"
OMP_NUM_THREADS=9 sh verificar.sh medir
