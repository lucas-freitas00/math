# Previsões A3 antes da enumeração

1. Com um conjunto de $m$ nós compartilhado por $d$ intervalos, o número de folhas é $N_f N_G m$. Um nó independente por intervalo daria $N_f N_G m^d$. A árvore com $D$ pedidos por chamada e custo inicial $D$ por amostra custa $T+D(T+D^2)$ quando todos os limites são atingidos.
2. Seja $G_s$ o número de pontos aceitos por uma máscara não nula de grau até $e$ numa grade de $r$ eixos de lado $s$. Para $h=s-e\ge1$, $G_s\ge h s^{r-1}$. Com o fator $x_1x_2$ e $r\ge2$, a cota melhora para $(h+1)(s-1)s^{r-2}$ e vale também em $h=0$. Em ambos os casos, passar de $s$ a $s+1$ em grades aninhadas acrescenta no máximo $(s+1)^r-s^r$ pontos aceitos.
3. A segunda cota é atingida por $x_1x_2\prod_{j=1}^{e-2}(x_1-j)$ em $\{0,\ldots,s-1\}^r$. Quando $r=2$ e $h=1$, a razão de contagens aceitas é $3s/[2(s-1)]$, embora a razão de pontos da grade inteira tenda a um.

O fator da grade estrutural pode mudar um custo finito. Mantidas as demais estimativas de Kiltz v1, ele não altera o coeficiente principal 2 do majorante.
