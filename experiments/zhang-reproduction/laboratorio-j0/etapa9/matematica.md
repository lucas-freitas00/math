# Onde termina a necessidade de precisão comum?

[Experimento](README.md) · [C++](compartilhar.cpp) · [Modelo de contagem](modelo.py) · [Lean](Compartilhar.lean) · [Escala relativa](escala.md)

A conta vale para duas saídas da família sintética da [etapa 8](../etapa8/modelo.md). A unidade de custo é a multiplicação no corpo, incluindo as usadas pelas inversões. Esta nota trata do custo de reconstrução polinomial com séries densas.

## Dois polinômios com os mesmos dados de entrada

Usamos $r=2^h$ e uma segunda saída de grau $8r\le f\le11r$. A variável formal é $S$. Os pontos, as abscissas lineares $x_i(S)$ e os símbolos $L_i,E_i,Y_i$ seguem a [definição da etapa 8](../etapa8/lider.md). Para projetar com $\Phi_y$, primeiro reduzimos o produto na base multilinear das três ordenadas e só depois substituímos as ordenadas finais. Em geral não se pode projetar os fatores separadamente.

Com $a_1=1-S$ e os demais parâmetros desta família, escreva

$$
\begin{aligned}
\delta &= x_2-x_1,& \eta&=x_3-x_1,& H&=x_2+2x_1,\\
M&=Y_1+Y_2+L_2,& M_3&=Y_1+Y_3+L_3,& A&=3x_1^2-a_1Y_1,\\
B&=\delta M_3+\eta(Y_2-Y_1),& Q&=MM_3+\eta(A+\delta H),\\
U&=(2Y_1+L_1)M+\delta A,& P_2&=Q^2-a_1 QB-HB^2.
\end{aligned}
$$

A [identidade da etapa 7](../etapa7/potencias.md) dá $UB^2=\delta^2P_2$. O par em estudo é

$$
F_r=\Phi_y(P_2^r),\qquad C_f=\Phi_y(U^s M_3^t B^e).
$$

Escolhemos $e=f\bmod 2$ e o único $t\in\{1,2\}$ que torna $s=(f-2t-3e)/4$ inteiro. No intervalo indicado, $s\ge1$. A segunda expressão usa $U$ e as três colunas. Variar $f$ muda o próprio produto. Uma sequência de zeros anexada ao final não testaria a necessidade real de reconstruir mais coeficientes.

Para os declives $X_i=x_i^{\rm final}-\xi_i$, o [argumento no infinito](../etapa8/lider.md) fornece os líderes de pesos 4, 2 e 3 de $U,M_3,B$. Respectivamente são $X_1 X_2,-X_3,-(X_2-X_1)X_3$. Logo

$$
[S^f]C_f=(X_1X_2)^s(-X_3)^t\big(-(X_2-X_1)X_3\big)^e.
$$

O painel exige declives distintos e não nulos. Assim $C_f$ tem grau exato $f$ e $F_r$ tem grau exato $8r$. O numerador $\delta^{2r}F_r$ tem grau $10r$.

## Por que a divisão linear funciona

A diferença $\delta=d_0+d_1 S$ tem $d_0=\xi_2-\xi_1=3/4-2=-5/4$. Todos os primos do painel são maiores que 5. Isso torna $\delta$ invertível como série na origem, mesmo que possua uma raiz em outro ponto. Além disso, $\delta(1)\ne0$ no painel. Uma família com $d_0=0$ exigiria outro tratamento.

Em cada um dos oito ramos de ordenadas, escreva $W=B/\delta$. O algoritmo guarda $u=d_0^{-1}$ uma única vez e obtém

$$
w_0=uB_0,\qquad w_i=u(B_i-d_1w_{i-1})\quad(i\ge1).
$$

A multiplicação inversa recupera $B_i$ e a recorrência fixa cada coeficiente unicamente. Os coeficientes até $k$ só dependem de $B_0,\ldots,B_k$. Como $UB^2=\delta^2P_2$, vale $UW^2=P_2$ no anel truncado. Não é necessário supor que $W$ seja polinomial.

A redução módulo $S^{k+1}$ de uma série calculada com precisão maior respeita somas e produtos. O mesmo vale para os pesos da interpolação porque os denominadores têm termos constantes invertíveis. Assim podemos preparar as três colunas uma vez, consumir apenas o prefixo necessário em cada ramo e ainda recuperar os polinômios completos após projetar. O grau final é garantido pelas identidades. Seria insuficiente observar apenas que a série truncada termina no grau escolhido.

## Contagem para as nove combinações

Denote $T(k)=(k+1)(k+2)/2$, o custo de uma convolução escolar truncada. O parâmetro $b$ é o número de produtos da inversão por exponenciação binária a $p-2$. No painel $18\le b\le47$. A quantidade de convoluções necessárias para o ramo de $C_f$ após formar $U,M_3,B$ é

