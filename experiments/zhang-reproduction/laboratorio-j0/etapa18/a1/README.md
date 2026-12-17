# A1 · Divisões e precisão das séries nas §§13–14

**Se $H(0)=0$, o cálculo de $[t^j](H^{D_1}R)$ até $j=K_0$ exige inverter $H$ no anel truncado?**

**Não.** A §13.2 elimina o denominador antes de truncar. Para justificar a identidade racional, $H$ precisa ser uma série não nula. A passagem aos coeficientes exige ainda a cota de grau da Proposição 9.1, unidades em todos os ramos e controle dos polos. Sob essas hipóteses, a precisão indicada é suficiente.

A fonte é a [versão 1 de Eike Kiltz](https://hexagonmath.org/2612.03048v1), conferida no [original em LaTeX](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex) e no [PDF, pp. 19–24](https://hexagonmath.org/pdf/2612.03048v1#page=19). Aqui $H$ designa o denominador estrutural de (10.4).

## O que precisa ser invertível

Na §14.1, $\mathcal A$ é uma álgebra finita étale sobre $K_{\rm cyc}$, um corpo de característica zero. Após estender os escalares a um fecho algébrico, vê-se um produto de corpos, um por ramo geométrico da tupla de cartas. Uma série $L$ é unidade em $\mathcal A[[t]]$ ou em $\mathcal A[t]/(t^{K_1+1})$ exatamente quando $L(0)$ é unidade em $\mathcal A$. A necessidade segue ao reduzir módulo $t$. A suficiência segue da série geométrica após extrair $L(0)$. Em particular, o termo constante precisa ser não nulo **em cada componente**.

| Expressão | Justificativa e limite |
| --- | --- |
| Coordenadas $X_i$ e incógnitas $V_{ia}$ | O [Lema 12.1](https://hexagonmath.org/pdf/2612.03048v1#page=19) remove a potência comum de $t$ da coluna. O denominador $l_0$ da coluna reescalada e os $V_{ia}$ têm valores iniciais não nulos. A recursão da §14.2 usa a matriz jacobiana inicial inversível. |
| $\gamma$, $L_i$, $L_{ij}$ e os fatores de $\eta(m)$ | Em [(13.2)](https://hexagonmath.org/pdf/2612.03048v1#page=20), as potências explícitas de $t$ já entraram em $E(m,w)$. A §15.1 impõe $\gamma(0)\ne0$, parâmetros do toro não nulos e normalizadores com coeficientes líderes não nulos. O numerador $\mathsf G_{*r}$ pode zerar. |
| $q_i(t_i)$, $f'_i(t_i)^K$ e $D^{e_h}$ | São fatores de [(13.5)](https://hexagonmath.org/pdf/2612.03048v1#page=21). A [diferença dividida $q_i$](https://hexagonmath.org/pdf/2612.03048v1#page=14) é polinomial, inclusive quando $t_i=\hat t_i$. As raízes iniciais distintas tornam $f'_i(t_i)$ unidade por fatoração do polinômio mônico. A §12.1 usa $X_i$ diretamente e conserva o peso. O cálculo de $D$ usa os polinômios já explicitados em (6.2). |
| [Mudança de base e interpolação](https://hexagonmath.org/pdf/2612.03048v1#page=22) | Escolhe-se um determinante racional não nulo para a base. Diferenças entre nós inteiros distintos são unidades em $\mathcal A$ porque os racionais atuam como escalares. |
| $H$ | Pode ter ordem positiva. O quociente de (10.4) tem sentido no corpo de Laurent para $H\ne0$. O cálculo truncado usa a expressão polinomial abaixo. |

## Por que a ordem positiva de $H$ é permitida

Escreva $U(B)=\sum_\alpha c_\alpha B^\alpha$ para o fator $D^{e_h}\prod_i q_i(t_i)f'_i(t_i)^K$ de um ramo em (13.5). Os demais argumentos já são regulares em $t$. A [Proposição 9.1](https://hexagonmath.org/pdf/2612.03048v1#page=15) permite ampliar $D_1$ para cobrir o grau em $B$ desse fator, inclusive antes do traço. Substituindo [(10.4)](https://hexagonmath.org/pdf/2612.03048v1#page=17), obtém-se

$$
J_b(t)=H^{D_1}U((H_i/H)_i)
=\sum_\alpha c_\alpha H^{D_1-|\alpha|}\prod_i H_i^{\alpha_i}.
$$

Cada expoente de $H$ à direita é não negativo. Como $H,H_i$ são séries regulares, $J_b$ também é. A igualdade com a expressão racional é estabelecida antes do truncamento. A [§11](https://hexagonmath.org/pdf/2612.03048v1#page=18) exclui marcações com $H$ identicamente nulo. A [§15.1](https://hexagonmath.org/pdf/2612.03048v1#page=24) conserva o primeiro coeficiente genericamente não nulo de $H$ nas especializações aceitas. Esse coeficiente pode estar em grau positivo.

A separação das raízes justifica somar todos os ramos no traço, mesmo quando $\hat t_i$ não é raiz. Por (13.4), os expoentes satisfazem $E(m,w)\ge m_0^2(\|m\|^2-g_0B_1^2)/2-B_2$. Escolher $M>m_0^2g_0B_1^2/2+B_2$ torna cada ordem deslocada estritamente positiva. Apenas um conjunto finito de índices pode contribuir até qualquer grau fixado. Se um numerador zera, a ordem só pode aumentar.

Ponha $K_1=K_0+M$ e $T_b=t^M S_b$, com $S_b$ a soma interna de cada tupla. Para $0\le j\le K_0$,

$$
[t^j](H^{D_1}R)=[t^{j+M}]\sum_b J_b T_b.
$$

Em cada ramo geométrico, $J_b$ e $T_b$ são séries de potências sobre o fecho algébrico. Para uma tupla de cartas, o cálculo simultâneo ocorre em $\mathcal A[[t]]$. Somar a qualquer fator um múltiplo de $t^{K_1+1}$ preserva os coeficientes acima. Pela mesma razão, um termo de $S_b$ de ordem maior que $K_0$ pode ser descartado. O argumento vale antes de qualquer cancelamento entre ramos.

Em [(14.1)](https://hexagonmath.org/pdf/2612.03048v1#page=23), $L^+$ e $L^-$ representam uma unidade e sua inversa módulo $t^{K_1+1}$. Logo $(L^+)^{Q+J}(L^-)^J\equiv L^Q$ para $J>|Q|$. Essa congruência não implica igualdade dos valores em nós inteiros não nulos. A §14.3 interpola os produtos polinomiais até o grau completo $D_2$ e só então reduz. Para os representantes externos $b(\xi),c(\xi)$, a reciprocidade só é exigida no anel de entrada.

## O que quebra ao relaxar as hipóteses

| Alteração | Evidência algébrica |
| --- | --- |
| $H$ é a série zero | Com $H_1=1$, $H_1/H$ fica indefinido até em Laurent. A expressão polinomial ainda pode ser avaliada, mas essa avaliação, sozinha, não justifica a identidade racional. |
| Grau insuficiente | Para $H=t$, $H_1=1$, $U(B)=B^2$ e $D_1=1$, sobra $t^{-1}$. |
| Um termo constante zera em um ramo | Em $\mathbb Q\times\mathbb Q$, $L=(1,t)$ tem constante $(1,0)$, anulada por $(0,1)$. O inverso de Laurent $(1,t^{-1})$ introduz um polo. Com $L=(1,0)$ nem existe inverso de Laurent. |
| Polo externo omitido | Com $K_0=2$, $M=3$, $J_b=t^{-1}$ e $S_b=t^3$, o termo $t^M S_b=t^6$ desaparece módulo $t^6$. Contudo $[t^2]J_bS_b=1$. Um polo de ordem $d$ pode exigir os coeficientes de $S_b$ até $K_0+d$. |
| Cancelamento de $H$ no anel truncado | Módulo $t^3$, $t(1+t^2)=t$, mas $1+t^2\ne1$. A conclusão da [§15.2](https://hexagonmath.org/pdf/2612.03048v1#page=25) depende de uma identidade na família e de $H\ne0$ no ponto de cancelamento. |

## Reprodução

Execute `sh verificar.sh` nesta pasta. O arquivo usa apenas operações internas de `sh` e coeficientes inteiros pequenos. Para $H=t$, $H_1=1+t$ e $U(B)=B^2+2B+3$, obtém-se $J_b=1+4t+6t^2$. Multiplicando por $S_b=t^{-2}+2t^{-1}+3+4t+5t^2+6t^3$, tanto o produto de Laurent quanto o cálculo deslocado módulo $t^6$ dão **17, 28 e 39** nos graus 0, 1 e 2. Para $L=1+t$, $Q=-1$ e $J=2$, verifica-se (14.1) módulo $t^6$. O produto dos representantes de $L$ e $L^{-1}$ é $1-t^6$, que vale zero em $t=1$ apesar de ser congruente a 1.

Os exemplos isolam o papel das hipóteses. Esta auditoria local pressupõe a construção geométrica dos ramos e a cota de grau. Não verifica de forma independente o Lema 11.1, os custos em bits ou o teorema global.
