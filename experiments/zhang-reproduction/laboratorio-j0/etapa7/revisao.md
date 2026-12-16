# Cota de grau por confluência e uma família que atinge o coeficiente

**Para um mesmo fator de limpeza em toda a soma, o grau projetado é no máximo $\lfloor 3(B_*-h_0)/4\rfloor$.** O coeficiente $3/4$ é ótimo quando a informação disponível consiste nos limites por coordenada e se usam as diferenças de abscissas para limpar cada termo. A prova usa a fórmula confluente do artigo. A família que mostra a otimalidade é uma soma formal de duas parcelas.

Conservamos as hipóteses de [divisores.md](divisores.md). Cada posição $\nu$ do produto tem peso $q_\nu=1$ em $W_v$ ou $q_\nu=b^2-1$ em $C_{b,v}$, com $b$ ímpar positivo. Há $h_0$ posições do tipo $W$. Os limites $|v_{\nu,i}|\le M_{\nu,i}$ valem para todos os termos. Escreva $H_\nu=\sum_i M_{\nu,i}$ e $B_*=\sum_\nu q_\nu H_\nu^2$. O multiplicador comum é $\prod_{i<j}(x_j-x_i)^{d_{ij}}$ com

$$
\max_{\text{termos}}r_{ij}\ \le\ d_{ij}\ \le\ \sum_\nu q_\nu M_{\nu,i} M_{\nu,j}.
$$

O máximo ignora produtos nulos. Os coeficientes externos da soma independem de $S$.

## 1. Peso com coeficientes racionais em S

Trabalhe na [família da seção 5](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L7-L42) com parâmetros finais e abscissas iniciais genéricos em característica zero. Para $f(S)\ne0$ racional use $\deg f=\deg\mathrm{num}(f)-\deg\mathrm{den}(f)$ e ponha $\deg0=-\infty$. Na base livre dos monômios $Y_I$ sem repetição use

$$
w\left(\sum_I f_I(S)Y_I\right)=\max_I\bigl(\deg f_I+2|I|\bigr).
$$

Esse peso é subaditivo para produtos e o peso de uma soma não excede o maior dos pesos. De fato, a substituição $Y_i^2=N_i-L_iY_i$ tem lado direito de peso no máximo 4. Multiplicar por uma função racional de $S$ soma seu grau ao peso. A projeção final substitui os $Y_I$ já reduzidos por constantes, logo não aumenta a cota.

Para $v\ne0$ ponha

$$
u=\|v\|_1,\quad Q=\|v\|_2^2,\quad z=\sum_i v_i,\quad
A(v)=Q-z^2/4,\quad
\kappa(u)=\begin{cases}1&u\text{ par},\\3/4&u\text{ ímpar}.\end{cases}
$$

**Lema.** $w(W_v)\le A(v)-\kappa(u)$.

Use o [determinante confluente da seção 3](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L30-L63). Os coeficientes locais $b_h$ na ordenada em $x_i+w'$ têm peso no máximo $2-h$. Para $h=0$ isso é imediato. Na recorrência, $Z_i/E_i$ pesa no máximo $-2$ pois $E_i=L_i^2+4N_i$ tem grau genérico 4. O coeficiente de índice $h$ em $N(x_i+w')$ pesa no máximo $3-h$ quando não nulo. Tanto $a_1 b_{h-1}$ quanto $b_j b_{h-j}$ pesam no máximo $4-h$ pela indução.

Em uma coluna de função $x^k$ ou $x^k y$ a linha de ordem $h$ custa no máximo $k-h$ ou $k+2-h$. Antes desse desconto os pesos das $u$ colunas são $0,1,2,2,3,3,\ldots$, com soma $u^2/4+u/2-\kappa(u)$. Somar as ordens das linhas dá $(Q-u)/2$. Os fatores externos em $Z_i$ repõem o dobro desse desconto. As diferenças de abscissas de mesmo sinal retiram $(u^2+z^2-2Q)/4$, pela separação das partes positiva e negativa de $v$. Portanto

$$
w(W_v)\le\frac{u^2}4+\frac u2-\kappa(u)
+\frac{Q-u}2-\frac{u^2+z^2-2Q}4=A(v)-\kappa(u).
$$

O índice zero dá $W_0=0$ e também satisfaz a desigualdade.

## 2. Quocientes

**Lema.** $w(C_{b,v})\le(b^2-1)A(v)$.

Em $X_v=x_1W_v^2-W_{v+e_1}W_{v-e_1}$, os dois índices deslocados trocam de paridade e $A(v+e_1)+A(v-e_1)=2A(v)+3/2$. Assim

| Paridade de $u$ | $w(X_v)$ no máximo | $w(W_v^2)$ no máximo |
|---|---:|---:|
| Par | $2A(v)$ | $2A(v)-2$ |
| Ímpar | $2A(v)-1/2$ | $2A(v)-3/2$ |

Para $\ell=(b^2-1)/2$ escreva $\psi_b(x)=\sum_{j=0}^\ell c_j x^j$. Temos duas cotas para $\deg_S c_j$.

- A [homogeneidade de Weierstrass](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L87-L99) dá $2(\ell-j)$.
- Aplique o primeiro lema em uma coluna com $x=SX$ e $X$ indeterminado. A prova usa apenas os graus em $S$ e $\deg E_1=4$, que ainda valem aqui. Como $W_{(b)}=\psi_b(SX)$ independe da ordenada, seu grau é $\max_j(\deg_S c_j+j)$. O lema dá $3(b^2-1)/4=3\ell/2$, logo $\deg_S c_j\le3\ell/2-j$.

