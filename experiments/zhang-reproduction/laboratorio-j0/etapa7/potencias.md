# Quantas potências de W cada fator U absorve?

**Um fator $U=W_{(2,-1,0)}$ cancela duas potências do denominador de $W=W_{(1,1,-1)}$.** Na álgebra da família, sob as condições de não anulação abaixo, o denominador mínimo de $U^rW^s$ é $\delta^{\max(0,s-2r)}$ para $r,s\ge0$. Algumas projeções para ordenadas finais escondem uma parte desse denominador. Os dois efeitos têm explicações algébricas distintas.

Usamos a [família e as quatro especializações da etapa 6](../etapa6/interpolacao.md) com parâmetro $S$. As ordenadas variáveis $Y_i$ satisfazem $Y_i^2+L_iY_i=N_i$, onde $L_i=a_1x_i+a_3$ e $N_i=x_i^3+a_2x_i^2+a_4x_i+a_6$. Os $a_i$ e $x_i$ dependem de $S$. A base livre é formada pelos monômios em que cada $Y_i$ ocorre no máximo uma vez. Reduzimos nessa base antes de substituir as ordenadas finais $y_i$, operação linear denotada por $\Phi_y$.

## De uma a duas potências

Defina

$$
\begin{aligned}
\delta&=x_2-x_1,& \eta&=x_3-x_1,& d&=Y_2-Y_1,\\
M&=Y_1+Y_2+L_2,& M_3&=Y_1+Y_3+L_3,& Z&=2Y_1+L_1,\\
F&=3x_1^2+2a_2x_1+a_4,& A&=F-a_1 Y_1,& H&=x_2+2x_1+a_2,\\
C&=A+\delta H,& B&=\delta M_3+\eta d,& Q&=M M_3+\eta C.
\end{aligned}
$$

Os determinantes dão $U=ZM+\delta A$ e $W=B/\delta$. A diferença das equações da curva dá $dM=\delta C$. Como $Z=M-d-a_1\delta$, seguem

$$
U=M^2-a_1\delta M-H\delta^2,\qquad MB=\delta Q.
$$

Multiplicar a primeira identidade por $d^2$ dá $U d^2=\delta^2(C^2-a_1 C d-Hd^2)$. Multiplicar por $B$ ou $B^2$ dá, sem dividir,

$$
\begin{aligned}
UB&=\delta P_1,& P_1&=(M-a_1\delta)Q-\delta HB,\\
UB^2&=\delta^2 P_2,& P_2&=Q^2-a_1 QB-HB^2.
\end{aligned}
$$

Nas famílias testadas $\delta$ é um polinômio não nulo. A injetividade da multiplicação por $\delta$ na base livre implica $P_1^2=UP_2$. Essas identidades polinomiais são conferidas no [programa](potencias.py). A [formalização em Lean](Potencias.lean) trata as identidades de anel separadamente.

Escreva $k=\max(0,s-2r)$ e $s-k=2t+u$ com $u\in\{0,1\}$. Então $r-t-u\ge0$ e

$$
\delta^k U^rW^s=\underbrace{U^{r-t-u}P_2^tP_1^uB^k}_{\mathcal N_{r,s}}.
$$

Atribuindo pesos 1 a $S$ e 2 aos $Y_i$, temos pesos máximos $4,6,8,3$ para $U,P_1,P_2,B$, respectivamente. Basta usar $M,M_3\le2$, $C\le3$, $Q\le4$ em peso. A substituição $Y_i^2=N_i-L_iY_i$ não aumenta esse limite, pois $\deg N_i\le3$ e $\deg L_i\le2$. Assim

$$
\deg_S\Phi_y(\mathcal N_{r,s})\le4r+2s+k.
$$

Em particular, os graus 0 a 8 bastam para $UW^2$. Para $UW^3$ o limite é 11 após multiplicar por uma única diferença $\delta$.

### Fatores diferentes com o mesmo par de colunas

A fórmula independe da terceira coluna. Para $B_i=\delta M_i+\eta_i d$, $Q_i=M M_i+\eta_i C$, temos $M B_i=\delta Q_i$. Para cada par de fatores segue a identidade

$$
U B_i B_j=\delta^2(Q_i Q_j-a_1 Q_i B_j-H B_i B_j).
$$

Ela permite agrupar dois fatores por cópia de $U$ sem dividir por 2. Os teoremas `Potencias.polarizada` e `Potencias.lista` no [Lean](Potencias.lean) verificam a identidade e a extensão por agrupamento. A escolha repetida de $B$ continua incluída e impede melhorar a garantia universal apenas com esses dados.

## Por que o limite é exato

Suponha que $\delta$ seja linear não constante e $h$ sua raiz. Nesta seção avaliamos os coeficientes em $h$. Temos $x_1=x_2$. Na antidiagonal $Y_2=-Y_1-L_1$ valem $M=0$, $d=-Z$, $Q=\eta A$ e $B=-\eta Z$. Defina $E=L_1^2+4N_1=Z^2$. A redução de $P_2$ dá

$$
P_2=\eta^2\big(A^2+a_1 AZ-(3x_1+a_2)Z^2\big)=-\eta^2\psi_3(x_1),
$$

