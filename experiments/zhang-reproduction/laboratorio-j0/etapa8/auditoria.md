# Onde ocorrem os saltos do parâmetro inteiro

Para todo índice inteiro $n\ge 2$, o parâmetro $g$ de [escalas.md](escalas.md) depende apenas de $L=\lceil\log_2 n\rceil$. Os dois arredondamentos internos preservam exatamente o teto exterior. Isso permite determinar também com que frequência cada faixa do resíduo aparece, desde que se especifique como os índices são amostrados.

## Identidade exata

Escreva $x=\sqrt n$, $r=\sqrt{L/12}$, $a=\lceil x\rceil$, $d=\lceil x/r\rceil$ e $k=\lceil r\rceil$. Então

$$
g=\lceil a/d\rceil=k=\left\lceil\sqrt{\frac{\log_2 n}{12}}\right\rceil.
$$

De fato, $kd\ge kr^{-1}x\ge x$. Como $kd$ é inteiro, $kd\ge a$. Falta mostrar que $md<a$ para $m=k-1$. Se $m=0$ isso é imediato. Caso contrário, $12m^2<L\le12(m+1)^2$ e, por integridade de $L$,

$$
r-m=\frac{L-12m^2}{12(r+m)}\ge\frac1{12(2m+1)}.
$$

Consequentemente,

$$
\frac{mr}{r-m}
=m+\frac{m^2}{r-m}
\le m+12m^2(2m+1)\le37m^3
<2^{6m^2}<x.
$$

A penúltima desigualdade segue de $m\le 2^{m-1}$ e $6+3(m-1)\le6m^2$. A última segue de $n>2^{L-1}\ge 2^{12m^2}$. Assim $md<m(x/r+1)<x\le a$, como queríamos. Por fim, para qualquer inteiro positivo $j$, temos $L\le12j^2$ se e somente se $\log_2 n\le12j^2$, o que elimina o teto interno de $L$. Em particular, para $k\ge1$ o salto de $k$ para $k+1$ ocorre de $n=2^{12k^2}$ para $n=2^{12k^2}+1$.

## Frequência dos resíduos

Usando $a/d=r+O(r^2/x)$ na fórmula de [segunda ordem](escalas.md), obtemos

$$
R_n=\frac{\log_2 F(n)-\sqrt{12}\, X_n}{\sqrt n}
= Z_L + o(1),\qquad Z_L=6(\lceil r\rceil-r).
$$

**Um índice por expoente.** Se $n=2^L$ e $L$ percorre os inteiros de $1$ a $M$, a distribuição empírica de $R_n$ tende à uniforme em $[0,6]$. Com efeito, no bloco $12(k-1)^2<L\le12k^2$, a condição $6a_0\le Z_L<6b_0$ para $0\le a_0<b_0\le1$ equivale a $k-b_0<r\le k-a_0$. A contagem exata é

$$
\left\lfloor12(k-a_0)^2\right\rfloor
-\left\lfloor12(k-b_0)^2\right\rfloor.
$$

Somando os primeiros $K$ blocos obtemos $12K^2(b_0-a_0)+O(K)$ ocorrências entre $12K^2$ expoentes. Um bloco incompleto acrescenta no máximo $24K+12$ expoentes. A perturbação $o(1)$ preserva o limite das proporções porque podemos ampliar e encolher cada intervalo por uma margem arbitrariamente pequena.

**Todos os inteiros com o mesmo peso.** Se $n$ percorre $2,\ldots,N$, a distribuição empírica de $R_n$ não converge. Fixe $0<\theta<1$, $L_k=\lfloor12(k+\theta)^2\rfloor$ e $N_k=2^{L_k}$. Para qualquer inteiro fixo $J>0$, a fração de índices até $N_k/2^J$ é no máximo $2^{-J}$. Em todo o restante, $L_k-J<L\le L_k$, logo $r=k+\theta+O((J+1)/k)$. Nessa parte, $R_n$ tende uniformemente a $6(1-\theta)$. Tomando primeiro $k$ e depois $J$ arbitrariamente grandes, a distribuição concentra-se em um ponto que depende da subsequência. Para $\theta=1/4$ e $3/4$, os pontos são $4{,}5$ e $1{,}5$.

## Controles independentes

Conferimos $(k-1)d<a\le kd$ em todos os $1\,048\,575$ índices de $2$ a $2^{20}$ e nos extremos $2^{L-1}+1$ e $2^L$ de cada um dos primeiros 4.096 intervalos. Para conferir a contagem por bloco, enumeramos separadamente os expoentes com a identidade $\lfloor Z_L\rfloor=6k-\lceil\sqrt{3L}\rceil$.

| $K$ | Expoentes | $[0,1)$ | $[1,2)$ | $[2,3)$ | $[3,4)$ | $[4,5)$ | $[5,6)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 192 | 40 | 36 | 32 | 32 | 28 | 24 |
| 16 | 3.072 | 544 | 528 | 512 | 512 | 496 | 480 |
| 64 | 49.152 | 8.320 | 8.256 | 8.192 | 8.192 | 8.128 | 8.064 |
| 256 | 786.432 | 131.584 | 131.328 | 131.072 | 131.072 | 130.816 | 130.560 |

A tabela mede $Z_L$. A aproximação por $R_n$ é assintótica e a substituição pode mudar a faixa de um termo individual. Os índices descrevem o fator explícito $F$ da cota de Zhang. Essas frequências não representam uma distribuição de chaves nem tempos de execução.

## Reprodução dos controles com aritmética inteira

Execute `python3 -IBS auditoria.py` nesta pasta. O [programa](auditoria.py) confere os tetos e a contagem de cada faixa por dois métodos. A [saída de referência](registros/auditoria.txt) dá $K$, o número de expoentes e os seis totais.
