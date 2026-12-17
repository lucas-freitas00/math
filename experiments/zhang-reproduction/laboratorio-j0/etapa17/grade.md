# Por que dois fatores mudam a fronteira

A [etapa 16](../etapa16/a6/README.md) caracterizou uma ambiguidade possível para uma máscara arbitrária. Aqui examinamos as restrições que aparecem ao construir a máscara. Trabalhamos com polinômios sobre um **corpo**, em uma grade $S^m$ com $s=|S|\ge 2$ elementos distintos por eixo. Usamos graus **totais**. Seja $\Delta\ne0$ de grau até $e$. Chamamos de invisível um erro $F\ne0$, de grau até $d$, que se anula em todos os pontos da grade com $\Delta\ne0$. Logo $P=\Delta F$ zera na grade inteira.

## Fatores de coordenadas distintas

**Proposição 1.** Se $XY$ divide $\Delta$ para duas variáveis distintas e $d+e\le s$, não existe erro invisível.

Todo monômio de $P$ contém $X$ e $Y$. Assim o grau em cada variável é menor que $s$. Se $P$ zera na grade, fixe todas as coordenadas menos uma. Um polinômio univariado de grau menor que $s$ com $s$ raízes é nulo. Repita nas demais variáveis para concluir $P=0$ como polinômio. Como o anel é íntegro, $F=0$.

Com uma só variável obrigatória a conclusão pode falhar quando $0\in S$. Reparta os fatores de $g(X)=\prod_{a\in S}(X-a)$ em dois grupos de tamanhos $e,d>0$, colocando $X$ no primeiro. Os dois produtos dão $\Delta$ e $F$ com $d+e=s$.

### Quantos pontos detectam o erro?

Escreva $T=S\setminus\{0\}$, $n=|T|$ e $r=d+e$, com $e\ge2$. Na grade $T^2\times S^{m-2}$ basta contar os não zeros de $Q=P/(XY)$, com grau até $r-2$. O mínimo sobre escolhas admissíveis de $\Delta,F$ é

$$
n\max(0,n-r+2)s^{m-2}.
$$

Com efeito, a fração de zeros de qualquer polinômio não nulo de grau $h$ em uma grade com lados de tamanho pelo menos $n$ é no máximo $h/n$. Por indução, se o grau na última variável é $k$, o coeficiente dominante tem grau até $h-k$. Ele zera em uma fração de no máximo $(h-k)/n$ das fibras, nas demais perdem-se no máximo $k/n$. Para atingir a cota, distribua $\min(n,r-2)$ raízes distintas de $T$ em fatores de $X$ entre $\Delta/(XY)$ e $F$. O exemplo atinge o limite mesmo com a exigência de fatoração.

