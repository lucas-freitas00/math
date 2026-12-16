# Como eliminar a terceira ordenada antes da potência

A [segunda saída da etapa 9](../etapa9/matematica.md) permite calcular apenas quatro potências de $U$, uma por par de ramos das duas primeiras ordenadas. Podemos ir além e eliminar os ramos da terceira ordenada na segunda saída. A correção essencial é o resíduo $R$ da equação da curva no valor final $y_3$.

[Prova dos momentos e das fórmulas curtas](Projecao.lean) · [Troca da ordem das projeções](Cadeias.lean)

## A projeção é linear

Usamos $Y_i^2+L_iY_i=N_i$, com $L_i=a_1x_i$ e $N_i=x_i^3+a_6$. Na terceira coluna, escreva $L=L_3$, $N=N_3$, $y=y_3$ e $X=Y_1+L$. Assim $M_3=X+Y_3$. Os símbolos $Y_i$ são variáveis da família e os $y_i$ são as ordenadas finais constantes.

Se $p,m$ são as duas raízes em séries e $w$ satisfaz $m+w(p-m)=y$, a projeção na terceira variável é

$$
\Phi_3(G)=G(m)+w\big(G(p)-G(m)\big).
$$

Ela fixa os coeficientes independentes de $Y_3$ e envia $Y_3$ em $y$. Como a relação é mônica de grau 2, isso equivale a reduzir primeiro à forma afim em $Y_3$ e só então substituir $Y_3$ por $y$. No painel, $p-m$ é invertível na origem. As identidades do [Lean](Projecao.lean) requerem apenas que $p,m$ satisfaçam a equação e que o peso interpole $y$.

Ponha $H_j=\Phi_3(M_3^j)$, $H=X+y$ e $R=N-Ly-y^2$. Então

$$
H_0=1,\qquad H_1=H,\qquad H_2=H^2+R,\qquad
H_3=H^3+R(3X+y-L).
$$

De fato, para cada raiz $z$,

$$
(X+z)^2=(2X-L)(X+z)+(N+LX-X^2).
$$

Multiplicando por $(X+z)^j$ antes da projeção obtemos $H_{j+2}=(2X-L)H_{j+1}+(N+LX-X^2)H_j$. A recorrência produz as três fórmulas e também $H_3=H_2H_1+R(2X-L)$.

## Aplicação à segunda saída

Na família do ensaio, $B=\delta M_3+\eta(Y_2-Y_1)$, $t\in\{1,2\}$ e $e\in\{0,1\}$. Defina

$$
G_{t,0}=H_t,\qquad G_{t,1}=\delta H_{t+1}+\eta(Y_2-Y_1)H_t.
$$

O fator $U^s$ é constante em $Y_3$ e os pesos das três colunas são independentes. Assim

$$
C_f=\Phi_y(U^sM_3^tB^e)=\Phi_{12}(U^s G_{t,e}).
$$

Bastam duas avaliações dos momentos necessários, uma por ramo de $Y_1$. Depois há um produto de $U^s$ por $G_{t,e}$ em cada um dos quatro ramos restantes e três interpolações binárias em $Y_1,Y_2$. Os oito ramos da primeira saída podem continuar sendo necessários. A reorganização da segunda saída não elimina o custo de preparar a terceira coluna quando a primeira ainda depende dela.

### Momentos com coeficientes curtos

Os três momentos são afins em $Y_1$ depois de usar $Y_1^2=N_1-L_1Y_1$. Com $J=L_3+y_3$, $C=J^2+R+N_1$ e $D=2J-L_1$,

$$
\begin{aligned}
H_1 &= J+Y_1,\\
H_2 &= C+D Y_1,\\
H_3 &= C J+D N_1+R L_3
       +\big(C+D(J-L_1)+2R\big)Y_1.
\end{aligned}
$$

No painel, $J,D,L_i$ têm grau no máximo 2, $R,N_i$ têm grau no máximo 3 e $C$ tem grau no máximo 4 em $S$. Logo os coeficientes constante e linear de $H_3$ têm graus no máximo 6 e 4. Basta preparar esses polinômios uma vez por trio e multiplicar as séries de $Y_1$ por coeficientes de tamanho limitado. Para $t=1,e=0$ basta $H_1$. Para $t=2,e=0$ basta $H_2$.

