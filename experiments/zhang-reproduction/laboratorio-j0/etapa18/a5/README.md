# A5 · O que a literatura já garante sobre a grade

As duas proposições da [etapa 17](../../etapa17/grade.md) decorrem do **Nullstellensatz Combinatório**. Para o determinante, o passo adicional é provar que um coeficiente específico sobrevive. A busca em artigos e preprints anteriores a 17/12/2026, horário de Brasília, incluiu grades cartesianas, polinômios sobre matrizes invertíveis e dualidade de Schur–Weyl. Não localizei nessas fontes o enunciado literal para um subconjunto arbitrário do corpo. Isso não estabelece prioridade.

Sejam $K$ um corpo, $S\subset K$ com $s=|S|\ge2$ e $m$ variáveis independentes. Um monômio é **reduzido** se cada expoente é menor que $s$. Pelo [teorema 1.2 de Alon (1999)](https://web.math.princeton.edu/~nalon/PDFS/null2.pdf#page=2), basta um monômio reduzido de grau total máximo com coeficiente não nulo para garantir um valor não nulo em $S^m$. O teorema 1.1 do mesmo artigo dá a decomposição de qualquer polinômio que zera na grade em múltiplos de $g(X_i)$, com $g(t)=\prod_{a\in S}(t-a)$ e controle dos graus. Em grau até $s$, os multiplicadores são constantes.

## Dois fatores e a contagem exata

Considere $\Delta,F\ne0$ com graus totais até $e,d$, respectivamente, e suponha $XY\mid\Delta$ para coordenadas distintas. Se $r=e+d\le s$, todo monômio de $\Delta F$ é reduzido, pois contém $X$ e $Y$. Logo $F$ não pode zerar em todos os pontos com $\Delta\ne0$.

Escreva $T=S\setminus\{0\}$, $n=|T|$. Para contar os pontos com $\Delta F\ne0$, basta contar os de $T^2\times S^{m-2}$ com $Q=\Delta F/(XY)\ne0$. Para $r-2<n$, a interpolação garante que $Q$ não zera na grade inteira. O [teorema 5 de Alon e Füredi (1993)](https://web.math.princeton.edu/~nalon/PDFS/Publications/Covering%20the%20cube%20by%20affine%20hyperplanes.pdf#page=3) aplica-se então. A forma explícita para lados desiguais está no [teorema 4.2 de Bishnoi, Clark, Potukuchi e Schmitt (2018)](https://community.middlebury.edu/~jschmitt/papers/on_zeros_of_a_polynomial_in_a_finite_grid.pdf). A fração de zeros de $Q$ nessa grade é no máximo $(r-2)/n$. Logo o mínimo de posições não nulas é

$$
n\max(0,n-r+2)s^{m-2}.
$$

De fato, distribua $\min(n,r-2)$ fatores $X-a$, com raízes distintas em $T$, entre $\Delta/(XY)$ e $F$ respeitando os limites $e-2$ e $d$. Isso também realiza o mínimo zero quando $r-2\ge n$.

## Determinante sem cofatores

Seja $D=\det(X_{ij})$ de ordem $b\ge2$. Tome $U\ne0$ de grau total $h\le s-1$, permitindo variáveis livres adicionais, e denote sua parte de grau $h$ por $U_h$. A parte superior de $DU$ é $DU_h\ne0$.

Se $h<s-1$ ou se $U_h$ não contém potência pura $X_{ij}^{s-1}$ de uma entrada, todos os monômios de $DU_h$ são reduzidos. Cada entrada ganha no máximo um no expoente. As variáveis livres mantêm seus expoentes.

Caso contrário, escolha o termo $aX_{ij}^{s-1}$, com $a\ne0$, e uma permutação $\pi$ com $\pi(i)\ne j$. Considere

$$
M=X_{ij}^{s-1}\prod_{k=1}^{b} X_{k,\pi(k)}.
$$

Esse monômio é reduzido e tem grau $h+b$. Cada linha $k\ne i$ só aparece em $M$ na coluna $\pi(k)$. Logo qualquer termo de $D$ que divide $M$ precisa escolher todas essas posições. Para a linha $i$ sobra apenas a coluna $\pi(i)$. Portanto **o único complemento possível é a potência pura** e o coeficiente de $M$ em $DU$ é $\operatorname{sgn}(\pi)a\ne0$, inclusive se $s=2$ ou em característica dois. Alon garante uma posição com $D\ne0$ e $U\ne0$. O grau é ótimo, pois $g(X_{11})$ zera na grade inteira.

O suporte de um monômio é o conjunto das variáveis que nele aparecem. O argumento vale para qualquer máscara cuja parte superior seja multiafim, sem variável comum a todos os monômios, e cujos suportes distintos $A,B$ satisfaçam $|A\setminus B|\ge2$. Basta escolher um suporte que evite a variável da potência pura. Ao acrescentar essa variável ao suporte escolhido, o conjunto obtido ainda não contém nenhum outro suporte. A hipótese sobre trocas importa. Para $X-Y$, o multiplicador não nulo $(g(X)-g(Y))/(X-Y)$ de grau $s-1$ anula o produto em toda a grade.

O [suplemento](extensao.md) prova outra condição suficiente para $s\ge3$, a irredutibilidade da parte superior multiafim de grau pelo menos dois, e apresenta uma contraprova em $\mathbb F_2$.

## O que muda quando a grade é o corpo inteiro

Para $S=K=\mathbb F_q$, o [teorema 4.3 de Benson e Doty (2009)](https://arxiv.org/pdf/0805.1235#page=9) implica a injetividade para **formas homogêneas** de grau $1\le h<q$. Com efeito, as matrizes $A^{\otimes h}$, com $A$ invertível, geram linearmente o comutante das permutações dos fatores tensoriais. Nesse comutante as entradas são constantes em cada órbita de pares de multiíndices e podem ser escolhidas livremente entre órbitas. Cada órbita corresponde a um monômio distinto de grau $h$ nas entradas de $A$. Assim, uma relação entre os monômios que valha em todas as invertíveis tem todos os coeficientes nulos. A [errata de Doty, item 2](https://doty.math.luc.edu/pubs/errata.pdf) remete ao [lema 3.2 de Cruz](https://arxiv.org/pdf/2009.10166#page=3) para corrigir a prova do lema 4.1. O teorema 3.6 de Cruz também dá a sobrejetividade usada aqui. O conjunto auxiliar desse teorema não restringe as entradas das matrizes.

Fixe eventuais variáveis livres e suponha que $U$ de grau até $q-1$ zere em todas as invertíveis. Para cada $A$ invertível, reduza $U(tA)$ módulo $t^{q-1}-1$. Como o resto zera em $K^\times$, a injetividade homogênea elimina os graus $1,\ldots,q-2$ e $H=U_{q-1}$ vale $-U_0$ nas invertíveis. Por essa mesma injetividade, multiplicar qualquer linha ou coluna por um escalar não nulo preserva $H$ como polinômio formal. Logo o grau de cada monômio em cada linha e coluna é múltiplo de $q-1$. Só restam potências puras. Para cada $(i,j)$, tome uma matriz de permutação $P$ que evite essa posição. Tanto $P$ quanto $P+E_{ij}$ são invertíveis, logo a diferença $H(P+E_{ij})-H(P)=0$ elimina o coeficiente de $X_{ij}^{q-1}$. Assim $H=U_0=0$. Recupera-se a identidade nas variáveis livres por interpolação. Para $S$ arbitrário essas operações podem sair da grade.
