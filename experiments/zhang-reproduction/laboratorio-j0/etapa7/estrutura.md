# O cancelamento sobrevive à mudança de colunas?

**Pode surgir um polo de ordem $Y^2+33$ já com três colunas.** O exemplo abaixo obedece à decomposição algébrica da seção 4 e à projeção da seção 5. A soma original é de posto um. Sua expressão em três colunas coincide com a original no ponto final, mas pode ter um polo durante a deformação. Isso impede deduzir uma cota uniforme $o(Y^2)$ para a ordem desses polos só das identidades de produtos e da soma telescópica.

Trabalhamos com índices fixos e a cadeia formal. Não impomos a regra que relaciona $Y$ ao tamanho do corpo nem a seleção de consultas da seção 4. A família não prova que uma execução completa encontre tais parcelas, que todas as escolhas de parâmetros tenham o polo ou que o tempo tenha um limite inferior quadrático.

## Uma identidade para cada parcela

Para $Q(w)=ww^\mathsf{T}$, associe a um produto a matriz $G$ obtida somando $Q(w)$ por fator $W_w$ e $(b^2-1)Q(w)$ por fator $C_{b,w}$. A entrada fora da diagonal dá a soma bruta dos expoentes para o par de colunas. Para obter ordens de polo ainda se aplicam as [correções por índices excepcionais](divisores.md). Em uma soma, polos da mesma ordem podem se cancelar. Um polo de ordem estritamente maior em uma única parcela sobrevive.

Na [soma telescópica](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L106-L128) ponha $H_i=A_i v+e$. A parcela de índice $j$ tem matriz

$$
G_j=(b_j^2-1)Q(v)+Q(H_j+H_{j+1})
 +2\sum_{i\ne j,j+1}Q(H_i)
 =2\sum_{i=0}^t Q(H_i)-Q(v).
$$

De fato, $H_{j+1}-H_j=b_jv$ e $Q(a+b)+Q(a-b)=2Q(a)+2Q(b)$. A matriz bruta independe de $j$ e coincide com a do produto final do telescópio.

## De onde vem a diferença

Considere a [expansão sem transportes e a composição dos quocientes](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L73-L109). Para $b_j=cY^h$, escolha vetores $z_r$ com $Tz_r=Y^r v$ e representantes $\widetilde H_i$ aditivos, de modo que $\widetilde H_{j+1}-\widetilde H_j=c z_h$. Represente também a soma dos extremos pela soma dos representantes. A composição do quociente contribui

$$
(c^2-1)Q(z_h)+(Y^2-1)\sum_{r<h}Q(z_r).
$$

O mesmo cálculo pelo paralelogramo dá

$$
\widetilde G_j=2\sum_i Q(\widetilde H_i)-Q(z_0)
 +\sum_{r<h}\left(Y^2 Q(z_r)-Q(z_{r+1})\right).
$$

O último somatório desaparece ao formar $T\widetilde G_jT^\mathsf{T}$. Entretanto, as colunas deformadas na [seção 5](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L13-L42) têm abscissas lineares em $S$. As relações das colunas no destino não são exigidas ao longo da deformação. Os fatores externos da mudança de colunas permanecem constantes.

## Três colunas e um polo único

Tome $Y\ge5$ ímpar, $M=Y+2$ e $v=Y+1$ em posto um. A cadeia $0,1,2,Y+2$ usa a divisão do algarismo 2 em $1+1$. Para $T=(1,Y,Y^2)$ temos $z_0=(1,1,0)$, $z_1=(0,1,1)$ e os representantes dos extremos são

$$
(1,0,0),\quad (2,1,0),\quad (3,2,0),\quad (3,3,1).
$$

A expansão de $v$ tem dois algarismos 1. Se $Y=B^g$, basta considerar as posições $0,g,2g$ e omitir as colunas de coeficiente zero. O exemplo usa as três colunas indicadas sem deslocamentos. Nenhuma hipótese exige que essa escolha seja a única ou a preferida em uma execução.

Na antidiagonal $R_2=-R_1$ os expoentes são $33,33,Y^2+33$. A última parcela, suprimindo a constante externa, é

$$
C_{Y,(1,1,0)}\,W_{(6,5,1)}\,W_{(2,1,0)}^2 .
$$

Considere uma curva final lisa em característica zero ou de característica ímpar coprima com $Y(Y+2)$, com um ponto $P$ de ordem $M$ sobre o fecho algébrico. As colunas $P,[Y]P,[Y^2]P$ são $P,-2P,4P$, distintas até sinal, finitas e sem torção de ordem 2. Assim, todas as bases $W_{t_i}$ e $W_{t_i+t_j}$ dos fatores externos $\mathcal J$ são não nulas. Além disso $[v]P=-P$, de modo que no destino a soma vale zero pela identidade do telescópio.

### Coeficiente principal durante a deformação

Escreva $\delta=x_2(S)-x_1(S)$ e suponha que em $S_*$ a curva é lisa, $x_1=x_2=X$, $x_3=X_3\ne X$ e todas as ordenadas são simples. A raiz de $\delta$ é simples, pois as abscissas finais são distintas. No ramo oposto escreva $Z=2Y_1+L(X)$, $Y_2=-Y_1-L(X)$, $E=Z^2=L(X)^2+4N(X)$, com os coeficientes tomados em $S_*$. A tabela dá o valor de $\delta^d$ vezes cada fator em $S_*$.