### Uma identidade adicional para o ramo com B

Quando $e=1$, outra forma de calcular o termo misto usa o $U$ já disponível. Seja $F=3x_1^2$ e $d=Y_2-Y_1$. Expandir $U=(2Y_1+L_1)(Y_1+Y_2+L_2)+\delta(F-a_1Y_1)$ e usar $L_2=L_1+\delta a_1$ dá

$$
2dY_1=U-4N_1+(2L_1-L_2)Y_1-L_1Y_2-L_1L_2-\delta F.
$$

Se $H_t=C_t+D_tY_1$, então $dH_t=C_td+(D_t/2)(2dY_1)$. O corpo do painel tem característica ímpar, portanto $2$ é invertível. Essa identidade permite substituir uma multiplicação de duas séries densas por uma combinação de fatores curtos. Os lemas `duplo_exato` e `produto_afim` demonstram a igualdade. O benefício no relógio depende da implementação.

## Por que substituir a ordenada diretamente pode dar errado

O resíduo $R$ é zero em $S=1$, pois o ponto final pertence à curva. Em outro valor de $S$, a igualdade $H_2=H^2$ vale exatamente quando $R=0$ no anel em uso. Nos quatro casos, a diferença entre a projeção correta $G_{t,e}$ e a substituição direta na expressão original é

| $t$ | $e$ | Diferença antes do fator $U^s$ |
|---:|---:|---|
| 1 | 0 | $0$ |
| 2 | 0 | $R$ |
| 1 | 1 | $\delta R$ |
| 2 | 1 | $R\big(\delta(3X+y-L)+\eta(Y_2-Y_1)\big)$ |

No último caso, a diferença pode desaparecer por fatores adicionais. Mesmo um erro local não nulo pode sumir depois de projetar nas outras duas colunas.

**Exemplo em $\mathbb F_{3511}$.** Use a [primeira linha de dados](../etapa8/registros/curvas.csv) e $S=0$. Então $(x_1,x_2,x_3)=(2,2634,1951)$ e $(y_1,y_2,y_3)=(2150,3254,1910)$. Em cada coluna, o peso é $(y_i-m_i)/(p_i-m_i)$.

| Coluna | Raiz $p_i$ | Raiz $m_i$ | Peso $w_i$ |
|---:|---:|---:|---:|
| 1 | 2 | 3507 | 359 |
| 2 | 1317 | 3071 | 122 |
| 3 | 2080 | 2991 | 1986 |

Temos $R=2313$. No ramo $Y_1=2$, $H_1=352$ e $H_2=3332$, enquanto $H_1^2=1019$. Com $s=1,t=2,e=0$, o erro sobrevive até a saída. O valor de $C_8$ calculado pelos oito ramos ou pelos momentos é **865**. A substituição direta produz **252**. A diferença é $R\Phi_{12}(U)=2313\cdot1966\equiv613\pmod{3511}$.

## Truncamento e alcance

Os argumentos valem no anel $\mathbb F_p[S]/(S^{f+1})$. Termos de grau maior que $f$ formam um ideal. Somas e produtos não conseguem trazê-los de volta aos graus inferiores. A interpolação usa inversos de séries com termo constante não nulo, que também respeitam a redução de precisão. Não há divisão por $S$ na eliminação da terceira ordenada.

Os ramos individuais podem ter termos acima do corte. A garantia de que $f$ basta para a saída completa vem da [prova de grau](../etapa9/matematica.md). A avaliação em $S=1$ só é feita no polinômio final reconstruído. Avaliar séries intermediárias truncadas em $S=1$ poderia produzir outro resultado.

Execute `lean -j2 -DwarningAsError=true ../etapa10/Projecao.lean` na pasta `laboratorio-j0/lean`. As 16 declarações conferem a álgebra de anel indicada. A nota sobre truncamento, a contagem de trabalho e o exemplo numérico são verificações separadas.
