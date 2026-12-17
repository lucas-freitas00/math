# O que ainda se pode ganhar com a projeção

## Contagem de produtos

Reusamos os [66 registros da etapa 13](../etapa13/registros/custos.csv). A unidade é uma multiplicação no modelo daquele ensaio. Não há nova cronometragem. Para $L=K+1$, separe a geração $A$ e o custo comum $C$ que inclui a preparação.

$$
A=N(N-1)M,\qquad
C=A+NL+\binom{K+2}{3}+N(N-1+40+2L).
$$

Os totais da tabela original $T$ e da projeção escalar $P$ decompõem-se em

$$
T=C+(N+1)LM,\qquad P=C+N(L+M).
$$

[conferencia.py](conferencia.py) fixa o SHA-256 do CSV de origem, verifica essas identidades em todas as linhas e usa frações exatas. A pergunta nova é quanto restaria se conseguíssemos substituir toda a parcela variável por um custo $R$ arbitrário, inclusive zero.

**Proposição.** Se $2\le N$, $L\le N$, $C\ge N(N-1)M$, $C>0$ e $R\ge0$, então

$$
\frac{T}{C+R}\le\frac{2N}{N-1}\le4<10.
$$

Basta observar que $(N-1)(N+1)LM\le(N+1)C$ e somar $(N-1)C$. Os teoremas `piso_comum` e `sem_dez` em [Perfil.lean](Perfil.lean) formalizam a primeira desigualdade e a exclusão de 10× para inteiros naturais. A conclusão exige que a geração e a preparação continuem sendo pagas integralmente.

| Comparação | Maior razão nos 66 casos | $(K,N,M)$ | Casos com pelo menos 10× |
|---|---:|---|---:|
| Tabela sobre projeção, $T/P$ | 1,98775992 | (32,33,1024) | 0 |
| Tabela sobre custo comum, $T/C$ | 2,08398024 | (16,17,256) | 0 |
| Projeção sobre custo comum, $P/C$ | 1,12159911 | (8,9,64) | 0 |
| Tabela sobre geração apenas, $T/A$ | 49,17578125 | (256,257,1) | 7 |

A primeira linha compara duas fórmulas executáveis. As outras zeram custos por hipótese. O máximo de $T/C$ no painel é $2953/1417$. Se até a preparação fosse gratuita, sete razões ultrapassariam 10×. Isso ilustra o papel da hipótese, sem fornecer um método para eliminar a preparação.

No maior lote cronometrado anteriormente, $(192,387,1024)$, temos $T=231.235.463$, $P=155.025.226$ e $C=154.554.247$. No caminho já projetado, há só 470.979 produtos em discussão. A economia adicional seria no máximo **0,303808% de P**. Essa porcentagem não mede segundos, memória nem o custo da construção completa de Zhang. [Tabela detalhada](registros/custos.csv) e [conferência](registros/conferencia.txt).

## O que pode mudar o expoente de uma cota

A [auditoria de tempo](a3/README.md) separa as hipóteses vindas de [Kiltz v1](https://hexagonmath.org/2612.03048v1) das relações aritméticas verificadas em Lean. Aqui $T$ passa a designar um limite de tempo e $D$ um fator auxiliar. Para inteiros positivos,

$$
T\le T+D(T+D^2)\le 3TD^3.
$$

Se $T=2^a$ e $D=2^b$, o último termo é no máximo $2^{a+3b+2}$. Tome uma escala inteira $X$ tendendo a infinito, por exemplo o arredondamento para cima de $\sqrt{n\log_2 n}$. Se $b=o(X)$, os expoentes $a$ e $a+3b+2$ admitem exatamente os mesmos coeficientes superiores assintóticos racionais nessa escala.

Em [Perfil.lean](Perfil.lean), `Menor X b` exige $kb\le X$ eventualmente para cada inteiro $k>0$. Para $q>0$, `Teto X a p q` exige $a\le (p/q+1/k)X$ eventualmente para cada $k>0$. A equivalência `mesmo_perfil` decorre da estabilidade por soma de erros de ordem inferior. A conversão das estimativas dos artigos para essas hipóteses continua sendo argumento no papel.

**Cuidado com a direção lógica.** O exemplo `teto_comum` prova que $X$ e $2X$ admitem o coeficiente superior 2, embora apenas o primeiro admita 1 para $X$ positivo. Conservar um limite superior publicado é compatível com custos efetivos distintos. Não demonstramos otimalidade nem uma barreira geral para outras técnicas.