| Fator | $d$ | Valor |
|---|---:|---:|
| $C_{Y,(1,1,0)}$ | $Y^2-1$ | $Y E^{(Y^2-1)/2}$ |
| $W_{(6,5,1)}$ | 30 | $Z^{30}/(X-X_3)^5$ |
| $W_{(2,1,0)}$ | 2 | $-Z^2$ |

Para a primeira linha, $W_{(1,1,0)}=1$ e o [quociente](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L74-L99) é $\psi_Y(x(R_1+R_2))$. A inclinação da secante tem termo principal $-Z/\delta$. Logo $\delta^2x(R_1+R_2)$ tem valor $E$. O coeficiente líder de $\psi_Y$ é $Y$.

As duas linhas restantes seguem do [determinante confluente](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L31-L48). Para a segunda, escreva $A_i=(x-X)^i$ e $B_i=A_i y$. Intercale os pares de colunas $A_i,B_i$ para $0\le i<5$, seguidos de $A_5,A_6$. Intercale também as primeiras cinco linhas de cada um dos dois primeiros pontos. As 5 trocas de colunas e 15 trocas de linhas preservam juntas o sinal. O determinante triangular por blocos vale $(-Z)^5(X_3-X)^6$. O prefator é $Z^{15}(-Z)^{10}$ e o denominador restante é $(X_3-X)^{11}$. Para a terceira linha, o determinante de ordem 3 vale $-Z$ e o prefator é $Z$.

Ponha $m=Y^2+33$. Como $m$ é par, os quatro ramos opostos têm o mesmo coeficiente $Y E^{m/2}/(X-X_3)^5$. Nos outros quatro, $R_1=R_2$ e $2R_1$ é finito. O quociente é regular e os fatores restantes têm denominadores de ordem total no máximo 34. Essas parcelas não contribuem à ordem $m$.

### Projeção nas ordenadas finais

Sejam $r,r'$ as raízes da equação de ordenada em $X$ e $y_1,y_2$ as ordenadas finais fixas. Os pesos das duas escolhas na terceira coluna somam 1. Para as duas primeiras colunas, o peso total dos ramos opostos é

$$
\frac{(y_1-r')(y_2-r)+(y_1-r)(y_2-r')}{(r-r')(r'-r)}
=\frac{2N(X)-L(X)(y_1+y_2)-2y_1y_2}{E}.
$$

O numerador tem termo líder $2X^3$. Por isso o polo de ordem $m$ persiste para parâmetros genéricos. Com efeito, fixe $S_*\ne0,1$ liso. Escolha $X,X_3$ evitando o conjunto excepcional e recupere $\xi_i$ por $x_i(S_*)=(1-S_*)\xi_i+S_*x_i(1)$. As duas primeiras $\xi_i$ são distintas automaticamente. Pode-se evitar coincidências com a terceira e os valores $0,-1/4$. Sobre o fecho algébrico cada $\xi_i$ assim escolhido admite $u_i$ com $\xi_i=u_i/(1-u_i)^2$ nas condições do texto. Não se afirma que toda escolha sobre um corpo finito funcione.

O polo força uma potência pelo menos $m$ de $\delta$ em qualquer denominador polinomial comum dessa projeção racional. Isso diz respeito à ordem local de um denominador. O grau do numerador depois da limpeza, a quantidade de operações e o tempo da máquina são questões distintas.

## Controle finito

Em $\mathbb F_{13}$ use $y^2=x^3+7$, $P=(7,5)$, $M=7$, $Y=5$. O grupo tem 7 pontos. As três colunas são $(7,5),(8,8),(11,5)$. Aqui $m=58$. O [verificador](estrutura.py) usa determinantes de ordens 3, 10 e 12. Para o de ordem 10 calcula $W_{(5,5,0)}$ pela primeira derivada do determinante no segundo bloco, pois o denominador tem expoente 25 e uma potência cancela. As quatro primeiras linhas derivadas repetem a linha seguinte até escalar. A última fornece 5 vezes o coeficiente de ordem 5. A variação de outros parâmetros não afeta o termo líder porque o determinante se anula identicamente na antidiagonal.

| $u$ | $S_*$ | $X$ | $X_3$ | Coeficiente de ramo | Peso total | Coeficiente projetado |
|---|---:|---:|---:|---:|---:|---:|
| $(2,5,3)$ | 10 | 0 | 9 | 8 | 1 | 8 |
| $(5,2,3)$ | 6 | 12 | 7 | 12 | 2 | 11 |
| $(6,3,5)$ | 4 | 7 | 0 | 10 | 0 | 0 |

Os coeficientes usam $\delta$ como parâmetro local e omitem a constante externa não nula. No terceiro caso a projeção cancela o termo líder, sem garantir que o polo inteiro desapareça. Execute `python3 -IBS estrutura.py` nesta pasta para reproduzir a tabela.
