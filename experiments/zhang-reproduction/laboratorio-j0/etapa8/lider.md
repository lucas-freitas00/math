# Quando os graus 8r, 10r e 38r são exatos?

**Os três graus são atingidos simultaneamente para todo $r\ge1$ se, e somente se, os três declives $X_i=x_i^{\rm final}-\xi_i$ são distintos e não nulos.** O sinal das ordenadas finais não interfere. O [painel de 224 trios](curvas.md) já satisfaz essa condição por construção. Para medir as exceções, contamos separadamente todos os trios de abscissas distintas nas doze curvas menores.

## Coeficiente líder após redução

Na [família da etapa 6](../etapa6/interpolacao.md) usamos $u_i=2,3,4$, $\xi_i=u_i/(1-u_i)^2$, $x_i=\xi_i+SX_i$, $a_1=1-S$ e $a_6=S+6S^2$. Os demais coeficientes de Weierstrass são nulos. Escreva

$$
L_i=a_1x_i,\qquad N_i=x_i^3+a_6,\qquad
Y_i^2=N_i-L_iY_i,\qquad E_i=L_i^2+4N_i.
$$

Defina $\delta=x_2-x_1$, $\eta=x_3-x_1$ e $D=\prod_i E_i\prod_{i<j}(x_j-x_i)$. A projeção $\Phi_y$ primeiro reduz à base multilinear em $Y_i$ e depois os substitui pelas constantes $y_i$.

Dê peso 1 a $S$ e 2 a cada $Y_i$. Para $F$ de peso no máximo $j$, use $\ell_j(F)=[S^j]\Phi_y(F)$. A redução não aumenta o peso. Em uma forma reduzida, qualquer parcela com ao menos um $Y_i$ tem coeficiente de grau no máximo $j-2$ em $S$. Assim, para extrair $\ell_j$ basta tomar a parte de peso $j$ e, nela, usar $S=1$ e $Y_i=0$.

Para justificar o cálculo **antes** da redução, tome $T=1/S$ e $\widehat Y_i=T^2Y_i$ como na [análise no infinito da etapa 7](../etapa7/revisao.md). Em $T=0$ as relações reescaladas dão $\widehat Y_i(\widehat Y_i-X_i)=0$. Avaliar $T^j F(1/T,T^{-2}\widehat Y)$ em $T=0$ e em todos os $\widehat Y_i=0$ respeita essas relações, inclusive quando $X_i=0$. Portanto

$$
\ell_{j+k}(FG)=\ell_j(F)\ell_k(G)
$$

para os respectivos limites de peso $j,k$. A projeção completa $\Phi_y$ em geral não preserva produtos.

Na [notação da etapa 7](../etapa7/potencias.md), ponha $M=Y_1+Y_2+L_2$, $M_3=Y_1+Y_3+L_3$, $H=x_2+2x_1$ e $C=3x_1^2-a_1Y_1+\delta H$. Então

$$
B=\delta M_3+\eta(Y_2-Y_1),\qquad Q=MM_3+\eta C,
\qquad P_2=UW^2=Q^2-a_1QB-HB^2.
$$

Com $\Delta=X_2-X_1$ temos $\ell_2(M)=-X_2$, $\ell_2(M_3)=-X_3$, $\ell_3(C)=0$, $\ell_4(Q)=X_2X_3$, $\ell_3(B)=-\Delta X_3$ e $\ell_1(a_1)=-1$. O peso de $HB^2$ é no máximo 7. Segue, sem dividir por $\Delta$,

$$
c=\ell_8(P_2)=X_2^2 X_3^2-X_2\Delta X_3^2=X_1X_2X_3^2,\qquad
d=\ell_{15}(D)=\prod_i X_i^2\prod_{i<j}(X_j-X_i).
$$

| Expressão projetada | Grau máximo | Coeficiente nesse grau | Condição de igualdade |
|---|---:|---|---|
| $P_2^r$ | $8r$ | $c^r$ | Todos os $X_i$ não nulos |
| $\delta^{2r}P_2^r$ | $10r$ | $(c\Delta^2)^r$ | A anterior e $X_1\ne X_2$ |
| $D^{2r}P_2^r$ | $38r$ | $(cd^2)^r$ | Todos os $X_i$ distintos e não nulos |