$$
m=\lfloor\log_2 s\rfloor+\operatorname{popcount}(s)-1+t+e.
$$

A rotina eleva $U$ a $s$ da esquerda para a direita e em seguida incorpora os demais fatores. Essa escolha importa para a [análise de escala](escala.md).

**Preparação conjunta.** Seja $N=k+1$. As três colunas, o inverso de 2 e $3x_1^2$ custam $10b+100+6T(k)$, pela [contagem anterior](../etapa8/modelo.md). Em cada ramo, $A$ custa $2N-1$, $B$ custa $2(2N-1)$ e $U$ custa $3N-1+T(k)$. A preparação comum dos oito ramos soma

$$
D(k,b)=10b+68+72(k+1)+14T(k).
$$

O programa mantém $A,B,U$ na precisão comum. Isso inclui $B$ mesmo quando $e=0$ e só a primeira saída precisa dele. Há espaço para reduzir esse pequeno custo linear.

**Saídas.** Com $x$ como corte da primeira saída e $y$ o da segunda, ponha $\alpha=8h+23$. O custo da segunda saída é $V(y)=(8m+7)T(y)$. Sete interpolações binárias combinam oito ramos em cada projeção. Os custos adicionais da primeira saída são

$$
\begin{aligned}
A_\delta(x)&=\alpha T(x)+b+h+3,\\
A_{\rm serie}(x)&=\alpha T(x)+b+8(2x+1),\\
A_{P_2}(x)&=(\alpha+16)T(x)+2+8\big(4+3(2x+1)\big).
\end{aligned}
$$

A referência `delta` forma $B^2$ e $UB^2$ em cada ramo, executa $h$ quadraturas, projeta e divide o valor final por $\delta(1)^{2r}$. A rota `serie` troca a divisão final por uma inversão e oito recorrências. A rota `P2` acrescenta duas convoluções por ramo em relação à referência que já dispõe de $U$. O termo 2 vem de construir $H$ e o 4, de $\delta H$.

Seja $a=10r$ para `delta` e $a=8r$ nas demais rotas. Com $K=\max(a,f)$, as três políticas custam

| Plano | Produtos por trio |
|---|---|
| Corte único | $D(K,b)+A(K)+V(K)$ |
| Cortes próprios | $D(K,b)+A(a)+V(f)$ |
| Cálculos separados | $D(a,b)+D(f,b)+A(a)+V(f)-R$ |

Ao preparar as colunas duas vezes, omitimos $B$ no segundo cálculo quando $e=0$ e omitimos $U$ no primeiro se usamos a fórmula fechada. Portanto $R=16(1-e)(2f+1)$ mais $8(3(a+1)-1+T(a))$ apenas para `P2`.

A referência produz o numerador de $F_r$ e o divisor conhecido. O tempo inclui corrigir o valor em $S=1$. A conversão de todos os coeficientes para uma representação comum é um controle externo. Cobrar uma divisão polinomial completa apenas da referência aumentaria seu custo.

## Uma margem independente das outras saídas

Com cortes próprios e $f\ge8r$, subtraímos os custos totais. O termo $V(f)$ desaparece. Escrevendo $J$ para o custo do par,

$$
\begin{aligned}
J_\delta-J_{\rm serie}
&= D(\max(10r,f),b)-D(f,b)+G(r,h),\\
G(r,h)&=(8h+23)(18r^2+3r)+h+3-8(16r+1),\\
J_{P_2}-J_{\rm serie}
&=512r^2+448r+66-b .
\end{aligned}
$$

Como $D$ é crescente, o ganho sobre `delta` é pelo menos $G$. Para $r=n+1$,

$$
G=350+769n+414n^2+h(169+312n+144n^2)>0.
$$

Para $f\ge10r$, o ganho é exatamente $G$. Em $r=32$ e $h=5$, são **1.163.168 produtos** por trio, independentemente do campo. A comparação com `P2` também é estritamente favorável à divisão linear para $b\le47$.

O mesmo argumento de subtração aceita qualquer número de saídas adicionais quando elas usam a mesma preparação, o maior corte exigido por elas é $f\ge8r$ e o custo posterior é idêntico entre as rotas. Se as expressões também compartilharem produtos intermediários depois de $U,B$, será preciso refazer a conta. O ensaio C++ mediu duas saídas.

[Compartilhar.lean](Compartilhar.lean) verifica a recorrência, a unicidade, a propriedade dos prefixos, a identidade em anel com unidade e as comparações das três rotas locais, inclusive a igualdade quando $f\ge10r$. O parâmetro `z` representa o dobro do custo comum posterior. O código Lean usa contagens dobradas para dispensar divisões em naturais. A dedução dos custos a partir do C++, o argumento dos graus e os tempos de execução ficam fora da formalização.