Em $c_j X_v^j(W_v^2)^{\ell-j}$, a primeira cota compensa o desconto de $2(\ell-j)$ da linha par. A segunda compensa $j/2+3(\ell-j)/2$ da linha ímpar. O resultado segue da [fórmula regular](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L73-L87), sem dividir pelo valor de uma função de rede.

## 3. Soma com fator comum

Por posição, $Q\le (\|v\|_1^2+z^2)/2$ e $Q\le\|M_\nu\|_2^2$. O custo das diferenças é no máximo $\sum_\nu q_\nu(H_\nu^2-\|M_\nu\|_2^2)/2$. Portanto

$$
A(v)+\frac{H_\nu^2-\|M_\nu\|_2^2}{2}
\le\frac{H_\nu^2}{2}+\frac Q2-\frac{z^2}{4}\le \frac34H_\nu^2.
$$

Cada posição do tipo $W$ ainda desconta pelo menos $3/4$. Isso prova a cota anunciada. A [limpeza integral](divisores.md) assegura que os coeficientes reduzidos após a multiplicação são polinômios. A cota genérica sobre seus graus vale em toda especialização, mesmo quando o grau de $E_i$ cai, por anulação idêntica dos coeficientes superiores antes da substituição.

## 4. Por que o coeficiente não pode cair só com esses dados

Tome $m\ge2$ e os dois índices $(m,m)$ e $(m,-m)$. São da forma $v(t)=(m,mt)$ em $t^2=1$. Use uma posição $W$, logo $B_*=4m^2$, $h_0=1$. O menor expoente comum de $\delta=x_2-x_1$ é $m^2-1$ porque o primeiro termo tem exatamente esse polo na antidiagonal e o segundo já é regular.

Mostraremos que a projeção de $W_{(m,-m)}$ tem grau genérico $2m^2-1$, exatamente a cota do primeiro lema. No termo de peso máximo, só o coeficiente sem $Y_i$ pode chegar a esse grau após a projeção. Para testá-lo, ponha $T=1/S$, substitua $x$ por $\widehat x=T x$ e $y$ por $\widehat y=T^2 y$ como coordenadas reescaladas e tome $T=0$. A equação limite fica

$$
\widehat y(\widehat y+\alpha\widehat x)=0,\qquad
\alpha=a_1-1,\qquad X_i=x_i^{\rm final}-\xi_i .
$$

Escolha $\widehat y_i=0$ nas duas colunas. A avaliação nessa fibra seleciona o coeficiente sem ordenadas na parte de peso máximo. A especialização das séries locais é válida pois as derivadas na ordenada valem $\pm\alpha X_i\ne0$ genericamente. Na segunda coluna o sinal negativo do índice troca a ordenada pela outra raiz, $-\alpha\widehat x$. Em cada linha de ordem $h$, reescalar o incremento local por $T$ fornece exatamente o desconto de $h$ do primeiro lema.

O determinante líder tem núcleo formado pelos polinômios $P(\widehat x)+\widehat y R(\widehat x)$, $\deg P\le m$, $\deg R\le m-2$, que se anulam com multiplicidade $m$ nos dois ramos escolhidos. Ou seja,

$$
P(X)=c(X-X_1)^m,\qquad P(X)-\alpha X R(X)=c'(X-X_2)^m.
$$

Os coeficientes de grau $m$ dão $c=c'$. Em $X=0$ segue $c=0$ pois $X_1^m\ne X_2^m$ genericamente. Logo $P=R=0$. O determinante líder é não nulo e os fatores externos em $Z_i$ têm coeficientes líderes não nulos. Isso prova a igualdade de grau.

Já $W_{(m,m)}$ tem peso no máximo $m^2-1$ antes da limpeza. Não pode cancelar o termo dominante do outro índice. Com o fator mínimo a soma projetada tem grau $3m^2-2$, cuja razão por $B_*$ tende a $3/4$. Com o fator de expoente $m^2$ dado diretamente pelos limites por coordenada obtém-se $3m^2-1$, atingindo a cota inteira.

A otimalidade aqui diz respeito ao grau das somas formais sob as hipóteses acima. O argumento não estabelece quais dessas somas surgem nas consultas do algoritmo nem quantas operações são necessárias para avaliá-las. A [análise de custo](complexidade.md) trata dessas distinções.

## Controle finito

O [verificador independente](revisao.py) enumera os 6.560 vetores não nulos em $\{-4,\ldots,4\}^4$ e recalcula os custos das colunas, linhas e diferenças sem a fórmula fechada. Para $2\le m\le20$, forma a matriz de coeficientes no infinito sobre os inteiros. Nos pontos $X_1=1$, $X_2=2$ e $\alpha=3$ os valores absolutos dos determinantes foram $3^{m-1}(2^m-1)$. Com $X_2=-1$ os determinantes se anularam precisamente nos índices pares. Com $\alpha=0$ todos se anularam. Os dois controles ilustram a importância das hipóteses genéricas. Execute `python3 -IBS revisao.py` nesta pasta.

## 5. O que foi formalizado

O arquivo [Grau.lean](Grau.lean) verifica a aritmética da seção 3 a partir de duas hipóteses externas. Escrevendo $g$ para o grau de uma parcela não nula e $d=\sum d_{ij}$, as hipóteses são

$$
d\le \sum_\nu q_\nu \sum_{i<j}M_{\nu,i}M_{\nu,j},
\qquad
4g\le \sum_\nu q_\nu(4Q_\nu-z_\nu^2)-3h_0+4d.
$$

A primeira vem da escolha dos expoentes. A segunda usa a demonstração de confluência e quocientes das seções 1 e 2. O teorema `Grau.grau_refinado` formaliza a conclusão com piso inteiro. A geometria dos divisores, o determinante e o argumento de otimalidade permanecem provas escritas. Para os controles numéricos com pontos de reserva, veja [verificacao.md](verificacao.md).
