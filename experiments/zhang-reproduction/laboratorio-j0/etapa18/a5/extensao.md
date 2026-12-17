# A5 · Parte superior irredutível

**Proposição.** Sejam $K$ um corpo, $S\subseteq K$ com $s=|S|\ge3$ e $\Delta\in K[X_1,\ldots,X_m]$ de grau total $e\ge2$. Suponha que a parte homogênea superior $H$ de $\Delta$ seja irredutível sobre $K$ e multiafim, isto é, tenha grau no máximo um em cada variável. Se $\deg U\le s-1$ e $U$ zera nos pontos de $S^m$ com $\Delta\ne0$, então $U=0$. Os termos inferiores de $\Delta$ podem ser arbitrários.

**Prova.** Suponha $U\ne0$ de grau $h$ e parte superior $U_h$. Como $\Delta U$ zera em toda a grade, pelo [teorema 1.2 de Alon](https://web.math.princeton.edu/~nalon/PDFS/null2.pdf#page=2) cada monômio de $HU_h$ deve conter alguma potência $X_i^s$. Como $HU_h\ne0$ e $H$ é multiafim, isso exige $h=s-1$. Para atingir esse expoente, é preciso multiplicar um termo de $H$ que contém $X_i$ pela potência pura $a_iX_i^{s-1}$ de $U_h$. Nenhum desses produtos contém duas potências de expoente $s$. Logo, denotando por $\partial_i$ a derivada formal,

$$
HU_h=\sum_i a_iX_i^s\partial_i H.
$$

Escolha $i$ com $a_i\partial_iH\ne0$. Escreva $H=X_i A+B$ no anel $R[X_i]$, onde $R=K[X_j:j\ne i]$. Como $\deg A=e-1\ge1$, a irredutibilidade de $H$ implica $B\ne0$ e $\gcd(A,B)=1$. Substitua $X_i=-B/A$ no corpo de frações de $R$ e multiplique por $A^{s-1}$. Resulta a identidade em $R$

$$
0=a_i(-B)^s+A^{s-2}\sum_{j\ne i} a_j X_j^s (A\partial_j B-B\partial_j A).
$$

Como $s-2\ge1$, segue $A\mid B^s$, impossível no anel de fatoração única $R$. Isso conclui a prova. O limite $e\ge2$ importa, como mostra a máscara $X-Y$ na [nota principal](README.md).

## O que falha em dois elementos

Em $S=K=\mathbb F_2$, tome $L=x+y+z+w+t$, $U=1+L$ e

$$
\Delta=H=xy(z+w+t)+zw(x+y+t).
$$

Na grade, $H=L(xy+zw)$, pois $v^2=v$ para cada coordenada. Assim $HU=0$ em todos os pontos, embora $U(0)=1$ e $H(1,1,1,0,0)=1$.

O cúbico $H$ é irredutível. Numa fatoração não trivial, os fatores seriam homogêneos, pois tanto os graus mínimos quanto os máximos se somam no produto. Um fator teria grau um. Os fatores usariam conjuntos disjuntos de variáveis, pois os graus em cada variável também se somam. Se duas variáveis aparecessem no fator linear, nenhum monômio de $H$ as conteria juntas. Mas todos os pares aparecem. O fator linear seria então múltiplo de uma única variável e nenhuma variável divide $H$.

## Verificação

Execute `./verificar.sh` nesta pasta. O [programa](verificar.sh) verifica as 32 avaliações, as condições combinatórias usadas na prova de irredutibilidade e a unicidade da permutação no suporte aumentado da [prova do determinante](README.md#determinante-sem-cofatores) para ordens de 2 a 7. As verificações finitas complementam as provas. Não se reivindica prioridade.

O [pentágono](../pentagono.md) estende a obstrução em dois nós a qualquer corpo.
