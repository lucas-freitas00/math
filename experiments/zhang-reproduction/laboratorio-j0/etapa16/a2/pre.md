# A2 · Previsões antes do ensaio

Em $\mathbb F_{101}$ fixo $Y^2=x^3-1$ e uma coluna externa $Q=(0,10)$. Os índices $i<j$ começam em 1. Uso $U_{ij}=W_{2e_i-e_j}$, $W_{ij}=W_{e_i+e_j-e_Q}$. A ordem de polo livre é o menor inteiro $k\ge0$ tal que $t^k$ vezes o produto tem coeficientes integrais na base multilinear das ordenadas. Não há projeção final. As previsões usam somente dados sintéticos.

## A2-C · Conservadora

Para $x_i=5+it$ e uma cópia de $W_{ij}$ por par de $n$ colunas, prevejo ordem $\lfloor n^2/4\rfloor$, embora a soma das ordens por par seja $\binom n2$. Testarei todos os $n$ de 2 a 8. Uma divergência na base livre refuta a previsão.

## A2-E · Experimental

No mesmo centro $x=5$, com $U_{ij}^{r_{ij}}W_{ij}^{s_{ij}}$ em cada aresta, prevejo ordem igual ao maior peso de um corte, incluindo o corte vazio. O peso assinado da aresta é $(s_{ij}-2r_{ij})\operatorname{ord}_t(x_j-x_i)$. Tomar a parte positiva por aresta deve errar até a regularidade de $W_{12}U_{13}U_{23}$ no caminho linear. Testarei os $4^6$ produtos de quatro colunas com $r_{ij},s_{ij}\in\{0,1\}$, tanto no caminho linear quanto em $x_i=5+(i\bmod2)t+it^2$. Um único desacordo refuta a fórmula no painel. Como controle de hipótese, ao trocar o centro por 0 e $Q$ por $(5,15)$, espero que $U_{12}W_{12}^3$ seja regular no caminho $x_i=it$ apesar da previsão 1.

## A2-R · Radical

No ponto de ramificação $x_i=1+3i^2t$, para um grafo simples com $m$ arestas e um $W$ por aresta, prevejo ordem livre $m$ se e somente se cada componente for árvore ou tiver um único ciclo de comprimento par. Nos ciclos ímpares de comprimento $n$ prevejo ordem $n-1$. Nos ramos após $t=u^2$, prevejo polo de ordem $m$ em $u$, ou $m/2$ em $t$, mesmo quando isso subestima a ordem livre. Testarei todos os grafos rotulados com 2 a 5 vértices e os ciclos simples de 3 a 8 vértices, em todos os sinais. Qualquer violação refuta a respectiva previsão.

## Parada

Encerrar depois dessas grades fixas, sem escolher corpos ou limites pelos resultados. Usar redução polinomial exata e controle por séries. Registrar divergências sem retocar previsões. Um corte de série sem coeficiente decisivo é inconclusivo.
