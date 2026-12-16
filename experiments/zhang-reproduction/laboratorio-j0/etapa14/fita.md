# Uma cota mais estreita para a varredura

**Sob as cinco cotas da análise de Zhang, o fator comum $H^4+H^3$ basta para $H\ge6$. É o menor coeficiente uniforme da expressão abstrata quando só essas cotas e as relações de ordem indicadas estão disponíveis.** O argumento melhora uma desigualdade auxiliar. Não muda o programa, o número de transições realizadas ou a constante principal.

[Prova em Lean](Fita.lean) · [Contagens por caixa](registros/caixas.csv) · [Resumo](registros/resumo.csv) · [Localidade](registros/localidade.csv)

## 1. Enunciado

Partimos da [seção 10 da v1](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L105-L154) e de [Schedule e scan_algebra](../../../../lean/ec-dlog-sqrt12/RateSqrtTwelve.lean#L197-L264). A prova original estabelece $H^5(UV+VW)$ para $H\ge16$. A parcela em exame é

$$
E=H\left[(G+N+1)(1+S+A)+N(L+1)(1+A)\right].
$$

Todas as grandezas da aplicação são não negativas, $1\le V\le U$, $1\le W$ e

$$
G\le HU,\quad S\le HV,\quad N\le HV,\quad L\le HW,\quad A\le H.
$$

$G$ conta operações externas, $S$ o espaço externo, $N$ as chamadas, $L$ o trabalho por chamada e $A$ o espaço local. A v1 usa $U=Y^8$, $V=Y^2$, $W=Y^4 n^{d/2}$ e $H=2^{C\sqrt n}$, com uma constante comum $C$. O argumento abaixo também vale para valores reais que satisfaçam as hipóteses.

## 2. Prova

Separe o termo $N(1+A)$ de $NL(1+A)$. Seguem as três desigualdades

$$
\begin{aligned}
(G+N+1)(1+S+A)&\le(2H+1)^2UV,\\
N(1+A)&\le H(1+H)UV,\\
NL(1+A)&\le H^2(1+H)VW.
\end{aligned}
$$

Multiplicando por $H$, obtemos $E\le A_HUV+B_HVW$, com

$$
A_H=5H^3+5H^2+H,\qquad B_H=H^4+H^3.
$$

Para $H=6+t$ e $t\ge0$, vale $B_H-A_H=H(t^3+14t^2+55t+41)>0$. Portanto

$$
E \le (H^4+H^3)(UV+VW) < H^5(UV+VW).
$$

A primeira passagem usa $V\le U$ e $U,V\ge1$. Separar o custo fixo da chamada evita que ele multiplique arbitrariamente o termo proporcional a $W$. Os lemas `separar`, `margem`, `cota` e `comparar` verificam essa dedução em anéis comutativos linearmente ordenados.

## 3. O fator comum é ótimo nesse domínio

Fixe $H\ge6$, tome $U=V=1$ e sature as cinco cotas. Para $W\ge1$,

$$
\frac{E}{UV+VW}=\frac{A_H+B_HW}{1+W}\longrightarrow B_H.
$$

Essa família certifica o supremo. Para qualquer racional $p/q<B_H$ com $H,p,q$ inteiros, $p\ge0$ e $q>0$, o valor $W=p+1$ já ultrapassa $p/q$. Os lemas `familia` e `testemunha` e os [3.980 testes racionais](registros/conferencia.txt) conferem a construção. Em particular, tirar o termo $H^3$ falha. Para $H=5$ e $U=V=W=1$, a escolha saturada dá $E=1.505$, acima de $2B_5=1.500$. Logo seis é o menor limiar **inteiro** para a fórmula valer dali em diante.

$U=V=1$ é uma escolha admissível para a desigualdade abstrata. A família de teste não precisa ser realizável por uma curva de Zhang. Essa distinção impede transformar a prova de otimalidade do fator em um limite inferior de execução.

## 4. Efeito no tempo assintótico

Para $H=16$, o fator da prova original vale 1.048.576. O substituto vale 69.632. Trata-se de um exemplo algébrico. Nenhuma aceleração física foi medida. Para $H=2^{C\sqrt n}$,

$$
\log_2 B_H=4C\sqrt n+\log_2(1+2^{-C\sqrt n}).
$$

Tanto essa expressão quanto $5C\sqrt n$ dão zero no limite após divisão por $X_n=\sqrt{n\log_2 n}$. Logo o refinamento atua abaixo da escala da constante principal. O valor de $C$ também depende das hipóteses sobre as etapas anteriores.

## 5. Contagem independente e controles de localidade

O [painel](auditoria.cpp) percorre $H=1,\ldots,8$, $1\le V\le U\le4$, $1\le W\le4$ e todos os quíntuplos inteiros não negativos dentro das cinco cotas. O [verificador](conferir.py) soma por uma via distinta. Como a expressão é afim em cada coordenada, a média na caixa é o valor no centro. A monotonicidade fixa o máximo no vértice superior. Para contar excedências, o programa isola a desigualdade em $G$ e conta os inteiros do intervalo resultante. Os 320 registros foram conferidos. A cota com dois coeficientes atingiu igualdade 32 vezes.

A [prova original de localidade](../../../../lean/ec-dlog-sqrt12/LocalTape.lean#L272-L287) assume que a cabeça fica na região permitida até voltar à origem. Comparamos 86.870 pares por modo de um modelo binário pequeno. O lado esquerdo de 1 a 8 bits permanece idêntico. À direita, comparamos a cadeia nula com todas as cadeias não nulas do mesmo comprimento.

| Modo | Saídas diferentes | Durações diferentes | Pares com visita ao exterior |
|---|---:|---:|---:|
| Cálculo confinado | 0 | 0 | 0 |
| Lê e descarta o bit externo | 0 | 0 | 86.870 |
| Parada depende desse bit | 0 | 43.690 | 86.870 |
| Saída depende desse bit | 43.690 | 0 | 86.870 |

As duas primeiras linhas mostram que comparar somente o resultado e a duração pode deixar escapar um acesso externo. O teste sintético examina esse critério lógico. Para a máquina completa ainda seria preciso demonstrar o conjunto de endereços visitados, inclusive no teste de parada. A independência aqui é de acesso à memória durante uma chamada. Nenhuma hipótese de independência probabilística dos nós é necessária para somar os limites de pior caso.
