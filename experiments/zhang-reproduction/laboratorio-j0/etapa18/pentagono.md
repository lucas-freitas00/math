# Por que dois valores por coordenada são insuficientes

A [proposição de A5](a5/extensao.md) garante unicidade numa grade $S^m$ se $s=|S|\ge3$, o polinômio desconhecido tem grau total até $s-1$ e a parte homogênea de maior grau da máscara é multiafim, irredutível e de grau pelo menos dois. A máscara escolhe os pontos em que observamos o polinômio, sendo aceitos aqueles com $\Delta(x)\ne0$.

**O limite três é necessário para essa classe geral, em qualquer característica.** Segue um exemplo de grau três com cinco variáveis, válido mesmo sobre os racionais. Ele não implica falha para a máscara específica do artigo.

## Um pentágono em qualquer corpo

Numere os vértices de um pentágono de 0 a 4. Atribua $c_{ij}=1$ às arestas e $c_{ij}=-1$ às diagonais. Defina

$$
\Delta=H=\sum_{0\le i<j\le4} c_{ij}\prod_{k\notin\{i,j\}} x_k,\qquad
U=\sum_{i=0}^4 x_i-3.
$$

Em $\{0,1\}^5$, conte os uns como inteiros.

- Até dois uns, todos os termos de $H$ se anulam.
- Com três, sobrevive o termo cujo par omitido é o dos dois zeros. Assim $H=\pm1$ e $U=0$.
- Com quatro, a soma dos sinais ligados ao vértice ausente é $2-2=0$.
- Com cinco, os cinco sinais positivos e os cinco negativos se cancelam.

Logo $H$ aceita exatamente 10 dos 32 pontos. Sobre esses pontos, $U$ e o polinômio zero são indistinguíveis. No entanto, $U=1$ em qualquer ponto com quatro uns. O argumento continua válido em característica dois.

O cúbico é irredutível até sobre uma extensão do corpo. Se houvesse fatoração não trivial, os fatores seriam homogêneos, pois os graus mínimo e máximo se somam em produtos de polinômios não nulos. Como o grau total é três, haveria um fator linear. Os fatores usariam conjuntos disjuntos de variáveis, pois o grau individual em cada variável também se soma e é no máximo um. Duas variáveis do fator linear jamais apareceriam juntas num monômio do produto. Todos os pares aparecem nos dez monômios de $H$. Resta um fator proporcional a uma única variável, impossível porque nenhuma aparece em todos os termos.

Para dois nós distintos $a,b$ de qualquer corpo, substitua $x_i$ por $(x_i-a)/(b-a)$. A parte cúbica muda por um fator escalar não nulo. O exemplo se transporta para $\{a,b\}^5$.

## Conferência finita independente da prova

[mascaras.cpp](mascaras.cpp) enumera as formas homogêneas multiafins não nulas de cinco variáveis e graus dois e três, a menos de escala. Para cada forma sobre o corpo inteiro com $p$ elementos, calcula o posto da avaliação dos monômios de grau total até $p-1$ nos pontos aceitos. Perda significa núcleo não trivial. A classificação das formas redutíveis usa produtos em conjuntos disjuntos de variáveis e a existência de um fator linear nesses dois graus.

| Corpo | Grau | Classes | Irredutíveis | Com perda entre irredutíveis | Redutíveis | Com perda entre redutíveis |
|---|---:|---:|---:|---:|---:|---:|
| $\mathbb F_2$ | 2 | 1.023 | 933 | 0 | 90 | 90 |
| $\mathbb F_2$ | 3 | 1.023 | 758 | 113 | 265 | 265 |
| $\mathbb F_3$ | 2 | 29.524 | 29.194 | 0 | 330 | 330 |
| $\mathbb F_3$ | 3 | 29.524 | 27.744 | 0 | 1.780 | 1.780 |

No corpo inteiro, se um fator linear $L$ divide $H$, então $1-L^{p-1}$ explica a perda, pois se anula em todos os pontos aceitos e vale um na origem. O argumento usa a homogeneidade de $L$.

[conferencia.py](conferencia.py) reconta as fatorações, verifica independentemente todos os casos binários por conjuntos de bits e confere o pentágono nos inteiros. A varredura ternária dos postos foi feita em C++. Os [resultados](registros/mascaras.csv) totalizam 61.094 classes. A prova no papel cobre outros corpos e não depende da varredura. Não reivindicamos prioridade histórica.
