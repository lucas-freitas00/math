# O que o arredondamento esconde na taxa de Zhang

**Mesmo no fator explícito da seção 10, o termo dominante deixa uma oscilação de ordem $\sqrt n$ no logaritmo.** Demonstramos que o resíduo normalizado tem todo o intervalo $[0,6]$ como conjunto de limites subsequenciais. A afirmação diz respeito a uma expressão do limite superior. O tempo real do algoritmo permanece indeterminado por essa expressão.

## Qual grandeza foi estudada

O [preprint, seção 1](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/introduction.tex#L8-L32) usa $n=3+\lceil\log_2 q\rceil$ e $X_n=\sqrt{n\log_2 n}$. Aqui tratamos $n$ como índice inteiro abstrato. A [seção 10](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L142-L166) apresenta

$$
T\le 2^{O(\sqrt n)}F(n),\qquad
F(n)=Y^{10}+Y^6 n^{d/2}.
$$

Na convenção do artigo, a cota $L_q[1/2,\sqrt{12}]$ significa que $\log_2 T\le(\sqrt{12}+o(1))X_n$ quando $q\to\infty$. O enunciado de existência formalizado admite uma constante positiva genérica. O artigo apresenta a cota explícita em um segundo teorema por análise matemática, ainda à espera de revisão humana.

A [regra inteira da seção 4](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L27-L37) fixa

$$
a=\lceil\sqrt n\rceil,\quad
d=\left\lceil\sqrt{12n/\lceil\log_2 n\rceil}\right\rceil,\quad
g=\lceil a/d\rceil,\quad h=2\lceil n/(2a)\rceil,\quad Y=(2^h+1)^g.
$$

O [suplemento em Lean](../../../../lean/ec-dlog-sqrt12/RateSqrtTwelve.lean#L104-L124) dá o limite de $\log_2 F/X_n$ e distingue esse fator da expressão multiplicada por $2^{C\sqrt n}$. A dedução abaixo investiga o termo seguinte na escala de $n$. A [análise anterior](../etapa7/complexidade.md) trata da influência do grau na taxa dominante.

## Prova da oscilação

Ponha $x=\sqrt n$, $u=\sqrt{\log_2 n/12}$, $r=\sqrt{\lceil\log_2 n\rceil/12}$ e $\eta_n=\lceil a/d\rceil-a/d$. Temos $0\le\eta_n<1$, $r-u=O(1/r)$ e

$$
d=x/r+O(1),\qquad a/d=r+O(r^2/x),\qquad
h=x+O(1),\qquad \log_2 Y=x(r+\eta_n)+O(r^2).
$$

De fato, $a=x+O(1)$ e $0\le d-x/r<1$ dão a segunda estimativa após a divisão. Para a última, basta usar $g=a/d+\eta_n$ e $\log_2(2^h+1)=h+O(2^{-h})$.

Escreva $A=10\log_2Y$ e $B=6\log_2Y+(d/2)\log_2 n$. O quociente $(B-A)/x$ é $6u^2/r-4(r+\eta_n)+O(r^2/x)=2r+O(1)$, positivo para $n$ suficientemente grande. Assim $\log_2 F=B+O(1)$. Como $\sqrt{12}X_n=12xu$, obtemos

$$
R_n:=\frac{\log_2 F(n)-\sqrt{12}X_n}{\sqrt n}
=6\eta_n+6\frac{(r-u)^2}{r}+O(r^2/x)
=6\eta_n+o(1).
$$

Logo todo limite subsequencial está em $[0,6]$. Para cada $0<\theta<1$, escolha $n_k=2^{\lfloor12(k+\theta)^2\rfloor}$. Então $u=r=k+\theta+O(1/k)$ e $a/d=k+\theta+o(1)$. Para $k$ grande, $g=k+1$, de onde $R_{n_k}\to 6(1-\theta)$. Para os extremos, duas escolhas dão uma verificação direta.

- Em $n=2^{12k^2}$, $a=x$ e $d=\lceil x/k\rceil$. Assim $k-O(k^2/x)\le a/d\le k$, $g=k$ eventualmente e $R_n\to0$.
- Em $n=2^{12k^2+1}$, $r-k=1/(12(r+k))$ domina o erro $O(k^2/x)$ de $a/d-r$. Então $k<a/d<k+1$ eventualmente, $\eta_n\to1$ e $R_n\to6$.

O terceiro caso do ensaio é $\theta=1/2$, com $R_n\to3$. Os três conjuntos têm a mesma taxa dominante porque $\log_2 F/X_n=\sqrt{12}+R_n/\sqrt{\log_2 n}$.

## Controle numérico com intervalos inteiros

Execute `python3 -IBS escalas.py` nesta pasta. O [programa](escalas.py) emite 36 linhas para as três sequências. A coluna `log2_n` é o expoente $L$ de $n=2^L$. Cada linha dá limites inferiores e superiores para $R_n$ e para $\log_2 F/X_n$. Os índices não representam medições em curvas.

| $k$ | $R_n$ em $L=12k^2$ | $R_n$ em $L=12k^2+1$ | $R_n$ em $L=12k^2+12k+3$ |
|---:|---:|---:|---:|
| 2 | $[0,0{,}000001]$ | $[5{,}875644,5{,}875645]$ | $[3,3{,}000001]$ |
| 8 | $[0,0{,}000001]$ | $[5{,}968760,5{,}968761]$ | $[3,3{,}000001]$ |
| 64 | $[0,0{,}000001]$ | $[5{,}996093,5{,}996094]$ | $[3,3{,}000001]$ |

O cálculo dispensa construir $Y$ ou $F$ nas linhas grandes. Tome $m=\max(20gh,12gh+Ld)$. Como $0<\log_2(1+2^{-h})<2^{1-h}$ e $\max(A,B)\le\log_2 F\le\max(A,B)+1$, vale

$$
m\le 2\log_2 F<m+2+20g\,2^{1-h}.
$$

O programa confere $20g\,2^{1-h}<10^{-9}$ nos 36 casos. Para a coluna `termo`, os dois candidatos inteiros do máximo diferem por pelo menos uma unidade se forem distintos. Em caso de empate a correção positiva favorece o termo externo. Para os intervalos, divisões inteiras e raízes quadradas inteiras arredondam cada extremo para fora. Só nas três primeiras linhas há ainda uma verificação direta de $F$ com precisão decimal de 50 dígitos.

## O que seria necessário para falar em tempo

O resíduo acima já aparece antes do fator omitido. Multiplicar $F$ por $2^{C\sqrt n}$ desloca $R_n$ em $C$ e preserva o limite $\sqrt{12}$ para qualquer constante fixa $C$. A expressão assintótica não escolhe esse $C$. Além disso, alterar uma quantidade finita de valores de uma função de custo positiva preserva sua taxa no infinito, seja qual for a magnitude das alterações.

Há uma distinção adicional. O [relógio da especificação](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/formal.tex#L15-L21) limita as transições de uma máquina abstrata. O [fim da prova](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L166-L177) pode até elevar o relógio ao termo assintótico por meio de um máximo. Portanto, para avaliar desempenho concreto seria preciso identificar o ramo executado, conhecer as constantes e medir o trabalho integral no modelo de recursos escolhido. Este estudo não fornece uma previsão de segundos nem uma conversão em bits de segurança.
