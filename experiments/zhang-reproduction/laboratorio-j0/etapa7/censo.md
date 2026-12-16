# Quando o número de colunas impede o cancelamento

O [critério por divisores](divisores.md) implica um limite geométrico. **Dois fatores só podem cancelar todos os polos em até quatro colunas ativas.** Se a dimensão $d\ge3$ for fixa e os dois índices variarem livremente com norma $\ell^1$ até $H$, a fração de produtos com cancelamento total genuíno é $\Theta_d(H^{6-2d})$. Isso descreve um espaço de vetores livres. O [artigo, seção 4](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L75-L109) combina índices dependentes. As frequências abaixo não medem as somas do artigo nem o custo de avaliá-las.

## Um limite para qualquer número de fatores

Transforme as linhas de índices do produto em vetores reais. Para $W_v$ use a própria linha $v$, exceto se $v=a(e_i+e_j)$ com $a\ne0$, caso em que a multiplique por $\sqrt{1-a^{-2}}$. Para $C_{b,v}$ use $\sqrt{b^2-1}\,v$. Uma potência positiva $k$ pode ser representada multiplicando a linha por $\sqrt{k}$. Remova as linhas com no máximo uma entrada não nula, pois nada acrescentam fora da diagonal. Consideramos produtos não nulos no anel universal.

Sejam $u_i$ as colunas resultantes. Para $i\ne j$ temos exatamente $h_{ij}=\langle u_i,u_j\rangle$ na notação de [divisores.md](divisores.md). A correção na linha excepcional funciona porque seu único produto entre duas posições não nulas passa de $a^2$ para $a^2-1$. Chamamos de **ativas** as colunas não nulas. Denote por $m$ seu número e por $\rho$ o posto real da matriz. Se o produto é regular, então

$$
m\le 2\rho.
$$

