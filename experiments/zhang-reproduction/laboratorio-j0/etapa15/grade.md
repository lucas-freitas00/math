# Quando a exclusão de pontos esconde um erro

O [§15.1 de Kiltz, v1](https://hexagonmath.org/pdf/2612.03048v1#page=24) avalia identidades em uma grade. Alguns pontos ficam de fora porque uma condição auxiliar falha. Escrevemos $F$ para a diferença dos dois lados após eliminar os denominadores, e $\Delta$ para o polinômio que se anula nas exclusões. Aqui $d,e$ são limites para os graus totais dessas duas expressões. A letra $d$ neste texto não designa o número de blocos do artigo.

## O que o Lean verificou

Suponha um domínio de integridade, uma grade cartesiana com $s$ valores distintos por coordenada, $s>d+e$, e uma testemunha $w$ com $\Delta(w)\ne 0$. Se $F$ é zero em cada ponto da grade com $\Delta\ne0$, então $F$ é zero em todo ponto do domínio.

[Grade.exclusao](Grade.lean) prova a versão para funções cuja restrição a qualquer reta afim satisfaz o respectivo limite de grau. A definição recursiva usa a divisão da diferença pelo fator linear. O lema `horner` mostra como obter essa propriedade para polinômios em uma variável. Os limites nas retas entram como hipóteses. O resultado é sobre valores. Na aplicação de Kiltz o corpo é infinito, o que também determina a identidade polinomial.

A prova aplica duas vezes a impossibilidade de cobrir $s$ nós distintos com as raízes de dois polinômios não nulos quando a soma dos graus é menor que $s$. Primeiro estende a cobertura pela união dos zeros, uma coordenada de cada vez. Depois usa a reta entre um possível ponto com $F\ne0$ e $w$. Essa segunda passagem inclui os pontos descartados.

Para o [§15.2](https://hexagonmath.org/pdf/2612.03048v1#page=25), conferimos que os expoentes diagonais e fora da diagonal do fator de Laurent guardam todas as entradas do índice simétrico $2L_0 T$. O traço sozinho perderia informação. Multiplicar todos os termos pelo mesmo monômio para eliminar expoentes negativos desloca todos os índices igualmente. Essa observação só justifica separar os coeficientes depois de obter a identidade.

As hipóteses restantes incluem a não anulação genérica das exclusões após substituir os valores projetados, as cotas de grau da proposição 9.1, o corte de Fourier do lema 11.1 e o transporte de uma solução inteira ao anel de entrada. A v1 faz a substituição antes da eliminação e retorna ao anel só depois de obter a identidade em característica zero. O certificado não formaliza essas passagens.

## Exemplo na fronteira

Em $\mathbb F_5$ tome $F=x(x-1)$ e $\Delta=(x-2)(x-3)$. Na grade com coordenadas $0,1,2,3$ ficam apenas as colunas 0 e 1. Todas as avaliações restantes de $F$ dão zero. Ao acrescentar a coluna 4, obtemos $F(4)=2$ e $\Delta(4)=2$. O exemplo viola a hipótese estrita e mostra por que ela está no artigo.

## Critério exato para uma grade quadrada na fronteira

**Derivação desta rodada, em papel.** Seja $S$ um conjunto de $s=d+e$ elementos de um corpo, com $d,e>0$. Para $\Delta$ não nulo de grau total até $e$, considere a avaliação de polinômios em duas variáveis de grau total até $d$ em $S^2$ fora dos zeros de $\Delta$. Há um erro não nulo invisível se, e somente se, $\Delta$ exclui exatamente $es$ pontos. Nesse caso o núcleo tem dimensão um. O critério trata da grade quadrada completa nessas condições. A generalização para mais variáveis não faz parte do resultado.

**Necessidade.** Um polinômio não nulo de grau $b<s$ tem no máximo $bs$ zeros em $S^2$. Se há $r$ colunas inteiramente nulas, os respectivos $r$ fatores verticais dividem o polinômio, pois o grau em $y$ é menor que $s$. Restam no máximo $b-r$ zeros em cada outra coluna. Isso dá $rs+(s-r)(b-r)\le bs$. Para um erro invisível, os zeros de $F$ e de $\Delta$ cobrem $s^2=(d+e)s$ pontos. Ambos precisam atingir o máximo. Em particular o grau de $\Delta$ é $e$.

**Suficiência.** Ponha $A(T)=\prod_{t\in S}(T-t)$, $X=A(x)$, $Y=A(y)$ e $Z=\{z\in S^2:\Delta(z)=0\}$. Suponha $|Z|=es$. Escolha $U=X+cY$ cuja parte de grau $s$ seja coprima com a parte de grau $e$ de $\Delta$. Isso é possível pois as formas $x^s+cy^s$ para valores distintos de $c$ são duas a duas coprimas. Há no máximo $e$ valores proibidos e o corpo tem pelo menos $s>e$ elementos.

Seja $V_j$ o espaço de polinômios de grau total até $j$, com dimensão $\binom{j+2}{2}$ para $j\ge0$ e zero para $j<0$. Tome $t=2s$. A imagem de

$$
V_{t-e}\oplus V_{t-s}\longrightarrow V_t,\qquad (B,C)\longmapsto B\Delta+CU
$$

está no núcleo da avaliação em $Z$. Como $\Delta,U$ são coprimos, as relações são exatamente $(HU,-H\Delta)$ com $H\in V_{t-e-s}$. Logo a imagem tem codimensão

$$
\dim V_t-\dim V_{t-e}-\dim V_{t-s}+\dim V_{t-e-s}=es.
$$

A avaliação em $Z$ é sobrejetora por interpolação de Lagrange na grade completa, de grau total até $2s-2$. Assim a imagem coincide com seu núcleo. Em especial $Y=B\Delta+CU$.

Podemos exigir $\deg B\le d$ e $\deg C\le0$. Se o maior grau dos produtos excede $s$, os dois termos de maior grau precisam se cancelar. Como as partes superiores de $\Delta,U$ são coprimas, as partes superiores de $B,C$ são um mesmo múltiplo das de $U,-\Delta$. Subtraindo a relação correspondente, o grau máximo diminui. Repetir termina em grau $s$. Agora $B\Delta=Y-CU$ se anula na grade e $B$ é não nulo pois $X,Y$ são independentes. Esse $B$ é o erro invisível.

**Dimensão.** Para todo erro invisível, $F\Delta$ tem grau até $s$ e se anula na grade. Retirando os termos em $x^s$ e $y^s$ por múltiplos constantes de $X,Y$, sobra um polinômio de grau individual menor que $s$ em ambas as variáveis, obrigatoriamente zero por interpolação. Logo $F\Delta$ pertence ao espaço gerado por $X,Y$. Se houvesse dois erros independentes, $\Delta$ dividiria tanto $X$ como $Y$, que são coprimos.

## Conferência independente

* [C++ e OpenMP](grade.cpp) calculam diretamente o posto da matriz das avaliações restantes. Cada classe de exclusões escalares não nulas aparece uma vez. A dimensão inicial é $\binom{d+2}{2}$.
* [Python](grade.py) conta zeros e testa se os restos de $X,Y$ por $\Delta$ são linearmente dependentes. Essa segunda verificação usa a necessidade e a descrição do núcleo, sem assumir a suficiência do critério. A previsão para o lado maior usa o lema de interpolação.
* O [painel](registros/grade.csv) e a [conferência](registros/divisibilidade.txt) cobrem os corpos de 5, 7 e 11 elementos, com $e=2$ e $d$ de 2 a 4 quando há nós suficientes. Os 594.198 casos por lado são combinações de corpo, grau e classe de exclusão. A mesma classe pode participar de vários graus. O teste finito não mede a frequência de erros em dados reais de Kiltz.

[Voltar à etapa 15](README.md)
