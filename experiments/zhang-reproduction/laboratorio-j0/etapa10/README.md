# Décima rodada · Cadeias de adição e projeção compartilhada

**16 de dezembro de 2026** · [Cadeias](otimas.md) · [Custos por tipo de multiplicação](metodos.md) · [Duas saídas](projecao.md) · [Aplicação ao BIP 340](bitcoin.md) · [Escala assintótica](escala.md) · [Dados](registros/)

Encontramos duas maneiras de reduzir trabalho repetido. Para calcular uma potência compartilhada entre dois ramos, a projeção antecipada permite calcular a base somente quatro vezes, em vez de oito. Entre as 87 potências pequenas examinadas, uma busca exaustiva encontrou cadeias que minimizam tanto o número de passos quanto os produtos entre operandos distintos.

Para $r=32$ e grau 320, a variante compacta com reaproveitamento, quadraturas simétricas, preparação compartilhada e projeção antecipada reduziu o total de multiplicações em **48,18%** frente à cadeia binária avaliada em oito ramos. Nos 224 trios, foram 947.542.432 multiplicações contra 1.828.499.488. No maior grau medido, 352, a redução foi de **50,42%**. Esses percentuais comparam a contagem de produtos de uma rotina em curvas sintéticas. Veja as linhas de `binaria,oito` e `compacta,projecao` no [painel](registros/operacoes.csv).

## Resultados

| Observação | Resultado |
|---|---:|
| Potências verificadas independentemente | 87 |
| Potências com cadeia mais curta que a binária | 26 |
| Cadeias e variantes comparadas | 45 pares $(r,f)$ e 20 combinações por par |
| Avaliações instrumentadas no painel completo | 201.600 (45 × 20 × 224) |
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