O mesmo cálculo vale para o numerador geral $\mathcal N_{r,s}=\delta^k U^rW^s$ da etapa 7, com $k=\max(0,s-2r)$. De $U=M^2-a_1\delta M-H\delta^2$ e $P_1=(M-a_1\delta)Q-\delta HB$ obtemos $\ell_4(U)=X_1X_2$ e $\ell_6(P_1)=-X_1X_2X_3$. Agrupando os fatores $U,P_1,P_2,B$ resulta

$$
\ell_{4r+2s+k}(\mathcal N_{r,s})=(X_1X_2)^r(-X_3)^s\Delta^k.
$$

## Controle independente da expressão fechada

O [verificador](lider.py) usa as [rotinas de polinômios da etapa 6](../etapa6/interpolacao.py). Calcula $(UB^2)^r$ na álgebra, reduz antes de projetar, divide o resultado exatamente por $\delta^{2r}$ ou multiplica por $(D/\delta)^{2r}$. Conferiu os graus e os coeficientes previstos nas **1.344 combinações** de 224 trios, duas potências e três representações. Houve zero quedas no painel.

Para provocar quedas, usamos cinco outros trios sobre $\mathbb F_{1303}$. As entradas da tabela mostram os graus observados na ordem das três representações acima.

| Condição | $r=1$ | $r=2$ |
|---|---|---|
| $X_1=0$ | 7, 9, 33 | 14, 18, 66 |
| $X_1=X_2$ apenas | 8, 8, 36 | 16, 16, 72 |
| $X_1=X_3$ apenas | 8, 10, 36 | 16, 20, 72 |
| $X_2=X_3$ apenas | 8, 10, 36 | 16, 20, 72 |
| $X_1=X_2=X_3$ | 8, 8, 32 | 16, 16, 64 |

## Frequência sem os filtros de declives e de produto

Em cada corpo, seja $A$ o conjunto das abscissas finais com $y^2=x^3+7$ e $y\ne0$. Nas curvas de ordem ímpar $n$ temos $N=|A|=(n-1)/2$. Consideramos trios ordenados de abscissas distintas, uniformes em $A$. As três $\xi_i$ são distintas nos corpos usados. Se $t$ delas estão em $A$, a inclusão-exclusão dá a quantidade $G$ de trios sem declive nulo, com $(a)_b$ denotando o fatorial decrescente de $b$ fatores,

$$
G=\sum_{j=0}^t(-1)^j\binom tj(N-j)_{3-j}.
$$

Para contar os trios entre esses com $X_i=X_j$, percorra $z\ne0$ para o qual $\xi_i+z,\xi_j+z\in A$. Para cada $z$ há $N-2$ escolhas da terceira abscissa. Retire uma se $\xi_k$ ainda for uma escolha válida para a posição restante $k$. Chame a soma de $G_{ij}$. Para $G_{123}$ conte os $z\ne0$ com as três $\xi_i+z$ em $A$. As quantidades que atingem os graus máximos são respectivamente

$$
G,\qquad G-G_{12},\qquad G-\sum_{i<j}G_{ij}+2G_{123}.
$$

O custo dessa contagem após formar $A$ é linear em $N$ com consultas de pertinência em tempo constante. Como controle, em $\mathbb F_{103}$ a enumeração direta dos 157.410 trios concordou nas três contagens de queda, com 8.428, 9.885 e 12.976 casos.

| Bits | Trios nas quatro curvas | Quedas de $8r$ | Quedas de $10r$ | Quedas de $38r$ | Fração com queda de $38r$ |
|---:|---:|---:|---:|---:|---:|
| 12 | 27.091.000.560 | 20.905.984 | 28.100.501 | 42.481.470 | 0,156810% |
| 15 | 7.098.918.663.336 | 331.940.588 | 620.138.362 | 1.193.566.786 | 0,016813% |
| 18 | 3.747.713.898.358.662 | 66.737.652.173 | 85.673.428.002 | 123.510.806.299 | 0,003296% |

As frações usam a soma dos trios de cada faixa como denominador. Em um campo fixo, cada declive zera com probabilidade no máximo $1/N$. Dado $x_i^{\rm final}$, resta no máximo uma das $N-1$ escolhas de $x_j^{\rm final}$ com o mesmo declive. Pela união dos eventos, a probabilidade de queda é no máximo $3/N+m/(N-1)$ para $m=0,1,3$, respectivamente. Esse modelo quantifica exceções dos graus de um produto isolado. A distribuição das consultas de Zhang e o custo global do algoritmo permanecem fora dessa contagem.

## Reprodução

Nesta pasta, execute

~~~sh
python3 -IBS lider.py registros/curvas.csv
~~~
