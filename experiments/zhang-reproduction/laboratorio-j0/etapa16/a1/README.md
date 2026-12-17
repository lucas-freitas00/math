# A1 · Colisões com raízes duplas

A [etapa 7](../../etapa7/potencias.md) determina o polo sob hipóteses que incluem discriminante não nulo na colisão. Aqui as duas equações quadráticas têm raiz dupla em $t=0$. **O excesso ímpar dá uma ordem fixa. O excesso par pode perder só parte de uma potência de $\delta$.**

| [Previsão](pre.md) | Classificação | Ensaio de multiplicação direta |
| --- | --- | --- |
| A1-C | Demonstrada | 4.896 ordens exatas |
| A1-E | Demonstrada | 4.896 ordens, 864 quedas parciais, 528 totais e 3.504 ausentes |
| A1-R | Demonstrada | 226 grafos bipartidos e 553 não bipartidos, duas escolhas por grafo |

## A1-C e A1-E · Ordem na base livre

Sobre $K[[t]]$ com $\operatorname{char}K\ne2$, use $\delta=t^q$, $q\ge1$, $X^2=\delta a$, $Y^2=\delta b$. As séries $a,b,m,H$ são escalares e $a(0)\ne b(0)$. A ordem $\nu$ é a menor ordem entre os quatro coeficientes na base $1,X,Y,XY$, com $\nu(0)=\infty$. O polo é $\max(0,-\nu)$. Ponha

$$
d=Y-X,\quad M=Y+X,\quad B=d+\delta m,\quad U=M^2-H\delta^2,\quad
F=U^r(B/\delta)^{2r+k},\quad r\ge0,\ k\ge1.
$$

Como $MB=\delta(b-a+Mm)$, vale $F=P^rB^k/\delta^k$ com $P=(b-a+Mm)^2-HB^2$. Módulo $t$, $P$ é uma constante não nula mais um nilpotente no ideal $(X,Y)$. Logo é unidade por completude e preserva a ordem. Isso dispensa supor que $\nu$ seja aditiva nos produtos.

Defina $A_n-2D_n z=(a+b-2z)^n$ em $z^2=ab$. A norma dá $A_n^2-4abD_n^2=(a-b)^{2n}$. A equação quadrática de $a+b-2z$ dá

$$
D_0=0,\quad D_1=1,\quad D_{n+1}=2(a+b)D_n-(a-b)^2D_{n-1}.
$$

Substitua $z=XY/\delta$ após inverter $t$. Então

$$
\begin{aligned}
d^{2n}&=\delta^n A_n-2\delta^{n-1}D_n XY &&(n\ge1),\\
d^{2n+1}&=\delta^n\big((A_n+2aD_n)Y-(A_n+2bD_n)X\big) &&(n\ge0).
\end{aligned}
$$

**A1-C.** Um dos dois coeficientes no parêntese é unidade. Se ambos zerassem módulo $t$, a diferença forçaria $D_n(0)=0$, depois $A_n(0)=0$, contrariando a norma. Ao expandir $B^{2n+1}$, uma cópia de $\delta m$ só acrescenta termos em $1,XY$ de ordem pelo menos $qn$. Duas ou mais dão ordem pelo menos $q(n+1)$ pelas fórmulas acima. Assim o polo é $q(n+1)$.

**A1-E.** Em $B^{2n}$ as parcelas com deslocamento têm ordem pelo menos $qn$ e seu coeficiente escalar é divisível por $\delta^{n+1}$. Quando $\nu(D_n)<q$ o termo em $XY$ decide. Caso contrário $A_n$ é unidade. Portanto o polo é

$$
q(n+1)-\min(q,\nu(D_n)).
$$

Queda total significa perder $q$ unidades de ordem. Em característica prima ímpar $p$, se $a(0)b(0)\ne0$, tome uma raiz de $ab$ após extensão das constantes. Ela se levanta coeficiente a coeficiente porque $2\sqrt{ab}$ é unidade. Para $u_\pm=a+b\pm2\sqrt{ab}$, tanto $u_\pm$ quanto a diferença são unidades e $D_n=(u_+^n-u_-^n)/(u_+-u_-)$. O primeiro zero positivo $\ell$ de $D_n(0)$, se existir, é a ordem de $(u_+/u_-)(0)$. Os demais são seus múltiplos. Para $n=\ell h$,

