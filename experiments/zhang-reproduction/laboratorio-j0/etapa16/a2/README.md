# A2 · Polos quando várias colunas se encontram

**Um ciclo de oito fatores exige multiplicar por $t^8$ na base livre. Em cada ramo, $t^4$ basta.** A discrepância ocorre numa colisão em ponto de ordem dois. Sobre os complexos, a diferença cresce sem limite nos ciclos pares.

Estudamos $Y_i^2=x_i^3-1$ em $\mathbb F_{101}$ com coluna externa $Q=(0,10)$. Cada aresta $i<j$ pode contribuir $U_{ij}=W_{2e_i-e_j}$ e $W_{ij}=W_{e_i+e_j-e_Q}$. A ordem livre é o menor $k\ge0$ que torna integrais em $t$ todos os coeficientes multilineares do produto após multiplicação por $t^k$.

| Previsão | Resultado |
|---|---|
| A2-C · Grafo completo com um $W$ por par, centro $x=5$ | Ordem $\lfloor n^2/4\rfloor$ de 2 a 8 vértices. Com 8 vértices, a ordem é 16 e a soma por pares é 28. |
| A2-E · Misturas de $U$ e $W$ em quatro colunas | O corte de maior peso assinado acertou as 8.192 ordens. Zerar pesos negativos antes do corte errou 4.272, incluindo 2.537 falsos polos. |
| A2-R · Um $W$ por aresta, centro $x=1$ | Em 416 dos 1.098 grafos com 2 a 5 vértices o polo atingiu o número de arestas. O teto da ordem dos ramos subestimou a ordem livre em 1.059 grafos. |

As [provas e os controles](prova.md) explicam o critério de árvores e ciclos pares, os seis ciclos testados e a falha da regra assinada em uma flexão. A [etapa 7](../../etapa7/divisores.md) distingue colunas independentes de trajetórias. Os contraexemplos atingem extrapolações para colisões simultâneas. O ensaio é local, sem projeção final nem estimativa de custo.

[Pré-registro](pre.md) · [Programa](ensaio.py) · [Saída de referência](referencia.txt) · [Verificação](verificar.sh)

Execute `sh verificar.sh` nesta pasta. O verificador confere o SHA-256 do pré-registro, executa Python 3.8 ou posterior com a biblioteca padrão e compara a saída integral com a referência. Requer também `sha256sum`, `mktemp` e `diff`.