onde $\psi_3(x_1)=(3x_1+a_2)E-F^2-a_1 L_1 F+a_1^2 N_1$ é o [polinômio de divisão de índice 3](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L91-L102). A identidade segue de $A^2+a_1 AZ=F^2+a_1 L_1F-a_1^2 N_1$.

Se $\eta E\psi_3(x_1)\ne0$ e $k>0$, o numerador $\mathcal N_{r,s}=P_2^r B^k$ é invertível na antidiagonal. Logo seu valor na fibra não é zero e nenhum outro fator $\delta$ divide todos os coeficientes na base livre. Essa conclusão continua válida mesmo que as ordenadas da colisão existam apenas sobre uma extensão do corpo. Nos quatro exemplos, $E$ é não quadrado.

## Quando a projeção esconde o polo

Aqui a característica é ímpar. Ponha $Z_i=2Y_i+L_1(h)$ para $i=1,2$. Como $Z_i^2=E\ne0$, o elemento $(1-Z_1Z_2/E)/2$ vale 1 na antidiagonal e 0 na diagonal. Ele separa os dois componentes da fibra, pois $Z_2=Z_1$ ou $Z_2=-Z_1$ e $2Z_1$ é invertível. Na diagonal $B=0$. Para $k>0$, o numerador na fibra é, portanto,

$$
(-\eta^2\psi_3)^r(-\eta)^k Z_1^k\frac{1-Z_1Z_2/E}{2}.
$$

Reduza as potências de $Z_1$ **antes** da projeção. Com $z_i=2y_i+L_1(h)$ para as ordenadas finais, o valor $R=\Phi_y(\mathcal N_{r,s})(h)$ é

$$
R=\frac{(-\eta^2\psi_3)^r(-\eta)^k}{2}
\begin{cases}
E^{(k-1)/2}(z_1-z_2),& k\text{ ímpar},\\
E^{k/2-1}(E-z_1z_2),& k\text{ par}.
\end{cases}
$$

Sob as hipóteses anteriores, a ordem do polo projetado cai pelo menos uma unidade exatamente quando $y_1=y_2$ para $k$ ímpar ou $z_1z_2=E$ para $k$ par. A queda pode eliminar completamente um polo simples. Isso explica por que a projeção em um único destino não certifica a regularidade na base livre.

## Verificações finitas

Execute `python3 -IBS potencias.py` nesta pasta. O programa usa apenas a biblioteca padrão e as rotinas locais de [polinômios esparsos e interpolação](../etapa6/interpolacao.py) e [séries](../etapa5/series.py). Foram testados os 18 pares com $1\le r\le3$ e $2\le s\le2r+3$. Os graus da tabela são os máximos entre as oito ordenadas finais de cada família.

| $p$ | $h$ | $E$ | $\psi_3$ | Grau de $UW^2$ | Grau de $\delta UW^3$ | Projeções com polo de ordem $k>0$ mantida |
|---:|---:|---:|---:|---:|---:|---:|
| 101 | 70 | 74 | 97 | 8 | 11 | 72 de 72 |
| 257 | 69 | 65 | 143 | 8 | 11 | 72 de 72 |
| 103 | 69 | 47 | 68 | 6 | 8 | 60 de 72 |
| 1303 | 1014 | 489 | 146 | 8 | 11 | 72 de 72 |

- Nas 72 reduções exatas, a multiplicação direta deu $U^rB^s=\delta^{s-k}\mathcal N_{r,s}$. Nos 36 casos com $k>0$, o teste da antidiagonal confirmou a ordem exata do polo na base livre.
- Nos oito ramos formais de cada campo, formamos os produtos a partir das duas séries theta. Interpolamos nas oito escolhas de ordenadas finais, depois multiplicamos por $\delta^k$. A comparação com os polinômios sem truncamento passou nos 21.312 coeficientes de 576 projeções até $K=36$. A maior cota de grau era 33. As 576 avaliações finais após a divisão por $\delta(1)^k$ coincidiram com o cálculo por determinantes. Para $UW^2$, os nove primeiros coeficientes bastaram nos 32 casos.
- Em $\mathbb F_{103}$, as 12 exceções têm $y_1=y_2=76$. A derivada do numerador projetado em $h$ é não nula nos 12 casos. Assim, seis polos simples desapareceram e seis polos de ordem 3 caíram para ordem 2.

**Controle com um fator a menos.** Escreva $G=\Phi_y(\mathcal N_{r,s})$ com $k>0$. Em vez de recuperar $G(1)/\delta(1)^k$, truncamos $G/\delta$ em grau $K$, somamos os coeficientes e dividimos por $\delta(1)^{k-1}$. Como $G=\delta J+R$ e $\delta(S)=\delta(0)(1-S/h)$, a diferença entre o valor correto e o truncado é exatamente

$$
\frac{R\,h^{-(K+1)}}{\delta(1)^k}
$$

para $h\ne0,1$ e $K\ge\deg G$. É uma identidade de soma geométrica finita. Esse controle explicou as 276 divergências e os 12 acertos restantes. Os resultados dizem respeito aos produtos indicados e à família estudada. A cota global de interpolação de Zhang depende de outros fatores.
