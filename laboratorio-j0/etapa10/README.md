# Décima rodada · Cadeias de adição e projeção compartilhada

**16 de dezembro de 2026** · [Cadeias](otimas.md) · [Custos por tipo de multiplicação](metodos.md) · [Duas saídas](projecao.md) · [Aplicação ao BIP 340](bitcoin.md) · [Escala assintótica](escala.md) · [Dados](registros/)

Encontramos duas maneiras de reduzir trabalho repetido. Para calcular uma potência compartilhada entre dois ramos, a projeção antecipada permite calcular a base somente quatro vezes, em vez de oito. Entre as 87 potências pequenas examinadas, uma busca exaustiva encontrou cadeias que minimizam tanto o número de passos quanto os produtos entre operandos distintos.

No maior caso medido, a combinação de cadeia compacta, quadraturas simétricas e projeção antecipada reduziu o total de produtos em **45,2%** frente à cadeia binária avaliada em oito ramos. Essa comparação usa séries truncadas em grau 320. Ela mede uma rotina matemática isolada em curvas sintéticas.

## Resultados

| Observação | Resultado |
|---|---:|
| Potências verificadas independentemente | 87 |
| Potências com cadeia mais curta que a binária | 26 |
| Cadeias e variantes comparadas | 45 graus, 20 combinações por grau |
| Avaliações instrumentadas no painel completo | 90.720 |
| Demonstrações verificadas em Lean | 28 |
| Vetores públicos BIP 340 conferidos para reconstrução de pontos | 19 |

Para $s=63$, a cadeia mais curta usa oito passos, contra dez na binária. Para $s=79$, duas cadeias de nove passos têm custos diferentes quando quadrar uma série é mais barato do que multiplicar séries distintas. Com quadratura simétrica, o custo cai de 413.609 para 310.569 produtos de coeficientes por potência. A busca inversa confirma todos os mínimos para $1\le s\le87$.

A projeção é linear, então calcular a potência antes da projeção e distribuí-la aos pares de ramos reduz pela metade as avaliações dessa potência. O Lean verifica as identidades para os momentos projetados. O C++ reconstruiu os dois polinômios e comparou todos os coeficientes entre métodos nos 224 trios sintéticos.

## Aplicação ao software usado pelo Bitcoin

A biblioteca `libsecp256k1` já usa uma cadeia de adição em blocos para calcular a raiz ao reconstruir um ponto a partir de uma abscissa pública BIP 340. A cadeia existente alcança o mínimo de quadraturas e multiplicações gerais **na família específica de blocos examinada**. As três implementações matemáticas concordaram nos dados públicos válidos. Não medimos a biblioteca de produção, e este trabalho não demonstra quebra de chaves ou impacto na segurança.

## Reprodução

Na pasta `laboratorio-j0`, use Python 3.12, C++20/OpenMP, e Lean 4.30.0-rc2.

```sh
make -j2 etapa10 OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0 make etapa10-sanitizar OMP_NUM_THREADS=8
```

Os dados brutos incluem duas séries cronometradas, cada uma com uma e nove threads. `make etapa10-medir` grava novas medições separadamente. Os detalhes de custo, hipóteses, limites e scripts estão nas notas acima.
