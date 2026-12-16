# O cancelamento altera o limite de tempo de Zhang?

**A cota publicada continua em $L_q[1/2,\sqrt{12}]$ quando a única mudança é reduzir os denominadores da seção 5.** Há duas razões independentes. O artigo escolhe um corte de pelo menos $4Y^2$. Além disso, mesmo com denominador 1 existem fatores admitidos pelas cotas da seção 4 cujo grau cresce como $Y^2$. Esta segunda afirmação tem uma prova direta abaixo.

Analisamos o [teorema 1.2 do preprint v1](https://hexagonmath.org/pdf/2612.02490v1#page=1). O [teorema 1.1](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/introduction.tex#L15-L23) trata de outro algoritmo. O número $\sqrt{12}$ é o coeficiente de um limite superior assintótico na análise escrita. Os cálculos a seguir não demonstram um custo mínimo para o problema.

## 1. Onde ocorre a economia

No [exemplo da etapa 6](../etapa6/interpolacao.md) o produto já é polinomial. Evitar a multiplicação por $D(S)$ reduziu a cota específica de grau de 21 para 6. Isso poupa 15 posições numa representação densa desse produto. Os números 21 e 6 vieram dos pesos desse exemplo, e nenhum deles é o parâmetro global $K$ do artigo.

Na [seção 5](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L21-L42) o mesmo multiplicador $D(S)^{e_0}$ vale para a soma inteira. O artigo demonstra

$$
e_0=h_0H_W^2+(H_C+2)^2\sum_{\nu=1}^{h_1}b_\nu^2,\qquad
\deg G\le60s^2e_0,\qquad
K\ge\max\{4Y^2,128s^2(e_0+1)\}.
$$

O expoente $e_0$ desempenha dois papéis. Ele elimina os denominadores e fornece, pela prova da seção 3, uma cota para o grau **total**, inclusive o do numerador. Substituí-lo pelo menor expoente que elimina os polos e reutilizar $60s^2e_0$ sem nova prova concluiria grau zero para qualquer produto já polinomial. O exemplo da etapa 6 por si só refuta essa inferência.

Outro cuidado é a soma. Se produtos diferentes têm multiplicadores diferentes, recuperar uma soma com um único multiplicador exige justificar um denominador comum ou provar cancelamento na soma. O grau de uma parcela isolada não determina o grau final.

## 2. A melhoria uniforme no grau

A [prova por divisores](divisores.md) dá justamente um fator comum para uma forma normal. Fixe as posições $\nu$ de cada produto. Para um fator $W$ tome $q_\nu=1$, para um fator $C$ tome $q_\nu=b_\nu^2-1$. Usamos o símbolo $B_*$ **apenas nesta seção** com o significado da nota de divisores. É independente do símbolo de mesmo nome para a massa gaussiana na seção 8 de Zhang.

Para cada índice afim $v_\nu(z)=v_{\nu,0}+\sum_j z_j v'_{\nu,j}$ em $\|z\|^2=J$, o [majorante do artigo](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L107-L109) admite a decomposição

$$
M_{\nu,i}=|v_{\nu,0,i}|+\lceil\sqrt J\rceil\sum_j|v'_{\nu,j,i}|,\qquad
H_\nu=\sum_i M_{\nu,i},\qquad B_*=\sum_\nu q_\nu H_\nu^2.
$$

Com $H_W,H_C$ majorando os $H_\nu$ dos respectivos tipos, $B_*\le e_0$. A comparação exige essa hipótese. Uma cota menor apenas para o máximo da norma na esfera pode não majorar a soma dos máximos por coordenada.

O multiplicador comum $\prod_{i<j}(x_j(S)-x_i(S))^{d_{ij}}$ com $d_{ij}=\sum_\nu q_\nu M_{\nu,i}M_{\nu,j}$ independe do ponto da esfera e do ramo. É uma unidade em $S=0$ e tem valor não nulo em $S=1$ pelas mesmas condições de abscissas da seção 5.

Para conferir o grau, descarte as parcelas identicamente nulas. Ponha $R_{ij}=\sum_\nu q_\nu v_{\nu,i}v_{\nu,j}$. Pela prova de divisores, o expoente mínimo universal $r_{ij}$ de cada parcela satisfaz $r_{ij}\le\max(0,R_{ij})$. Assim $r_{ij}-R_{ij}\le\max(0,-R_{ij})\le d_{ij}$. A limpeza mínima tem peso $\sum_\nu q_\nu D_{v_\nu}-h_0+2\sum_{i<j}r_{ij}$, com $h_0$ fatores do tipo $W$. Cada diferença adicional de abscissas tem grau em $S$ no máximo 1. Somar $d_{ij}-r_{ij}$ ao grau por par basta para acomodar o multiplicador comum. Obtemos para cada parcela projetada

$$
\begin{aligned}
\deg_S G_{\rm parcela}
&\le \sum_\nu q_\nu\|v_\nu\|_2^2-h_0+\sum_{i<j}(d_{ij}+r_{ij}-R_{ij})\\
&\le \sum_\nu q_\nu\|M_\nu\|_2^2+2\sum_{i<j}d_{ij}-h_0=B_*-h_0.
\end{aligned}
$$

Como os coeficientes externos da forma normal são constantes em $S$, a soma conserva a cota. Para a soma nula convencionamos grau $-\infty$. Portanto

$$
\deg_S G_{\rm comum}\le B_*-h_0\le e_0-h_0\le e_0.
$$

Há uma cota ainda menor. A [prova pelo determinante confluente](revisao.md) acompanha os graus dos coeficientes de cada linha diretamente em $S$ e obtém

$$
\deg_S G_{\rm comum}\le \left\lfloor\frac{3(B_*-h_0)}4\right\rfloor.
$$

A família de duas parcelas dessa prova atinge o coeficiente $3/4$ na classe formal, como ilustra a [interpolação independente](verificacao.md). O limite continua quadrático em $H_\nu$. Sob as mesmas hipóteses de limites por coordenada, até o majorante mais simples $B_*-h_0$ já basta para analisar o efeito no tempo.

A comparação mais conservadora é entre $60s^2e_0$ e $e_0$ para $e_0>0$. A razão é $60s^2$. São limites para polinômios com multiplicadores diferentes que recuperam a mesma soma depois da divisão final. A razão entre os graus efetivos pode ser outra. Em particular, se $s=O(\sqrt n)$, a contribuição de $60s^2$ ao logaritmo do custo é no máximo $O(\log n)$ para qualquer potência fixa desse fator. Uma economia adicional quando $B_*-h_0\ll e_0$ dependeria dos índices. Mesmo retirando por completo a parte de $K$ associada ao grau, a escolha $K\ge4Y^2$ persiste na análise atual.

## 3. Grau quadrático mesmo sem denominadores

**Proposição.** Na classe de expressões definida apenas pelos [limites numéricos da forma normal](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L99-L109), há exemplos polinomiais de grau $\Theta(Y^2)$ em $S$. Sobre corpos primos suficientemente grandes há inclusive exemplos em que todos os cortes abaixo de $(Y^2-1)/2$ erram a avaliação final por soma dos coeficientes retidos.

**Prova.** Considere uma coluna e o fator $C_{b,e_1}$, com $b$ ímpar e $p\nmid b$. Por $W_{e_1}=1$ e $W_0=0$, temos $X_{e_1}=x_1$. Portanto, [pela definição do quociente e pela composição](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L74-L85),

$$
C_{b,e_1}=W_{be_1}=\psi_b(x_1),\qquad
\psi_b(x)=b x^\ell+\sum_{j<\ell}c_j x^j,\qquad \ell=(b^2-1)/2.
$$

Este fator não tem denominadores nem ordenadas para projetar. Pode-se tomar a esfera de raio zero com essa única parcela, índice constante e sem fatores externos. Fixe a curva final e o parâmetro nodal $u$, escreva $\xi=u/(1-u)^2$ e deixe livre a abscissa final $X$. Na [família do artigo](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L7-L19),

$$
F(S,X)=\psi_{b,S}\big(\xi+(X-\xi)S\big),\qquad
[X^\ell]F(S,X)=bS^\ell.
$$

A igualdade é exata porque os $c_j(S)$ independem de $X$. Logo $\deg_S F\ge\ell$ para $X$ genérico. Pela [homogeneidade de Weierstrass](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L87-L99), $c_j$ tem peso $2\ell-2j$ em pesos $i$ para $a_i$. Como $\deg_S a_i(S)\le i$ e $\deg_S x_1(S)\le1$, cada termo tem grau em $S$ no máximo $2\ell-j$. Assim $\deg_S F\le2\ell$.

Para $0\le k<\ell$ defina a diferença

$$
R_k(X)=F(1,X)-\sum_{r=0}^k [S^r]F(S,X).
$$

Cada $R_k$ tem grau $\ell$ em $X$ e coeficiente líder $b$. Isso exclui a possibilidade de que uma identidade na especialização $S=1$ torne todos os cortes curtos exatos. A união dos conjuntos de raízes de todos esses $R_k$ contém no máximo $\ell^2$ abscissas.

Tome $q=p>3$ primo suficientemente grande. Pela [regra de escolha dos parâmetros](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L27-L37), $Y$ é ímpar e $\log_2 Y=o(n)$, onde $n=3+\lceil\log_2 q\rceil$. Podemos usar $b=Y<p$. Assim $2\ell^2=O(Y^4)=o(q)$. Cada abscissa exclui no máximo dois pontos. Excluímos ainda o infinito e os até três pontos com $2y+a_1x+a_3=0$. A [cota de Hasse, teorema 7.3](https://math.mit.edu/classes/18.783/2025/LectureNotes7.pdf#page=1) deixa pelo menos $q+1-2\sqrt q-2\ell^2-4>0$ pontos elegíveis em qualquer curva final lisa. Para cada um deles **todos** os cortes $k<\ell$ dão um valor incorreto. Isso prova a proposição.

A construção mostra uma limitação de uma justificativa baseada apenas nos limites de índices e na ausência de polos. Não provamos que uma consulta gerada pelo algoritmo contenha essa parcela sozinha, que uma soma real mantenha seu grau ou que toda forma de avaliação tenha de materializar os coeficientes.

**Conferência pequena.** Em $\mathbb F_{13}$ tome $y^2=x^3+7$, $(X,y)=(8,5)$, $u=2$, $\xi=2$ e $b=3$. Substitua $x=2+6S$, $a_1=1-S$ e $a_6=S+6S^2$ em $\psi_3=3x^4+a_1^2x^3+12a_6x+a_1^2a_6$. Em ordem crescente, os coeficientes são $(4,7,6,1,12,8)$ e as somas parciais são $(4,11,4,5,4,12)$. Todos os cortes até 4 erram. O exemplo ilustra a identidade para $b=3$, sem exigir que $b$ seja o $Y$ escolhido para esse pequeno corpo.

## 4. O que determina o custo total

Escreva $A=2^{O(\sqrt n)}$ para um fator que pode variar entre as fórmulas. Seu logaritmo é $o(X_n)$ com $X_n=\sqrt{n\log_2 n}$. O [artigo fixa](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/introduction.tex#L25-L43) $d\sim\sqrt{12}\sqrt{n/\log_2 n}$ e $\log_2Y\sim X_n/\sqrt{12}$.

| Etapa | Dependência na prova do artigo |
|---|---|
| [§5, corte](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L30-L42) | $4Y^2\le K\le AY^2$. Na escolha publicada, diminuir somente a parte associada ao grau deixa $\log_2 K=2\log_2Y+o(X_n)$. |
| [§6, suporte](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/shells.tex#L94-L125) | A prova usa $b\le\sqrt K$ na primeira diferença e controla também representações com expoentes acima de $K$. É uma condição suficiente desse argumento. A constante 4 não foi demonstrada necessária. |
| [§7, interpolação](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/lifting.tex#L38-L59) | O número escolhido de nós é $N=1+E_*+3Kr_0J_0\le AY^2$. $E_*$ limita expoentes no suporte ampliado. Mesmo um grau final menor não prova um limite menor para esse suporte. |
| [§8, frequências](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/arithmetic.tex#L85-L95) | Com até $2g$ níveis e $Y=B^g$, a estimativa por nó inclui $(B^2)^{2g}=Y^4$ além de fatores $A$. |
| [§9, intervalos](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/windows.tex#L3-L14) | Até $d$ intervalos geram o fator $n^{d/2}$ [na análise por nó](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L92-L102), além de fatores $A$. |

O multiplicador $D(S)^{e_0}$ da seção 5 e o denominador inteiro $D_{\rm w}$ dos pesos da [seção 7](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/lifting.tex#L5-L24) têm origens distintas. A retirada do primeiro não justifica retirar o segundo.

Na [seção 10](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L17-L34), o trabalho externo em registros é limitado por $A(K^4+NK+N^3+K+N)$, com armazenamento $A(K+N)$. A análise de uma fita cobra as varreduras externas e soma o trabalho local dos nós. Sob as hipóteses da [conta final](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L142-L177),

$$
T\le A\left(Y^{10}+Y^6 n^{d/2}\right).
$$

Se $d\sim\alpha\sqrt{n/\log_2 n}$, o primeiro termo tem coeficiente $10/\alpha$ e o segundo $6/\alpha+\alpha/2$. Para $\alpha=\sqrt{12}$ o segundo domina. Mesmo suprimindo todo o primeiro termo dessa estimativa, o segundo ainda tem mínimo $\sqrt{12}$, pois

$$
\frac6\alpha+\frac{\alpha}{2}-\sqrt{12}
=\frac{(\alpha-\sqrt{12})^2}{2\alpha}\ge0.
$$

**Por que não converter o ganho em bits de segurança?** Uma redução de um limite de grau não fornece uma razão entre tempos totais ou entre quantidades de operações de um adversário. Mesmo a constante de $L$ descreve um limite para famílias crescentes de corpos, com fatores de ordem menor sem valor numérico especificado. Para inferir uma perda de bits seria necessário definir um custo de referência, um modelo de recursos e uma probabilidade de sucesso para o tamanho fixado, além de demonstrar uma redução do trabalho completo nesse modelo. A comparação de graus não fornece esses dados.

**Conclusão.** O cancelamento reduz graus em exemplos concretos. A análise atual não reduz o coeficiente dominante do tempo. As estimativas de suporte, de nós, de frequências e de intervalos continuam sendo cotas superiores. Nem a proposição sobre truncamento nem essas estimativas estabelecem a dificuldade mínima do problema.
