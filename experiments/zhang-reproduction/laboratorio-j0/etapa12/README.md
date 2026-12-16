# Etapa 12 · O que uma projeção escalar consegue verificar

**A projeção do artigo 10 reproduziu as 13 saídas esperadas. Encontramos quatro casos em que dois polinômios diferentes passam por três controles ao mesmo tempo.** Para o produto específico da etapa 6, isolamos um fator de grau até seis e verificamos em Lean um teste determinístico para esse fator. Os contraexemplos delimitam o que se pode concluir de uma comparação no ponto final. A fórmula escalar dos autores permanece válida nos ensaios.

[Prova e exemplos](certificado.md) · [Medições](custos.md) · [Limites de interpolação e hipóteses descartadas](limites.md) · [Registros](registros/) · [Fontes e SHA-256](fontes.txt)

## O que mudou

| Pergunta | Resultado | Alcance |
|---|---|---|
| A projeção transposta conserva o valor final? | 13 de 13 saídas do ensaio original e 160 de 160 expressões das quatro famílias da etapa 6 | Identidade linear e verificações finitas |
| O valor final detecta a projeção incorreta de um produto? | 0 de 32 erros detectados | A derivada em 1 ou o valor em 0 detectaram os 32 |
| Os três controles juntos são suficientes? | Quatro contraexemplos adicionais, um por corpo | Escolhidos por construção, sem estimativa de frequência |
| Há uma conferência exata para esse erro? | Seis valores de $Q$ e uma derivada determinam seus sete coeficientes | Grau até seis, com 1440 invertível |
| O padrão de falha no primeiro coeficiente livre é obrigatório? | Ocorreu em 56 exemplos. Em seis outros houve atraso de um ou dois graus | Compatível com a cota $12d$ examinada |
| A projeção economiza recursos? | No maior lote, 794.388 para 7.956 bytes de vetores e cerca de 96,3% menos tempo | Somente a etapa sintética de interpolação, com preparação incluída |

## Auditoria do artigo 10

Fixamos a revisão [ac9166a1 da Cypher Stack](https://github.com/cypherstack/ecdlp-golf/tree/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf). A auditoria cobre a seção 2 e o [teste 1 de projeção](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/verify_paper_10.py#L60-L155). Os teoremas de quadratura e os demais testes do artigo ficam fora desta etapa.

O [enunciado](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/main.tex#L118-L209) pede um único número para cada saída. A composição, a multiplicação pelos pesos fixos, o corte e a avaliação são lineares nos dados interpolados. Com $L_{im}$ igual ao coeficiente $m$ da base de Lagrange já normalizada, $y_i$ a amostra no nó e $\mu_m$ a resposta ao monômio $t^m$, temos

$$
\sum_{m=0}^{K}\mu_m\sum_i L_{im}y_i
=\sum_i y_i\sum_{m=0}^{K}\mu_mL_{im}.
$$

A expressão da direita dispensa manter um vetor de coeficientes por saída. Para calcular $\mu_m$, a ordem importa. Primeiro reduzimos $W(S)t(S)^m$ módulo $S^{K+1}$. Depois avaliamos o representante em 1. Por exemplo, com $K=1$, o corte de $S^2$ dá zero e a avaliação anterior ao corte daria um.

As condições usadas foram $t(0)=0$, grau de entrada menor que o número de nós, nós invertíveis, diferenças entre nós invertíveis e fator de normalização definido. As duas hipóteses sobre os nós permitem a divisão linear em ordem crescente e a normalização de Lagrange. São as condições da rotina examinada.

* Executamos a função original de projeção e os controles que eliminam o corte ou os pesos. A [implementação independente](auditoria.py) reproduziu os três vetores de 13 resultados, incluindo as 26 divergências esperadas. A referência usa Horner e compara também derivada e termo constante. O [resultado](registros/artigo.txt) cobre quatro ramos, 15 nós, $K=6$ e módulo 10.007.
* Nas quatro famílias anteriores, convertemos os ramos em séries na variável $t$, com $K=36$. Acrescentamos oito coeficientes acima do corte e interpolamos em 45 nós. Os três valores de controle de cada uma das 160 expressões coincidiram com a redução polinomial independente. Os termos altos exercitam o corte e são artificiais.
* Em $\mathbb Z/25\mathbb Z$, 625 polinômios passaram. A rotina recusou cinco configurações inválidas. Um exemplo adicional exibe dois polinômios com os mesmos valores nos quatro nós e termos constantes distintos quando se excede o limite de grau.

## Reprodução

No diretório `laboratorio-j0`, com Python 3.12, GNU Make, GCC 14 com C++20 e OpenMP e Lean 4.30.0-rc2 instalado para a pasta `lean`, execute

```sh
make -j4 etapa12
make etapa12-sanitizar
make etapa12-amostra
make etapa12-medir CPU_A=2 CPU_B=5
```

O primeiro comando usa a [amostra arquivada](registros/entrada.csv), recalcula os dados determinísticos, confere as provas e audita os tempos registrados. O segundo usa AddressSanitizer e UndefinedBehaviorSanitizer. O terceiro regenera a amostra com NumPy 2.3.5 e a semente pública 20261216. O último requer `taskset` e duas CPUs lógicas disponíveis, cujos índices podem ser trocados. As novas medidas vão para `.build/etapa12/medicoes`.

**Limites.** Os resultados tratam de identidades, custos locais e exemplos pequenos. O estudo não altera o limite de complexidade de Zhang e não fornece evidência de enfraquecimento da secp256k1. A etapa usa exclusivamente polinômios, amostras públicas e curvas sintéticas.