De fato, para $m>0$ normalize cada coluna ativa a comprimento um e tome sua matriz de Gram $G$. Fora da diagonal $-1\le G_{ij}\le0$, logo $G_{ij}^2\le-G_{ij}$. Como a soma de todas as entradas de $G$ é o quadrado da norma da soma das colunas normalizadas, $\operatorname{tr}(G^2)\le2m$. Aplicar Cauchy aos $\rho$ autovalores positivos dá $m^2\le\rho\operatorname{tr}(G^2)\le2m\rho$. Em caso de igualdade, a soma das colunas normalizadas é zero e os produtos fora da diagonal são 0 ou $-1$. Portanto cada coluna tem uma oposta e as demais são ortogonais a ela. Essa é a [cota clássica para vetores com produtos internos não positivos, lema 3](https://people.csail.mit.edu/dmoshkov/courses/codes/lec4-venkat.pdf#page=2).

**Quando sobram polos.** Para $\rho>0$, escreva $m=2\rho q+r$, $0\le r<2\rho$. O número $e$ de pares com $h_{ij}>0$ satisfaz

$$
e\ \ge\ (2\rho-r)\binom q2 + r\binom{q+1}2
   = qm-\rho q(q+1).
$$

Com efeito, ligue duas colunas quando seu produto interno é não positivo. Qualquer clique tem até $2\rho$ vértices pelo argumento acima. O [teorema de Turán, Y. Zhao, teorema 1.2.4](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=34) limita o número de arestas pelo do grafo completo com $2\rho$ partes tão equilibradas quanto possível. Os pares que faltam são justamente os com polo. Pode-se substituir $\rho$ por um limite superior, como o número de linhas mantidas. O resultado conta pares distintos. A ordem do polo em cada par pode ser maior que um.

## Censo de dois fatores

O [programa C++20 com OpenMP](censo.cpp) percorre $W_vW_w$ com $0<\|v\|_1,\|w\|_1\le H$ em $\mathbb Z^d$. A primeira entrada não nula de cada índice é positiva porque a troca global de sinal preserva polos. Os pares de índices são **não ordenados, com repetição**. Não identificamos permutações de colunas ou produtos com o mesmo valor como função. A tabela mostra o maior $H$ de cada dimensão. As linhas de uma mesma dimensão no [CSV](registros/censo.csv) são cumulativas.

| $d$ | $H$ | Produtos | Já regulares separadamente | Cancelamento total genuíno | Parcial | Nenhum, com polo |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 16 | 4.525.536 | 84.666 | 407.184 | 2.320.296 | 1.713.390 |
| 4 | 12 | 34.615.360 | 101.475 | 300.027 | 22.773.573 | 11.440.285 |
| 5 | 8 | 21.362.916 | 54.615 | 70.750 | 12.648.810 | 8.588.741 |
| 6 | 6 | 10.100.265 | 38.226 | 25.980 | 4.642.606 | 5.393.453 |

Sejam $A$ a soma das ordens positivas dos dois fatores antes da multiplicação e $B=\sum_{i<j}\max(0,h_{ij})$ a soma após multiplicá-los. A ordem positiva aqui significa a multiplicidade do polo.

- `ja_regulares` conta $A=0$. Os cancelamentos totais genuínos têm $A>0$ e $B=0$. São `estritos` se todo par que tinha polo termina com $h_{ij}<0$, ou de `fronteira` se algum desses pares termina em zero. O produto $UW$ da sexta rodada é estrito. Já $W_{(2,2,0)}W_{(1,-3,0)}$ está na fronteira, graças à correção $4-1=3$.
- `parciais` conta $0<B<A$ e `nenhum` conta $A=B>0$. A coluna `ordens_canceladas` soma $A-B$ em todos os produtos.
- Entre os cancelamentos totais genuínos, `duplo` conta os produtos em que ambos os fatores tinham polo. As colunas `m2,m3,m4` separam os totais pelo número de colunas ativas.
- `corrigidos` conta produtos com pelo menos uma linha excepcional. `mudam` conta os que seriam considerados irregulares ao esquecer a correção, e `mudam_sem_unidade` restringe esses casos a duas linhas mantidas.
- `forcados` conta produtos cuja cota de Turán é positiva, usando o número de linhas mantidas em vez do posto. `justos` conta quantos deles atingem essa cota.

Por exemplo, em $d=4,H=12$, os 300.027 cancelamentos totais se repartem em 251.190 estritos e 48.837 de fronteira. A correção altera a regularidade de 2.373 produtos, 84 deles sem fator unitário. Nenhuma redução assintótica do tempo do algoritmo de Zhang decorre desses totais.

## Verificações por contagem independente

Escreva $a=\binom d2$, $T(n)=n(n+1)/2$ e $I=\mathbf1_{H\ge2}$. Os controles são feitos em cada norma de 1 ao limite, inclusive nas normas não impressas.

1. Há $N(d,H)=\sum_{k\ge1}2^{k-1}\binom dk\binom Hk$ índices por escolha do suporte, sinais e composição da norma. Há $T(N)$ pares. Um índice sem polo tem uma posição, duas de sinais opostos ou é $e_i+e_j$. Assim $R=dH+a(\binom H2+I)$ índices são regulares. Eles geram $T(R)$ produtos já regulares. Os $a\lfloor H/2\rfloor$ índices excepcionais dão $T(N)-T(N-a\lfloor H/2\rfloor)$ produtos corrigidos.
2. Para um par fixo de posições, sejam $f_-(x)$ e $f_+(x)$ as contagens de contribuições $-x$ e $x$, para $x>0$. A primeira soma $1+2N(d-2,H-u-v)$ sobre $u,v>0$, $uv=x$, $u+v\le H$. A segunda começa com a mesma contagem e desloca uma ocorrência de $j^2$ para $j^2-1$ por $1\le j\le H/2$, descartando o zero. A economia total é $a\sum_{x,y>0} f_+(x)f_-(y)\min(x,y)$. Com $d=2$ nas duas distribuições e restrição $x\le y$, a soma das contagens $a\sum f_+(x)f_-(y)$ dá `m2` para a dimensão original.
3. Uma unidade $e_i+e_j$ altera o veredito se o outro fator é regular e não traz contribuição negativa em $ij$. Há $aI(R-\binom H2)-\binom{aI}2$ desses pares após descontar repetições. Com $j\ge2$, um índice $j(e_i+e_k)$ só altera o veredito se $w_iw_k=1-j^2$. As entradas $w_i,w_k$ têm sinais opostos, então qualquer outra entrada não nula criaria um polo. Isso acrescenta $a$ vezes o número de pares ordenados de inteiros positivos $u,v$ com $uv=j^2-1$, $u+v\le H$, somado sobre $2\le j\le H/2$.

## Quatro colunas e a taxa de crescimento

Um cancelamento total genuíno exige duas linhas mantidas. Se houver quatro colunas ativas, a igualdade no limite geométrico exige dois pares antipodais após normalização. Nenhuma linha pode ter suporte de tamanho dois, pois as duas retas seriam os eixos, sem cancelamento entre fatores. Logo não há correção. As quatro colunas inteiras são, a menos de permutação,

$$
k(u,v),\quad -l(u,v),\quad m'(-v,u),\quad -n(-v,u)
$$

com $u,v,k,l,m',n>0$ e $\gcd(u,v)=1$. Para $t=k+l$, $z=m'+n$, as duas normas são $ut+vz$ e $vt+uz$. Há $4!$ maneiras de alocar as colunas e um fator divisor 8 pelos sinais das linhas e pela troca dos dois fatores, que atuam livremente pois as linhas são independentes. O controle exato de `m4` é, portanto,

$$
3\binom d4
\sum_{\substack{u,v>0,\ \gcd(u,v)=1\\t,z\ge2,\ ut+vz\le H,\ vt+uz\le H}}
(t-1)(z-1).
$$

Para $d$ fixo essa contagem é $O_d(H^4)$. Com $u+v=c$, há menos de $c$ opções para $u,v$ e $t+z\le2H/c$, dando uma soma limitada por uma constante vezes $H^4\sum_{c\ge2}c^{-3}$. Os casos de duas e três colunas têm no máximo $O_d(H^4)$ e $O_d(H^6)$ produtos, por contagem direta das entradas nessas colunas.

O expoente seis é atingido. Em três posições, tome as linhas $(1,-1,-1)$ e $(1/8,2,-2)$. Os três produtos internos de colunas são estritamente negativos e cada linha tem um par de entradas de mesmo sinal. Divida as duas linhas por 8. Ambas ficam no interior da bola unitária de norma $\ell^1$. Uma caixa aberta de dimensão seis ao redor dessas entradas preserva todas as desigualdades e sinais. Dilatada por $H$, contém $\Omega(H^6)$ pares inteiros com cancelamento total genuíno, mesmo após identificar sinais e a ordem dos fatores. Assim, em toda dimensão fixa $d\ge3$, a contagem é $\Theta_d(H^6)$. Como $T(N)=\Theta_d(H^{2d})$, a fração é $\Theta_d(H^{6-2d})$. Esse limite mantém $d$ fixo. Não é uma estimativa uniforme em dimensão crescente.

## Reprodução

```sh
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -Werror -fopenmp censo.cpp -o /tmp/censo7
OMP_NUM_THREADS=9 /tmp/censo7 > /tmp/censo7.csv
cmp /tmp/censo7.csv registros/censo.csv
```

Os resultados foram idênticos com uma e nove threads e com AddressSanitizer e UndefinedBehaviorSanitizer.
