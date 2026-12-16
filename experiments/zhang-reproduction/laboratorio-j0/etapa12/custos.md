# Tempo, memória e custos de preparação

[Painel C++](painel.cpp) · [Auditoria em Python](custos.py) · [Produtos](registros/custos.csv) · [Resumo](registros/resumo.csv) · [CPU 2](registros/tempo-2.csv) · [CPU 5](registros/tempo-5.csv)

## Modelo medido

O teste isola um ramo sintético de interpolação em $\mathbb F_{10007}$, com $D(1)=1$. Usamos $K$ em 6, 32, 96 e 192, $M$ em 1, 13, 128 e 1024, $L=K+1$ e $N=2K+3$ nós não nulos. Cada coluna de $N$ valores sintéticos determina um único polinômio de grau menor que $N$. O painel de 13 saídas usa dimensões semelhantes às do artigo. O teste dos dados exatos dos autores está em [auditoria.py](auditoria.py).

A referência acumula os coeficientes das $M$ interpolações e usa os mesmos momentos da projeção escalar para extrair a resposta. Todas as rotas incluem alocação, preparação dos momentos, formação do polinômio dos nós, denominadores, inversões, geração das amostras, acumulação e leitura do resultado. Ficam fora do ensaio os custos de produzir dados em uma aplicação real, além do próprio interpolador.

A instrumentação conta produtos modulares, inclusive os usados nas inversões. Adições e o gerador determinístico de amostras entram no tempo. A coluna de bytes mede o tamanho solicitado pelo único vetor de trabalho em C++, com quatro bytes por elemento. Não inclui a pilha, o alocador, os buffers do sistema ou a memória total do processo.

| Rota | Produtos de acumulação e saída | Elementos no vetor completo |
|---|---:|---:|
| Tabela | $(N+1)LM$ | $5L+LM$ |
| Escalar | $N(L+M)$ | $5L+M$ |
| Escalar e origem | $N(L+1+2M)$ | $5L+2M$ |
| Escalar e derivada | $2N(L+M)$ | $6L+2M$ |

A preparação comum custa $NL+K(K+1)(K+2)/6$ produtos. A opção com derivada acrescenta $L^2$. Cada base custa $N-1+2I+2L$, sendo $I$ o número de produtos para a inversão por potência binária no código. [custos.py](custos.py) confere essas parcelas nas 64 configurações. O termo constante usa somente $W(0)L_i(0)$, pois $t(0)=0$.

Para $K\ge1$ o ponto de mudança em produtos é exato neste modelo. Com uma saída a versão escalar usa $K+2$ produtos extras. A partir de duas saídas já economiza produtos. Os lemas `uma_saida` e `varias_saidas` em [Adjunta.lean](Adjunta.lean) provam as duas identidades. O limite não prediz o tempo de cada processador.

## Resultados locais

GCC 14.2, `-O3`, C++20, AMD EPYC 9V45, Linux x86-64. Conferimos cada saída com OpenMP e uma referência que calcula também os controles. As medições usam uma thread, afinidade nas CPUs lógicas 2 e 5, aquecimento e 12 rodadas por configuração. A ordem é balanceada. Em cada rodada, medimos um lote de repetições e dividimos pelo número de chamadas. A economia é a mediana de $100(1-t_{\rm rota}/t_{\rm tabela})$ pareada por rodada. O resumo inclui quartis e número de vitórias.

| $K$ | $M$ | Produtos, tabela → escalar | Bytes, tabela → escalar | Economia CPU 2 | Economia CPU 5 |
|---:|---:|---:|---:|---:|---:|
| 6 | 1 | 1.293 → 1.301 | 168 → 144 | −0,61% | +2,19% |
| 6 | 13 | 2.637 → 1.481 | 504 → 192 | 40,54% | 41,65% |
| 32 | 128 | 306.951 → 30.506 | 17.556 → 1.172 | 85,84% | 85,74% |
| 192 | 1 | 1.661.963 → 1.662.157 | 4.632 → 3.864 | 0,86% | 0,32% |
| 192 | 1.024 | 78.268.295 → 2.058.058 | 794.388 → 7.956 | 96,26% | 96,31% |

No maior lote, a mediana na CPU 2 caiu de 77,92 ms para 2,93 ms. Guardar o termo constante usou 12.052 bytes e 3,30 ms. Guardar a derivada usou 12.824 bytes e 3,33 ms. As duas rotas acrescentam um diagnóstico parcial. O painel não cronometra o certificado completo de sete condições. Esses números não medem uma mudança no tempo de execução de Zhang ou do Bitcoin.

## Divergência entre o texto e o teste dos autores

A seção 2 do [artigo 10](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/main.tex#L163-L169) usa $J_*=a(B-1)^2/4$. A [observação ao final do texto](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/main.tex#L480-L487) distingue os parâmetros do artigo 9 dos ótimos de sua tabela. Comparamos aqui os mesmos pares do teorema e do teste 1.

| $n$ | $a$ | Texto | $\log_2 a+2n/a-2$ | Valor retornado pelo teste 1 |
|---:|---:|---:|---:|---:|
| 256 | 10 | 52,5 | 52,521928 | 54,521928 |
| 2.048 | 26 | 160,2 | 160,238901 | 162,238901 |
| 16.384 | 72 | 459,3 | 459,281036 | 461,281036 |

Os três valores impressos no artigo são compatíveis com a aproximação contínua $\log_2 B=n/a$ e $B-1\approx B$. O [teste 1](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/verify_paper_10.py#L144-L155) soma 1 a essa aproximação de $\log_2 B$. Isso acrescenta 2 a $\log_2 J_*$, ou um fator quatro no valor modelado. A variável retorna ao chamador. O teste exige uma separação de 10 bits entre seus logaritmos de $K$ e $J_*$, sem conferir igualdade com os números do artigo.

A diferença é de convenção numérica. Os dados não estabelecem qual aproximação os autores pretendiam usar. Recomendamos explicitar a escolha de $B$ e verificar os três valores de referência. A comparação não refuta a identidade linear. Uma separação de 10 bits, por si só, também não demonstra a razão inferior a $10^{-4}$ para todo $n\ge64$. Não certificamos essa cota uniforme.
