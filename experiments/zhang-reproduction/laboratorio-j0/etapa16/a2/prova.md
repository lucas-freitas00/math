# Duas formas de medir o polo em uma colisão

Tome $R=\mathbb F_{101}[[t]]$ e $A=R[Y_1,\ldots,Y_n]/(Y_i^2-x_i^3+1)_{i=1}^n$. A base livre é formada pelos monômios sem repetição. Para $F\in A[1/t]$ escreva $k(F)=\min\{k\ge0\mid t^kF\in A\}$. A medida por ramos substitui cada $Y_i$ por uma raiz em séries, toma a maior ordem de polo e arredonda para cima na escala de $t$.

Para $Q=(c,d)$, $\delta=x_j-x_i$ e $M=Y_i+Y_j$, usamos a [expansão dos determinantes da etapa 6](../../etapa6/interpolacao.md#determinantes-expandidos-e-limite-de-grau) na normalização da [seção 3 de Zhang](../../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L30-L48).

$$
U_{ij}=2Y_i M+3x_i^2\delta,\qquad
W_{ij}=B_{ij}/\delta,\qquad
B_{ij}=\delta(Y_i+d)+(c-x_i)(Y_j-Y_i).
$$

## A2-C e A2-E · O corte conta os sinais compatíveis

Suponha $x_i(0)=X=5$, com $x_i$ distintos como séries, e $Q=(0,10)$. Cada coluna admite dois levantamentos com termos constantes $\pm15$. A interpolação é invertível sobre $R$ porque a diferença entre as raízes é uma unidade. Assim $k(F)$ é o máximo entre zero e os polos dos $2^n$ ramos.

Ponha $D=Y_j-Y_i$ e $P=x_i^2+x_ix_j+x_j^2$. Como $DM=\delta P$,

$$
U_{ij}=M^2-\delta^2(x_j+2x_i).
$$

- Se os sinais coincidem, $U_{ij}$ é unidade. Como $D/\delta=P/M$, o valor inicial de $W_{ij}$ é $10\pm5/2$, também não nulo.
- Se diferem, $B_{ij}$ é unidade. Como $M/\delta=P/D$, o valor inicial de $U_{ij}/\delta^2$ é $(75/30)^2-15=-35/4$, não nulo.

Logo a contribuição de cada fator é exata. Para inteiros $r_{ij},s_{ij}\ge0$ vale

$$
k\left(\prod_{i<j} U_{ij}^{r_{ij}} W_{ij}^{s_{ij}}\right)=
\max_{\epsilon\in\{\pm1\}^n}
\sum_{i<j,\ \epsilon_i\ne\epsilon_j}
(s_{ij}-2r_{ij})\operatorname{ord}_t(x_j-x_i).
$$

O corte vazio vale zero. Para $x_i=5+it$ com $2\le n\le8$ e uma cópia de $W$ por par, separar $a$ vértices dos demais dá $a(n-a)$, cujo máximo é $\lfloor n^2/4\rfloor$. Já em $W_{12}U_{13}U_{23}$, todo corte que separa 1 e 2 inclui pelo menos um peso $-2$. O produto é regular. Cortar apenas o grafo de pesos positivos prevê polo simples.

**Controle de flexão.** Mude para $x_1=t$, $x_2=2t$, $Q=(5,15)$. Nos ramos opostos $D$ é unidade e $U_{12}/\delta^2=(7t^2/D)^2-4t$. A ordem de $U_{12}$ sobe a três e $U_{12}W_{12}^3$ fica regular em todos os ramos. A hipótese de não anulação da [etapa 7](../../etapa7/potencias.md#por-que-o-limite-é-exato) falha aqui.

## A2-R · A fibra de ordem dois conserva informação que os sinais perdem

Agora $x_i=1+a_i t$, $a_i=3i^2$, $Q=(0,10)$. Para $1\le i\le8$ os $a_i$ são distintos e não nulos. Com $t=u^2$ temos $Y_i=\pm3iu+O(u^3)$. Em cada ramo, $B_{ij}$ tem ordem um em $u$ e $\delta$ tem ordem dois. Logo qualquer grafo simples com $m$ arestas e uma cópia de $W$ por aresta tem ordem $m/2$ em $t$ nos ramos. A diferença entre raízes deixou de ser unidade.

Na base livre o denominador é $t^m$ vezes uma unidade. O polo é exatamente $m$ se e somente se o numerador reduzido módulo $t$ for não nulo. Esse numerador é

$$
\prod_{ij\in E,\ i<j}(Y_i-Y_j)
\quad\text{em}\quad
\mathbb F_{101}[Y_1,\ldots,Y_n]/(Y_1^2,\ldots,Y_n^2).
$$

Oriente cada aresta para a variável escolhida na expansão. Uma parcela sobrevive se cada vértice receber no máximo uma seta. Componentes disjuntas usam variáveis distintas, portanto basta estudar uma componente conexa.

- Com mais arestas que vértices nenhuma escolha sobrevive.
- Numa árvore, fixar o único vértice sem seta recebida força todas as orientações a partir dele. Cada escolha produz monômio próprio com coeficiente $\pm1$.
- Com tantas arestas quanto vértices há um único ciclo. Todos recebem uma seta, os ramos das árvores apontam para fora do ciclo e sobram dois sentidos de circulação. Os sinais diferem por $(-1)^\ell$ para comprimento $\ell$. O coeficiente é zero para ciclo ímpar e $\pm2$ para ciclo par.

Isso prova o critério. Em um ciclo ímpar puro de comprimento $n$, a ordem do numerador é exatamente um. Para ver isso, fixe dois vértices distintos $r,s$ e considere o monômio de grau $n-2$ que omite ambos. Seu coeficiente em ordem um em $t$ exige exatamente uma redução $Y_i^2=3a_i t+O(t^2)$. Um termo explícito em $t$ de algum $B_{ij}$ deixaria pelo menos $n-1$ variáveis antes de uma redução adicional. Restam só duas orientações, com as duas trilhas de $r$ a $s$ apontando para $s$ ou ambas para $r$. Como inverter o ciclo inteiro troca o sinal, o coeficiente é $\pm3(a_r-a_s)\ne0$. Logo $k=n-1$.

A mesma prova vale sobre $\mathbb C$ com $Q=(0,\sqrt{-1})$ e $a_i=3i^2$ para qualquer $n$. Em ciclos pares, $k=n$ contra $n/2$ nos ramos. A diferença é ilimitada nessa família abstrata.

## Como o programa tenta refutar as previsões

O [programa](ensaio.py) multiplica os numeradores em $\mathbb F_{101}[t]$ sem corte e reduz cada potência repetida na base livre. A segunda via levanta as raízes até grau seis e calcula os determinantes de ordem três pelas seis permutações. Para $U$, a linha tangente é multiplicada por $2Y_i$ antes de formar o determinante. O programa confere os coeficientes dos fatores nos dois caminhos e soma as ordens dos fatores em cada ramo. Exige um coeficiente decisivo para cada fator, mesmo quando a ordem do produto supera seis.

O painel misto percorre todas as escolhas $1,U,W,UW$ nos seis pares de quatro vértices. Os caminhos são $5+it$ e $5+(i\bmod2)t+it^2$. No segundo, pares de mesma paridade têm contato duplo. O censo ramificado inclui o grafo vazio e conta grafos rotulados. Os ciclos de 3 a 8 vértices são controles separados, fora dos totais do censo. As contagens são exatas nesses painéis e não estimam frequências em outras famílias.