$$
\nu(D_n)=p^{v_p(h)}\nu(D_\ell).
$$

De fato, elevar uma unidade congruente a 1 a um expoente coprimo com $p$ preserva a ordem de sua diferença para 1 pela soma geométrica. Elevar a $p$ multiplica essa ordem por $p$. Por exemplo, para $p=3$, $q=11$, $a=1+t$, $b=2$, as quedas em $n=2,6,18$ são $1,3,9$.

## A1-R · Produtos em um multigrafo

Seja $G$ conexo sem laços com $v\ge2$ vértices e $e$ arestas orientadas arbitrariamente. Em $\mathbb Q[[t]]$ ponha $X_i^2=t a_i$, $a_i(0)>0$ e $m_{ij}$ séries escalares por aresta. Para $T=\prod_{i\to j}(X_j-X_i+t m_{ij})$, a igualdade

$$
\nu(T)=\left\lceil(e-v)/2\right\rceil
$$

vale para todas as escolhas de séries se e somente se $G$ é bipartido.

Escolher $h$ deslocamentos e uma ponta nas demais arestas deixa $o$ vértices com multiplicidade ímpar. A ordem da parcela é ao menos $(e+h-o)/2$, pois cada par de ocorrências fornece um $t$. Para $h=0$ podemos prescrever qualquer conjunto desses vértices de cardinalidade congruente a $e$ módulo 2. Basta corrigir os erros de paridade aos pares trocando a ponta escolhida nas arestas de um caminho. Escolha $o=v$ ou $v-1$ conforme a paridade. Com esse mesmo monômio, $h>0$ exige $h$ par e dá ordem maior.

Em um bipartido, inverta se necessário o sinal de cada diferença para que todas as pontas negativas pertençam à mesma classe. O sinal do produto sem deslocamentos depende então só do conjunto ímpar. As constantes $a_i(0)$ positivas impedem cancelamento nesse coeficiente.

Em um não bipartido, tome todos os $a_i=1$ e $m_{ij}=0$. Cada aresta dá $X_i T=-X_j T$. Um ciclo ímpar força $2X_i T=0$, logo $tT=0$ e $T=0$ pela base livre. A quantificação universal importa. Em 271 desses grafos a escolha $a_i=i+1+(-1)^it$, com índices desde 0 e $m_{ij}=1-t$, atingiu a cota.

## Limites e reprodução

Três extensões falharam nos controles.

- **C** com $a=b=1$, $m=H=0$, $r=q=k=1$ dá produto zero.
- **E** com $p=3$, $a=t$, $b=1$, $q=5$ dá quedas 1 e 4 em $n=3,9$. Sem a hipótese sobre $a(0)b(0)$ a regra de múltiplos preveria 3 na segunda.
- **R** com quatro arestas paralelas, $a_1=1$, $a_2=-1$ e deslocamentos nulos dá ordem 2 em vez de 1.

Execute `sh verificar.sh` nesta pasta. O [verificador](verificar.sh) confere o pré-registro e compara a [saída](esperado.txt) do [ensaio](ensaio.py) com Python 3 em modo isolado. Testamos todos os pares ordenados de constantes distintas módulo 3, 5 e 7 em quatro famílias, $1\le k\le36$. A recorrência usa somente a precisão $t^q$ para a previsão. A multiplicação direta usa polinômios completos. A regra de múltiplos teve 2.640 comparações posteriores ao primeiro zero e 72 aumentos. Testamos os 771 grafos simples conexos rotulados de dois a cinco vértices e oito multigrafos.

A motivação vem das [relações quadráticas](../../etapa6/interpolacao.md), das [exclusões na colisão](../../etapa8/frequencia.md) e das [séries formais](../../etapa9/matematica.md). Estes modelos sintéticos tratam da álgebra antes da projeção. Não se afirma que esses casos ocorram na família original.