Em $r=s$ restam pelo menos $(s-1)s^{m-2}$ pontos que detectam o erro se $0\in S$, e $2s^{m-1}$ se $0\notin S$. A [enumeração](registros/ensaio.txt) verifica os dois casos e o primeiro grau em que a contagem pode zerar. Para o contexto dos limites de zeros, ver [Bishnoi, Clark, Potukuchi e Schmitt](https://arxiv.org/abs/1508.06020).

## Um determinante com entradas independentes

**Proposição 2.** Seja $G=(X_{ij})$ uma matriz $b\times b$, com $b\ge2$ e entradas que são variáveis distintas. Se $U$ tem grau total no máximo $s-1$ e se anula em todas as matrizes invertíveis com entradas em $S$, então $U=0$. Podem existir outras variáveis livres, desde que se exijam os mesmos zeros para todas as escolhas delas na grade.

**Prova.** Suponha $U\ne0$ de grau $h$ e escreva $D=\det G$. O produto $DU$ é não nulo e zera na grade. Se $h<s-1$, cada grau individual é menor que $s$, uma contradição. Para $h=s-1$, chame $U_h$ a parte homogênea superior.

Em qualquer polinômio que zera na grade, todo monômio de grau total máximo é divisível por alguma potência $X_i^s$. De fato, reduza em cada coordenada por $g(X_i)$. O resto é nulo por interpolação. Cada substituição de $X_i^s$ diminui o grau total, logo um monômio superior já reduzido não poderia desaparecer.

Aplique isso a $DU$. Como $D$ é multilinear, só um termo puro $a_{ij}X_{ij}^{s-1}$ de $U_h$ multiplicado por um termo de $D$ que contém $X_{ij}$ pode produzir potência $s$. Assim, com $C_{ij}$ denotando o cofator,

$$
D U_h=\sum_{i,j} a_{ij} X_{ij}^s C_{ij}.
$$

Escolha duas linhas e duas colunas quaisquer. Permute-as para o início e substitua $G$ por uma matriz diagonal por blocos com primeiro bloco $\left(\begin{smallmatrix}uv&u\\v&1\end{smallmatrix}\right)$ e complemento identidade. Os demais blocos são nulos. O determinante e todos os cofatores externos ao bloco inicial zeram. A menos de um sinal global, a identidade restante é

$$
a_{11} u^s v^s-a_{12}u^s v-a_{21}u v^s+a_{22}uv=0.
$$

As quatro potências são distintas em $K[u,v]$, inclusive em característica dois. Esta é uma identidade formal. Testar apenas os valores do corpo finito seria insuficiente. Variando as duas linhas e colunas, obtemos todos os $a_{ij}=0$, o que contradiz $DU_h\ne0$. Variáveis extras podem ser fixadas primeiro e depois interpoladas, pois $h<s$.

**Corolário.** Quando $D$ divide $\Delta$ e $d+e<s+b$, tome $U=F\Delta/D$. A proposição impede invisibilidade. Na igualdade, a garantia geral acaba. Por exemplo, multiplique $D$ por parte dos fatores de $g(X_{11})$ para obter $\Delta$ e tome os demais para $F$. Com pelo menos uma raiz em cada grupo, a máscara é não nula em algum ponto da grade e ainda sobra um erro. Para ver que qualquer entrada inicial admite um preenchimento invertível, complete uma primeira linha não nula por linhas de $S^b$. Elas geram o espaço, pois diferenças de dois de seus vetores produzem múltiplos não nulos dos vetores coordenados.

**Controle de especialização.** Fixar entradas em constantes, mantendo os orçamentos originais com $d+e=s$, preserva a conclusão se a máscara restrita continuar não nula. Se o grau do determinante cai, o grau total do produto cai também. Se não cai, a parte superior ainda mistura entradas distintas. Em contraste, identificar duas entradas por uma mesma variável pode falhar. Em $\mathbb F_3$, $G(t)=\operatorname{diag}(t,t-1)$ e $F(t)=t-2$ dão $F\det G=t^3-t$, nulo na grade. A hipótese de liberdade das coordenadas é essencial.

Os [testes de posto](conferir.cjs) exercitam diretamente a proposição 2. Para cada matriz invertível, a linha contém os valores de todos os monômios de grau até $s-1$. A eliminação modular para ao atingir o número de colunas. As dez configurações atingiram o posto completo. Os ensaios de funções afins são uma verificação distinta.

## Máscaras arbitrárias e singularidades

Suponha agora $e=\deg\Delta>0$ e $d+e=s$. A redução por $g(X_i)$ mostra que há erro invisível se e somente se $\Delta$ divide uma combinação não nula $\sum_i c_i g(X_i)$ com $c_i$ constantes. De fato, ao grau $s$ só os termos puros de grau $s$ precisam de redução. Reciprocamente, o quociente dá o erro. As componentes do gradiente da combinação em $a\in S^m$ são $c_i g'(a_i)$, com $g'(a_i)\ne0$. Um único zero de $\Delta$ na grade com gradiente nulo impossibilita o erro.

Dois limites evitam aplicar o teste além do que ele diz.

- O ponto singular precisa estar na grade. Com $S=\{-2,-1,1,2\}$ em $\mathbb Q$, a origem é singular para $\Delta=X^2-Y^2$ e fica fora da grade. Temos $\Delta(X^2+Y^2-5)=g(X)-g(Y)$.
- Mesmo gradientes compatíveis nos zeros da grade não bastam. Tome $S=\{-3,-2,1,2,8\}$ e $\Delta=X+Y$. Os únicos zeros são $(2,-2)$ e $(-2,2)$, com $g'(\pm2)=-120$. A única combinação candidata, a menos de escala, é $g(X)+g(Y)$. Mas $g(T)+g(-T)=-12(T^2-4)^2$, logo a divisibilidade falha.

Acima da fronteira, seja $B$ o conjunto dos zeros singulares da máscara na grade e $\alpha(B)$ o menor grau de um polinômio não nulo que zera em $B$, com $\alpha(\varnothing)=0$. A divisão fornece $\Delta F=\sum A_i g(X_i)$ com $\deg A_i\le e+\deg F-s$. Derivando em cada ponto de $B$, resulta $A_i(a)g'(a_i)=0$. Algum $A_i$ é não nulo. Portanto todo erro invisível satisfaz $\deg F\ge s-e+\alpha(B)$.

[Voltar ao relatório](README.md)
