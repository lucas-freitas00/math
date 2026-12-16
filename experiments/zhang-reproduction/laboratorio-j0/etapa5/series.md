# Por que a família de séries de Nakamura divergia

**O cálculo do determinante perdia uma divisão na expansão local da ordenada.** Em uma reconstrução independente do [lote publicado por Nakamura](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/run_attach3.py#L35-L49), corrigir apenas essa divisão eliminou as 144 diferenças em 504 comparações de séries. Alterar só o sinal do prefator manteve as 144 diferenças.

O resultado se refere à [pergunta da issue 3](https://github.com/kzoacn/math/issues/3) e à revisão `1fb2743` do verificador. Comparamos o [determinante confluente (3.5)](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L38-L60) e a [expressão theta (5.9)](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L85-L100) de Zhang. As comparações são exatas nos anéis truncados indicados abaixo. Elas não validam a complexidade do algoritmo.

## A divisão que faltava

Fixe um ramo da família no parâmetro $S$. O sinal $s$ a seguir é o sinal da entrada do **índice**, já depois de escolher o ramo. Para a coluna $(x,y)$, ponha $L(x)=a_1x+a_3$ e $N(x)=x^3+a_2x^2+a_4x+a_6$. Os coeficientes $a_i$ dependem de $S$.

A ordenada local em $x+w$ é $\eta(w)=\sum_{h\ge0}b_hw^h$. Escolhemos $b_0=y$ se $s=1$ e $b_0=-L(x)-y$ se $s=-1$. Logo

$$
Z_s=2b_0+L(x)=s(2y+L(x)).
$$

Comparando as potências de $w$ em $\eta(w)^2+L(x+w)\eta(w)=N(x+w)$, para $h\ge1$ obtemos

$$
Z_s b_h=
[w^h]N(x+w)-a_1 b_{h-1}-\sum_{j=1}^{h-1} b_j b_{h-j}=:A_h.
$$

O termo constante de $Z_s$ em $S$ é não nulo. Assim, $b_h=A_h/Z_s$. Em [famdet.py, linhas 34–35](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/famdet.py#L34-L35), a expressão equivale a $A_h Z_s Z_s^{-1}s=A_h s$. A coluna já inclui o sinal na escolha de $b_0$. O [prefator na função usada pelo ensaio](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/famdet.py#L129-L146) usa $2y+L(x)$ antes do sinal do índice, de acordo com (3.5).

Isso explica por que alguns controles passavam. Sem entradas repetidas, o determinante usa só $b_0$. Para o índice isolado $2e_i$, a base tem apenas $1,x$, logo a derivada da ordenada também não participa.

## Um exemplo que cabe no papel

Em $S=0$, escreva $X(u)=u/(1-u)^2$, $Y(u)=u^2/(1-u)^3$. Use dois parâmetros $u,v$ admissíveis e o índice $(2,-1)$. Defina $Z=2Y(u)+X(u)$ e $A=3X(u)^2-Y(u)$. Para uma inclinação $d$, as três linhas do determinante na base $1,x,y$ dão

$$
W(d)=Z\big[X(v)+Y(v)+Y(u)+d(X(v)-X(u))\big].
$$

A coluna negativa tem multiplicidade um e o expoente de seu fator de confluência é zero. Substituindo $X$ e $Y$ e reduzindo ao mesmo denominador,

$$
W(A/Z)=\frac{u(v-u^2)(1-uv)^2}{(1-u)^6(1-v)^3},
\qquad W(A)-W(A/Z)=A(Z-1)(X(v)-X(u)).
$$

A primeira expressão é também (5.9) em $t=0$, pois $\Theta(z,0)=1-z$. Com $(u,v)=(2,3)$, temos $Z=-6$ e $A=16$. A inclinação correta é $-8/3$. O valor $25/4$ em vez de $585/4$ dá **82 em vez de 20** módulo 101. Com $(3,9)$, o fator $v-u^2$ zera e a regra com cancelamento produz **14 em vez de 0** módulo 101. Uma troca de sinal jamais produziria esse zero. Esse último exemplo é um controle adicional, fora das 504 comparações.

## Reprodução do lote

Execute `python3 -I -B series.py` nesta pasta. O [programa independente](series.py) requer somente a biblioteca padrão do Python 3.10 ou mais recente. As abscissas foram fixadas após a seleção com as sementes 11, 7 e 5 do ensaio de referência. Cada campo usa os parâmetros nodais $(2,3,4)$, oito escolhas de ramos e 21 índices.

| $p$ | $K$ | Abscissas de entrada | Séries | Coeficientes comparados | Coeficientes divergentes com cancelamento | Divergentes com divisão |
|---:|---:|---|---:|---:|---:|---:|
| 101 | 8 | 63, 78, 68 | 168 | 1.512 | 426 | 0 |
| 257 | 8 | 152, 80, 195 | 168 | 1.512 | 426 | 0 |
| 103 | 10 | 80, 31, 101 | 168 | 1.848 | 528 | 0 |
| **Total** | | | **504** | **4.872** | **1.380** | **0** |

O teste em $\mathbb F_p[S]/(S^{K+1})$ resolve o sistema de mudança de coordenadas por grau. Uma via levanta $y$ diretamente na curva e usa o determinante por permutações. A outra levanta $U$ pela abscissa de Tate e emparelha os expoentes $-k,k+1$ na série theta. A identidade $2y+L(x)=\gamma^3U\partial_U X$ verifica a compatibilidade dos ramos. Os menores principais anteriores ao determinante completo são unidades em todo o lote nas duas variantes da recorrência.

As 144 diferenças já aparecem no termo constante, nos seis índices $(2,-1,0)$, $(-2,1,0)$, $(0,-2,1)$, $(2,1,-1)$, $(2,2,0)$ e $(3,-1,0)$, em todos os ramos e campos. A contagem inclui repetições quando uma coluna de índice zero torna a escolha de seu ramo irrelevante.

| Recorrência | Prefator como em (3.5) | Com um sinal adicional por $Z_i$ no prefator |
|---|---:|---:|
| Cancelamento do divisor | 144 séries divergentes | 144 séries divergentes |
| Divisão por $Z_s$ | **0 séries divergentes** | 48 séries divergentes |

O ensaio termina na igualdade entre as duas expressões por ramo. A interpolação entre ramos, os outros caminhos do verificador e o limite assintótico ficam fora do teste. Examinamos o polinômio $D(S)$ separadamente abaixo.

## Ensaio adicional em uma curva com $j=0$

Para testar a correção fora do lote publicado, fixamos $y^2=x^3+2$ em $\mathbb F_{43}$, com pontos $(4,18)$, $(8,16)$ e $(13,7)$. As três abscissas são distintas e as ordenadas não se anulam. Usamos $K=7$, os mesmos parâmetros nodais $(2,3,4)$ e os oito ramos. Incluímos todos os **122** vetores inteiros $v$ com $1\le\sum_i |v_i|\le4$ e $\max_i|v_i|\le3$.

A expansão do determinante por permutações também funciona quando algum menor principal tem termo constante nulo. Por exemplo, no ramo positivo, o menor de ordem três de $(2,0,-2)$ usa as mesmas linhas e colunas que $(2,0,-1)$. Este último tem termo constante zero porque $2^2=4$ nos parâmetros nodais. Não exigimos pivôs invertíveis no ensaio adicional.

- **976 séries**, com **7.808 coeficientes** ao todo. Divergiram 720 séries com o divisor cancelado e nenhuma com a divisão correta.
- **16 séries** têm termo constante nulo e coeficiente de $S$ não nulo. Em todas elas, o cancelamento indevido já produz uma diferença no termo constante.

Esta é uma verificação finita da mesma identidade em outra família. A contagem inclui ambos os sinais dos índices, além das repetições entre ramos.

Aplicamos os mesmos 122 índices e oito ramos a $y^2=x^3+7$ sobre $\mathbb F_{1303}$, com $(1,201)$, $(2,620)$ e $(5,461)$, agora com $K=10$. A curva de ordem prima 1.249 vem da [primeira seleção de modelos pequenos](../curvas.csv). As operações aqui são novas. Foram **976 séries e 10.736 coeficientes**. Encontramos 720 divergências com cancelamento e nenhuma com divisão. As duas famílias extras usam os mesmos parâmetros nodais e compartilham o termo constante. São testes de coeficientes superiores e de índices adicionais, sem pressupor independência estatística.

## Verificação direta na referência

Além da implementação independente, reproduzimos a falha na versão [1fb2743](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/tree/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6). [reproduzir.py](reproduzir.py) confere seis SHA-256, executa o ensaio publicado, muda só a linha 35 de uma cópia de `famdet.py` e executa o mesmo ensaio novamente. A modificação é local.

```diff
-            b[hh]=acc*Z*Z.inv()*_c(sign,p,K)
+            b[hh]=acc*Z.inv()
```

O [registro dos dois ensaios](registros/origem.txt) mostra 48 falhas por campo antes e zero depois. A expressão semelhante nas linhas 170 e 298 pertence a outras funções que o teste não chama. Não modificamos essas funções nem o repositório de origem. Para comparar, veja também os [resultados independentes](registros/series.txt).

## Uma segunda diferença, fora do cálculo de (5.9)

Em [theta_eval.py, linhas 160–166](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/theta_eval.py#L160-L166), o cálculo de `Dv` usa os coeficientes finais $a_1,a_3$ junto às coordenadas variáveis. A [família do artigo](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L10-L19) pede $a_1(S)=1+(a_1-1)S$ e $a_3(S)=a_3 S$. A diferença já aparece em $S=0$.

Para separar a questão da escolha dos ramos, construímos o polinômio diretamente por $E_i=L(x_i)^2+4N(x_i)$ e $D=\prod_i E_i\prod_{i<j}(x_j-x_i)$. Com três abscissas lineares, cada $E_i$ tem grau no máximo quatro e $D$ tem grau no máximo 15. Com os coeficientes variáveis, a montagem pelas ordenadas coincide com o polinômio em todos os graus até $K$.

| Campo | $D(0)$ com coeficientes fixos | $D(0)$ da família | Soma dos coeficientes da família até $K$ | $D(1)$ exato |
|---:|---:|---:|---:|---:|
| 101 | 27 | 34 | 40 | 24 |
| 257 | 35 | 30 | 102 | 225 |
| 103 | 75 | 40 | 9 | 95 |

Mesmo usando os coeficientes da família, somar uma série truncada em $K=8$ ou $10$ pode dar um valor diferente em $S=1$. Conferimos a última coluna também por substituição direta na curva final. Esta observação diz respeito ao controle de $D$, que não entra em nenhuma das duas expressões de $W_v$ comparadas por `run_attach3.py`. Ela não explica as 144 falhas nem testa a interpolação completa do artigo.
