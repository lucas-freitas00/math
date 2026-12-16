# Etapa 13 · Quanto da economia local chega ao custo total?

**A projeção escalar, isoladamente, mantém a cota de tempo publicada por Zhang em $L_q[1/2,\sqrt{12}]$.** Mesmo ao atribuir custo zero a todo o trabalho externo aos nós, a parcela dos nós conserva a mesma constante na análise da v1. Essa conclusão diz respeito ao limite superior analisado. O tempo de uma implementação completa continua em aberto.

[Análise matemática e fontes](analise.md) · [Provas em Lean](Custos.lean) · [Contagens](registros/custos.csv) · [Tempos](registros/tempos.csv) · [Escalas](registros/escala.csv) · [Controles](registros/grupos.txt)

## O que medimos

A [etapa 12](../etapa12/custos.md) entregava valores sintéticos baratos ao interpolador. Aqui cada coluna é um polinômio de grau $N-1$ e cada uma das $N$ amostras é produzida por Horner. Assim podemos medir o custo de obter a entrada, preparar os pesos e devolver os resultados. A produção por Horner é uma escolha experimental. Os nós do artigo têm outro cálculo.

Para $K=192$, $N=387$ e $M=1.024$ saídas, o maior lote cronometrado, a contagem ficou assim.

| Unidade | Tabela | Projeção escalar | Economia |
|---|---:|---:|---:|
| Produtos da preparação, bases e saída | 78.268.295 | 2.058.058 | 97,37% |
| Produtos para gerar as amostras | 152.967.168 | 152.967.168 | 0% |
| Todos os produtos | 231.235.463 | 155.025.226 | **32,96%** |
| Vetor de trabalho | 794.388 B | 7.956 B | 99,00% |
| Tempo mediano na CPU 2 | 615,19 ms | 525,15 ms | 14,31% |
| Tempo mediano na CPU 5 | 603,07 ms | 526,60 ms | 12,83% |

Cada economia de tempo é a mediana das dez diferenças relativas pareadas. As medianas de cada rota são calculadas em separado. A projeção foi mais rápida nos 20 pares desse lote. Com uma só saída, $K=128$ e $N=259$, os sinais divergiram entre as CPUs (+0,57% e −1,94%). Os 96,3% da etapa 12 se referem a outro ensaio. Os vetores têm quatro bytes por elemento. As medidas de memória excluem pilha, alocador, buffers de validação e demais despesas do processo.

## Três conclusões verificáveis

1. **A quantidade de saídas compatíveis faz diferença.** A v1 devolve uma resposta por chamada. A variante do artigo 10 reúne várias saídas sob condições comuns. Encontramos contraexemplos quando cortes ou pesos diferentes são tratados como iguais. Em 1.872 casos pequenos, a projeção com a divisão na ordem correta concordou com a recuperação dos coeficientes.
2. **O ganho relativo pode tender a zero.** Se a preparação cúbica é paga em cada lote e $(N+1)M=o(K^2)$, a razão entre os produtos das duas rotas tende a um. Com os limites dimensionais da v1, até o lote de todas as esferas de um centro satisfaz essa condição assintótica. A economia absoluta de memória do vetor continua igual a $KM$ elementos.
3. **Há um limite condicionado ao gerador.** Com Horner denso e $N\ge 2K+2$, a economia de produtos é estritamente menor que um terço. Em $K=8$ e $M=4.096$, trocar 18 nós por 17 mudou a economia de 32,04% para 33,37%. Isso mostra por que a hipótese importa. O limite vale para produtos neste ensaio e não impõe um teto ao tempo de CPU.

## Verificação independente

O [painel C++20](painel.cpp) calcula em $\mathbb F_{10007}$ as duas rotas com $W(S)=(1-S)^{-2}$ e $t(S)=S W(S)$. A conferência em [Python](conferir.py) ignora a interpolação e usa a identidade

$$
\mu_j=\sum_{i=j}^K [S^i]\,S^j(1-S)^{-2j-2}
=\binom{K+j+2}{2j+2}.
$$

O resultado de cada coluna vem diretamente de seus primeiros $K+1$ coeficientes e desses momentos. Os coeficientes acima do corte também participam das amostras. A fórmula binomial serve como referência independente, fora do cronômetro.

- Em [66 configurações](registros/resumo.txt), as **15.012 saídas por rota** coincidiram uma a uma com a referência. A comparação usa todos os valores individuais.
- Houve 48 reduções de produtos, seis empates e 12 aumentos. Os 44 casos com $N\ge 2K+2$ ficaram abaixo de um terço. Em 11 dos 22 casos fora dessa condição a economia atingiu ou ultrapassou um terço.
- As [11 declarações verificadas em Lean](registros/lean.txt) cobrem identidades de custo, o limite condicional, um contraexemplo, a margem assintótica sob hipóteses explícitas e o mínimo da expressão da v1. A derivação das hipóteses a partir do artigo é matemática. O código C++ e o artigo completo ficam fora da prova formal.

## Reprodução

No diretório [laboratorio-j0](../), com Python 3.12, GNU Make, GCC 14 com C++20 e OpenMP e Lean 4.30.0-rc2, execute

```sh
make -j4 etapa13 etapa13-sanitizar
```

O alvo regenera os dados, valida os tempos arquivados, confere a saída de Lean e compara os resultados da compilação normal com AddressSanitizer e UndefinedBehaviorSanitizer. O CSV integral com todas as saídas fica em `.build/etapa13/bruto.csv`. As tabelas publicadas são compactas. Para medir novamente em duas CPUs lógicas disponíveis, execute

```sh
make etapa13-medir CPU_A=2 CPU_B=5
```

Usamos AMD EPYC 9V45, Linux x86-64, GCC 14.2 com `-O3`, nove threads para a verificação e uma para os tempos. Com `taskset`, cada série usa uma CPU por vez. Há aquecimento e dez pares por configuração, alternando a ordem das rotas. O tempo inclui alocação, geração dos coeficientes, avaliação, preparação, acumulação, resumo numérico e liberação. A instrumentação de produtos fica desativada. [CPU 2](registros/tempo-2.csv) e [CPU 5](registros/tempo-5.csv) preservam as rodadas originais. Novas medições vão para `.build/etapa13/medicoes`.

**Alcance.** Estudamos polinômios pequenos e uma cota publicada. Não executamos o método completo de Zhang. Os resultados não estabelecem alteração na segurança da secp256k1.
