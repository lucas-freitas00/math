# Quando o produto inteiro perde os denominadores?

A [identidade da sexta rodada](../etapa6/interpolacao.md) pertence a uma família infinita. Para $U=W_{(2,-1,0)}$ e $W=W_{(1,1,-1)}$, o produto $U^rW^k$ é regular nas colunas afins independentes exatamente quando $k\le 2r$. Assim $UW^2$ ainda é regular e $UW^3$ já apresenta um polo simples. A regra abaixo inclui outros índices, multiplicidades e os quocientes de Zhang.

De fato, para o par $(1,2)$ o índice de $U$ contribui $-2$ e o de $W$ contribui $1$. Nos pares $(1,3)$ e $(2,3)$ o primeiro contribui zero e o segundo, $-1$. O teste geral permite ler essas contribuições nos próprios índices.

O ponto de partida é o divisor das funções de rede elíptica de [Stange, §4.3, teorema 4.6](https://arxiv.org/pdf/0710.1316#page=24). Usamos a [normalização da seção 3](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L1-L27) de Zhang. A análise a seguir é uma dedução dessas fórmulas. Não reivindicamos prioridade.

## Critério universal

Sejam $B=\mathbb Z[a_1,a_2,a_3,a_4,a_6]$, $L(X)=a_1X+a_3$ e $N(X)=X^3+a_2X^2+a_4X+a_6$. Em $B[x_1,\ldots,x_s]$ adjunte cada $y_i$ sujeito a $y_i^2+L(x_i)y_i=N(x_i)$. O anel resultante $\mathcal A$ é livre sobre o anel dos coeficientes e abscissas, com base nos monômios $y_I=\prod_{i\in I}y_i$.

Considere um produto finito $F$ de fatores $W_v$ e $C_{b,v}$, com $b$ positivo ímpar e $v\in\mathbb Z^s$. Conte fatores repetidos com multiplicidade. Um fator $W_0$ torna o produto zero. Remova cada $C_{b,0}=b$ guardando a constante, como permite a [fórmula regular do quociente](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L73-L87). Para os fatores restantes de índice não nulo, escreva

| Fator $\nu$ de índice $v$ | $q_\nu$ | $c_{\nu,ij}$ |
|---|---:|---|
| $W_v$ | $1$ | $1$ se $v=m(e_i+e_j)$ para algum $m\ne 0$, e $0$ nos demais casos |
| $C_{b,v}$ | $b^2-1$ | $0$ |

Defina, para $i<j$,

$$
h_{ij}=\sum_\nu \bigl(q_\nu v_{\nu,i}v_{\nu,j}-c_{\nu,ij}\bigr),
\qquad r_{ij}=\max(0,h_{ij}),\qquad \delta_{ij}=x_j-x_i .
$$

**Teorema.** Para expoentes inteiros $d_{ij}\ge0$ e $F$ não nulo,

$$
F\prod_{i<j}\delta_{ij}^{d_{ij}}\in\mathcal A
\quad\Longleftrightarrow\quad d_{ij}\ge r_{ij}\quad\text{para todo }i<j.
$$

Em particular, o teste de regularidade de $F$ é $h_{ij}\le0$ para todos os pares. É essencial somar antes de tomar a parte positiva. O menor expoente da potência comum do $D$ de Zhang é $\max_{i<j}r_{ij}$, com máximo vazio zero. Os fatores $E_i=(2y_i+L(x_i))^2$ são dispensáveis para esta questão de regularidade. Isso não elimina as hipóteses de invertibilidade usadas nas séries do artigo.

## Prova pela ordem do polo

Trabalhe primeiro sobre o corpo de frações de $B$ na potência $s$ da curva lisa sem o ponto $O$ em cada coluna. Escreva $R_i=(x_i,y_i)$, $\mu_v(R)=\sum_i[v_i]R_i$ e $H_{ij}=\{R_i+R_j=O\}$. Na parte afim temos

$$
\operatorname{div}(W_v)=\mu_v^*[O]-\sum_{i<j}v_i v_j H_{ij}.
$$

Os termos onde uma coluna vale $O$ desapareceram. A mesma fórmula segue da expressão sigma de Zhang, pois os zeros de sigma são simples. Em $H_{ij}$ as demais colunas são livres e $R_j=-R_i$. Assim $\mu_v$ é identicamente zero ali exatamente quando $v=m(e_i+e_j)$. Nesse caso a ordem do primeiro termo em $H_{ij}$ é 1, pois em característica zero $[m]$ é separável e a soma das duas colunas é uma projeção após mudança de coordenadas no grupo. Isso explica a correção $c_{\nu,ij}$. Por exemplo, $W_{e_i+e_j}=1$ não tem polo.

Para $v\ne0$, use a identidade de funções racionais $W_{bv}=W_v C_{b,v}$. As duas correções se anulam por subtração. Fora das antidiagonais o termo adicional no divisor do quociente é efetivo, pois $\mu_v^*([b]^*[O]-[O])$ o é. Assim o único polo possível de $F$ em cada $H_{ij}$ tem ordem dada pela parte positiva de $h_{ij}$.

A função $\delta_{ij}$ se anula na diagonal e na antidiagonal, com multiplicidade um em seus pontos genéricos, pois a projeção $x$ é separável e não ramificada genericamente. Nenhum outro par contribui em $H_{ij}$. Isso prova a necessidade. Para a suficiência, não restam polos em codimensão um e a potência afim lisa é normal. Aplica-se o [lema 10.157.6 do Stacks Project](https://stacks.math.columbia.edu/tag/031T).

### Descida ao anel inteiro

Pelo determinante confluente e pela expressão regular do quociente, o produto está em $\mathcal A[1/D]$. O polinômio $D$ é primitivo em $B[x_1,\ldots,x_s]$. De fato, em $E_i$ o coeficiente de $x_i^3$ é $4$ e o de $x_i^2$ é $a_1^2+4a_2$, sem fator comum não invertível. As diferenças são primitivas e o produto conserva a propriedade.

Escreva $F\prod\delta_{ij}^{d_{ij}}$ na base $y_I$ com coeficientes $g_I/D^N$, $g_I\in B[x_1,\ldots,x_s]$. A regularidade na fibra genérica mostra que $D^N$ divide cada $g_I$ sobre $\operatorname{Frac}(B)$. Pelo lema de Gauss em $B$, que é fatorial, a divisão é exata no próprio anel polinomial. Isso conclui a prova, inclusive sobre $\mathbb Z$.

### Especialização e característica positiva

A expressão integral fornece uma limpeza **suficiente** sob qualquer substituição, com a igualdade original onde as frações estão definidas. Ao restringir as colunas a uma trajetória de uma variável, a minimalidade pode se perder.

Há ainda uma versão exata para colunas independentes de uma curva lisa fixa. Defina $\lambda_E(m)$ como a ordem em $O$ de $t\circ[m]$, para $t$ parâmetro local em $O$ e $m\ne0$. Para $v=m(e_i+e_j)$ substitua o $c_{\nu,ij}$ da tabela por

- $\lambda_E(m)$ em $W_v$,
- $\lambda_E(bm)-\lambda_E(m)$ em $C_{b,v}$.

Mantenha zero em todos os outros casos. Se uma constante $C_{b,0}$ se anular na especialização, trate o produto zero à parte. Para característica que não divide $bm$, as duas correções coincidem com as da tabela. Em geral, $\lambda_E(bm)=\lambda_E(b)\lambda_E(m)$ por composição de parâmetros locais.

Para justificar a restrição do divisor, trabalhe sobre a base universal com discriminante invertido. O espaço total é regular por suavidade sobre uma base regular. A igualdade de divisores na fibra genérica já controla todas as componentes que dominam a base. Uma possível componente vertical de codimensão um seria o fecho da fibra sobre o ponto genérico de um divisor da base, por planura e integridade geométrica das fibras. Nessa fibra, $D$ é não nulo genericamente, inclusive em característica 2, pois $a_1=a_3=0$ daria singularidade nessa característica. Para $v\ne0$, $\mu_v$ não é constante em nenhuma curva lisa, já que uma de suas restrições é uma multiplicação por inteiro não nulo. O [critério do determinante](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L56-L63) garante que $W_v$ é uma unidade no ponto genérico dessa fibra. Portanto nenhum lado tem componente vertical. A igualdade vale localmente até uma unidade e [restringe-se às fibras lisas](https://stacks.math.columbia.edu/tag/02OO), pois nenhum dos divisores contém a fibra inteira. A mesma análise em $H_{ij}$ agora conta $\lambda_E(m)$ no lugar de 1. A diagonal e a antidiagonal continuam distintas genericamente.

Um exemplo concreto da mudança de multiplicidade ocorre em $y^2+y=x^3$ sobre $\mathbb F_2$. A reta tangente tem inclinação $x^2$, logo $x([2]P)=x(P)^4$ pela terceira interseção com a cúbica. Como $x$ tem polo duplo em $O$, segue $\lambda_E(2)=4$. Para $v=(2,2)$ o expoente universal é $4-1=3$, mas nessa curva cai a $4-4=0$.

## Consequência para o grau de um produto

Usemos os pesos usuais de Weierstrass $2$ em $x$, $3$ em $y$ e $i$ em $a_i$. São diferentes dos pesos que Zhang usa para limitar o custo do determinante. Seja

$$
D_v=\sum_i v_i^2-\sum_{i<j}v_iv_j.
$$

O peso homogêneo de $W_v$ é $D_v-1$. Na [fórmula confluente](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L30-L48), as colunas têm pesos $0,2,3,\ldots,u$ para $u=\sum_i|v_i|$. A linha de ordem $h$ retira $2h$ e o fator exterior em $Z_i$ repõe $3h$. A divisão pelas diferenças subtrai $2|v_i v_j|$ por par de mesmo sinal. A soma dá $D_v-1$. Logo $C_{b,v}$ tem peso $(b^2-1)D_v$.

Ao multiplicar pelos fatores mínimos $\delta_{ij}^{r_{ij}}$, o peso passa a

$$
T=\sum_\nu q_\nu\|v_\nu\|_2^2
  -\#\{\nu\text{ do tipo }W\}
  -\sum_{\nu,i<j}c_{\nu,ij}+\sum_{i<j}|h_{ij}|.
$$

Isso usa $2\max(0,h)-h=|h|$. Em particular $T\le\sum_\nu q_\nu\|v_\nu\|_1^2$, pois em um par corrigido $m^2-1\ge0$. A redução quadrática das ordenadas preserva a homogeneidade.

Considere a [família da seção 5](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L8-L41) em característica zero com parâmetros finais $a_i,x_j$ algebricamente independentes e abscissas iniciais fixas. Seja $G$ a projeção nas ordenadas finais do produto já limpo. Então

$$
\max\!\left(0,\left\lceil\frac{T-3s}{4}\right\rceil\right)\le\deg_S G\le T.
$$

De fato, o coeficiente de $y_I$ na base reduzida tem peso $T-3|I|$ quando não nulo. O grau em $S$ de um monômio nesse coeficiente é seu peso com $2$ em $a_6$ e $1$ em todas as demais variáveis da base. Cada peso de Weierstrass na base fica entre uma e quatro vezes esse novo peso. Os termos de maior grau não se cancelam genericamente. Seus coeficientes líderes são monômios distintos nas variáveis independentes $a_1-1,a_2,a_3,a_4,a_6-1,x_j-\xi_j$. As ordenadas finais $y_I$ são linearmente independentes sobre o corpo das abscissas e dos coeficientes pela base livre e integridade genérica. Isso prova as desigualdades. A cota superior subsiste por especialização da mesma expressão integral.

Por exemplo, $W_{(m,-1)}$ com $m\ge1$ já é regular e tem $T=m^2+m$. Portanto, mesmo sem denominadores, o grau genérico de um produto pode crescer quadraticamente. Para $UW$, $T=9$ é só uma cota superior. A identidade explícita da sexta rodada dá a cota mais forte de 6.

## Um fator comum para vários termos

Suponha que a posição $\nu$ de cada produto tenha um mesmo tipo e $q_\nu$, e que $|v_{\nu,i}|\le M_{\nu,i}$ em todos os termos. Escreva $H_\nu=\sum_i M_{\nu,i}$ e $B_*=\sum_\nu q_\nu H_\nu^2$. O [fim da seção 4](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L100-L109) dá limites por coordenada somando os módulos de coeficientes de formas afins vezes os limites de suas variáveis.

Para limpar os produtos individualmente com o mesmo fator, basta usar

$$
d_{ij}=\sum_\nu q_\nu M_{\nu,i}M_{\nu,j}
$$

com limites inteiros não negativos, ou tomar o máximo de $r_{ij}$ entre os termos. Com $h_0$ fatores $W$, vale a cota uniforme

$$
\boxed{\deg_S G\le B_*-h_0}
$$

para cada termo projetado e para a soma com coeficientes constantes em $S$. Termos identicamente nulos dispensam a estimativa. Se $H_\nu\le H_W$ nas posições $W$ e $H_\nu\le H_C$ nas posições $C$, então

$$
B_*\le h_0H_W^2+H_C^2\sum_{\nu\text{ de tipo } C}(b_\nu^2-1)
\le h_0H_W^2+(H_C+2)^2\sum_{\nu\text{ de tipo } C} b_\nu^2=e_0.
$$

**Prova.** Primeiro limpe o produto com os expoentes mínimos $r_{ij}$. O peso de Weierstrass limita seu grau em $S$ por $\sum_\nu q_\nu D_{v_\nu}-h_0+2\sum_{i<j}r_{ij}$. Os fatores excedentes $\delta_{ij}^{d_{ij}-r_{ij}}$ ficam fora da projeção por linearidade sobre o anel da base. Como $\delta_{ij}$ é linear em $S$, cada cópia excedente custa no máximo um grau. Portanto

$$
\deg_S G\le \sum_\nu q_\nu D_{v_\nu}-h_0+\sum_{i<j}(r_{ij}+d_{ij}).
$$

Ponha $R_{ij}=\sum_\nu q_\nu v_{\nu,i}v_{\nu,j}$ e $\bar d_{ij}=\sum_\nu q_\nu M_{\nu,i}M_{\nu,j}$. Então $|R_{ij}|\le\bar d_{ij}$ e $r_{ij}\le\max(0,R_{ij})$, pois as correções na tabela são não negativas. Logo $r_{ij}-R_{ij}\le\bar d_{ij}$. Usando $d_{ij}\le\bar d_{ij}$ e a expressão de $D_v$, segue

$$
\begin{aligned}
\deg_S G+h_0
&\le\sum_\nu q_\nu\|v_\nu\|_2^2+\sum_{i<j}(r_{ij}-R_{ij}+d_{ij})\\
&\le\sum_\nu q_\nu\|M_\nu\|_2^2+2\sum_{i<j}\bar d_{ij}=B_*.
\end{aligned}
$$

O argumento permite que uma posição de tipo $C$ tenha índice zero em certos termos, pois o fator é então constante e $D_0=0$. A soma pode ter cancelamentos adicionais. Esta é uma cota algébrica de grau. Não se deduz daqui que as demais condições sobre $K$ na seção 5 sejam dispensáveis, nem um limite inferior de tempo para o algoritmo.
