# Interpolação por ramos e um cancelamento no produto

**O produto $W_{(2,-1,0)}W_{(1,1,-1)}$ admite uma forma polinomial de grau no máximo 6 nesta família.** A expansão do segundo fator isolado tem um denominador. O primeiro o cancela no quociente quadrático. A prova abaixo explica por que os sete primeiros coeficientes do produto bastaram nas 32 escolhas de ordenadas, embora o corte em grau 36 do segundo fator isolado tenha errado 30 delas.

A [etapa 5](../etapa5/series.md) comparou o determinante confluente com a fórmula theta em cada ramo. Aqui testamos também a [projeção nas ordenadas de entrada](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L8-L41) até $S=1$. O [programa](interpolacao.py) requer Python 3.10 ou superior, a biblioteca padrão e o [módulo local da etapa 5](../etapa5/series.py). Execute `python3 -ISB interpolacao.py` nesta pasta.

## A experiência

Fixamos as três famílias do [ensaio de Nakamura](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/run_attach3.py#L35-L49) e uma quarta com curva final $y^2=x^3+7$ sobre $\mathbb F_{1303}$. Usamos $u_i=2,3,4$ na fibra nodal. A tabela traz uma escolha de ordenadas por família. Incluímos as outras sete, usando em cada coluna as duas raízes distintas da equação final.

| $p$ | $(a_1,a_2,a_3,a_4,a_6)$ | Abscissas finais | Primeiras ordenadas finais | $D(1)$ |
|---:|---|---|---|---:|
| 101 | 3, 7, 11, 5, 13 | 63, 78, 68 | 46, 60, 15 | 24 |
| 257 | 5, 3, 17, 9, 11 | 152, 80, 195 | 103, 99, 5 | 225 |
| 103 | 1, 2, 3, 4, 7 | 80, 31, 101 | 47, 76, 46 | 95 |
| 1303 | 0, 0, 0, 0, 7 | 1, 2, 5 | 201, 620, 461 | 312 |

Escrevemos $x_i$ para a abscissa variável linear em $S$ e $A_i$ para os coeficientes da família. Temos $A_1=1+(a_1-1)S$, $A_i=a_i S$ para $i=2,3,4$ e $A_6=S+(a_6-1)S^2$. Definimos

$$
L_i=A_1x_i+A_3,\quad N_i=x_i^3+A_2x_i^2+A_4x_i+A_6,\qquad
D=\prod_i (L_i^2+4N_i)\prod_{i<j}(x_j-x_i).
$$

Cada ordenada formal $Y_i$ satisfaz $Y_i^2=N_i-L_iY_i$. A projeção $\Phi_y$ reduz as potências pelas três relações e substitui $Y_i$ por $y_i$, a ordenada **final**. É linear sobre $\mathbb F_p[S]$. A multiplicatividade está garantida em $S=1$ porque só então as relações da família se tornam as relações de entrada.

- **Via séries.** Em cada um dos oito ramos $\epsilon$, comparamos [(3.5)](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L35-L65) e [(5.9)](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L85-L100) para quatro índices. Formamos o produto no mesmo ramo. Para cada escolha de $y$, calculamos $G$ módulo $S^{37}$ pela fórmula abaixo.
- **Via polinômios.** Expandimos os determinantes pequenos à mão, eliminamos denominadores e reduzimos os monômios em $\mathbb F_p[S,Y_1,Y_2,Y_3]$ pelas três relações quadráticas. Calculamos $\Phi_y$ sem truncar. Essa via dispensa o levantamento de Tate, os ramos e a avaliação numérica de determinantes.
- **No destino.** Depois de comparar todos os coeficientes, somamos os de $G$, dividimos por $D(1)^e$ e comparamos com o determinante calculado diretamente no corpo final. Este último reutiliza a rotina de determinantes da primeira via com grau zero, agora sem deformação.

$$
G(S)=D(S)^e\sum_{\epsilon\in\{+,-\}^3} H_\epsilon(S)
\prod_{i=1}^3
\frac{y_i-Y_i^{-\epsilon_i}(S)}{Y_i^{\epsilon_i}(S)-Y_i^{-\epsilon_i}(S)}.
$$

As diferenças nos denominadores são unidades em $S=0$. Verificamos $D(0)D(1)\ne0$. Os oito valores de $y$ permitem conferir toda a base multilinear, pois a avaliação nas duas raízes distintas em cada coluna tem matriz invertível. Essas oito escolhas finais são independentes dos oito ramos formais.

## Determinantes expandidos e limite de grau

Ponha $\delta=x_2-x_1$, $\eta=x_3-x_1$, $Z=2Y_1+L_1$, $A=3x_1^2+2A_2x_1+A_4-A_1Y_1$ e $M_i=Y_1+Y_i+L_i$. Na primeira coluna repetida, os dois coeficientes locais seguintes são $b_1=A/Z$ e $b_2=(3x_1+A_2-A_1 b_1-b_1^2)/Z$. A base em (3.5) começa por $1,x,y,x^2$. Subtraindo a primeira linha das demais linhas de ordem zero e eliminando a coluna de $x$ quando há repetição, obtemos

$$
\begin{aligned}
U=W_{(2,-1,0)}&=Z M_2+\delta A,\\
V=W_{(3,-1,0)}&=Z^2U+\delta^2\big((3x_1+A_2)Z^2-A_1 AZ-A^2\big),\\
W=W_{(1,1,-1)}&=B/\delta,\qquad B=\delta M_3+\eta(Y_2-Y_1),\\
T=W_{(2,1,-1)}&=J/\delta^2,\\
J&=Z\big((Y_2-Y_1)\eta^2+M_3\delta^2\big)+A(\eta\delta^2-\delta\eta^2).
\end{aligned}
$$

Atribua peso 1 a $S$ e 2 a cada $Y_i$. A redução preserva o limite de peso porque $\deg L_i\le2$ e $\deg N_i\le3$. Assim, $Z,M_i$ pesam até 2, $A$ até 3, $B$ até 3 e $J$ até 6. Como $D$ tem grau até 15, $R=D/\delta$ tem grau até 14. Os expoentes $e$ da tabela são suficientes para estas cinco expressões. O artigo usa um expoente geral $e_0$ que pode ser maior.

| Expressão $H$ | $e$ | Antes de aplicar $\Phi_y$ | Limite de grau de $G$ |
|---|---:|---|---:|
| $U$ | 0 | $U$ | 4 |
| $V$ | 0 | $V$ | 8 |
| $W$ | 1 | $RB$ | 17 |
| $UW$ | 1 | $RUB$ | 21 |
| $T$ | 2 | $R^2 J$ | 34 |

Isso justifica $K=36$, com pelo menos dois coeficientes adicionais para detectar erros. O argumento de grau justifica a especialização. A simples observação de dois zeros consecutivos seria insuficiente.

## Por que o produto dispensa $D$

No quociente, a diferença das duas equações da curva dá

$$
\begin{aligned}
(Y_2-Y_1)M_2
&=N_2-N_1-(L_2-L_1)Y_1=\delta C,\\
C&=x_2^2+x_1 x_2+x_1^2+A_2(x_2+x_1)+A_4-A_1Y_1.
\end{aligned}
$$

Substituindo $U$ no termo $U(Y_2-Y_1)$, sai um fator $\delta$. Portanto

$$
UW=U M_3+\eta\big(Z C + A(Y_2-Y_1)\big)=P.
$$

O peso de $C$ é no máximo 3, logo o de $P$ é no máximo 6. Essa identidade decorre das equações da curva antes de qualquer escolha numérica. O programa testa a redução da primeira igualdade, verifica $DP=RUB$ na base multilinear e compara $\Phi_y(P)$ com a interpolação de $UW$ sem o fator $D$. Nos 32 casos, os graus de 0 a 6 bastaram para recuperar o valor final. Ao inserir $D$ no produto e truncar em 8 ou 10, obtivemos 32 valores incorretos. O grau adicional vem do próprio fator escolhido para limpar os denominadores.

## Resultados e controles

As **128 séries** de theta e determinante coincidiram até grau 36. A interpolação e o quociente coincidiram nos **5.920 coeficientes de 160 polinômios**, e as **160 avaliações** em $S=1$ coincidiram com o cálculo direto. O produto sem $D$ teve 32 verificações adicionais. Os graus máximos observados e o controle com o índice misto $T$ constam abaixo. As últimas duas colunas usam as primeiras ordenadas da primeira tabela e $D(1)$ exato.

| $p$ | Graus de $G$ para $U,V,W,UW,T$ | Grau de $\Phi_y(P)$ | Corte curto | $T$ com corte curto | $T$ exato |
|---:|---|---:|---:|---:|---:|
| 101 | 4, 8, 17, 21, 34 | 6 | 8 | 76 | 69 |
| 257 | 4, 8, 17, 21, 34 | 6 | 8 | 113 | 196 |
| 103 | 3, 6, 13, 16, 27 | 4 | 10 | 96 | 66 |
| 1303 | 4, 8, 17, 21, 34 | 6 | 10 | 1179 | 680 |

- **Corte precoce.** Somamos apenas até o grau da etapa 5 e mantivemos $D(1)$ exato. Entre os casos com $e>0$, 95 de 96 avaliações divergiram. Entre os 64 com $e=0$, todas coincidiram.
- **Coeficientes fixos em $D$.** No ramo positivo, trocamos $A_1,A_3$ por $a_1,a_3$ apenas nos fatores $(2Y_i+A_1x_i+A_3)^2$. Os 96 polinômios esperados com $e>0$ divergiram das séries alteradas. Somando estas até grau 36 e usando o $D(1)$ correto, as 96 avaliações também divergiram. Trata-se de um controle deste ensaio.
- **Soma sem limpar.** Somar até grau 36 a interpolação de $H$ antes de limpar denominadores errou 30 de 32 casos de $W$ e 32 de 32 de $T$. O produto $UW$ passou em todos, como prevê a prova acima.
- **Projetar os fatores separadamente.** O produto $\Phi_y(U)\Phi_y(DW)$ divergiu de $\Phi_y(DUW)$ nos 32 polinômios. Em $S=1$ as 32 diferenças se anularam. Um teste restrito ao destino perderia esse erro.

O ensaio cobre identidades específicas e os graus derivados aqui. A conclusão sobre cancelamento se limita a este par de índices. Ficam fora do teste a cota geral de truncamento, a complexidade assintótica e qualquer extrapolação para parâmetros criptográficos.
