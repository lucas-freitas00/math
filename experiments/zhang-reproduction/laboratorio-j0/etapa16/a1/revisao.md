# A1 revisa [A2](../a2/prova.md)

Não encontrei erro. Em C e E as diferenças entre raízes são unidades. Em R, o critério decide se o polo livre atinge $m$, sem determinar todos os polos menores. Na contagem independente por componentes, $C_1=F_0=1$ e $C_j=j^{j-2}+\sum_{\ell\ge4\ {\rm par}}^j\binom j\ell(\ell-1)!\,\ell j^{j-\ell-1}/2$ para $j\ge2$, por Cayley e florestas com raízes no ciclo. Separar a componente do vértice 1 dá $F_n=\sum_{j=1}^n\binom{n-1}{j-1}C_jF_{n-j}$. Obtive $2,7,41,366$ nos tamanhos 2 a 5, total 416.

Em R, $B_{ij}/(x_ix_j)=Y_i/x_i-Y_j/x_j+10(1/x_i-1/x_j)$. Isso liga os modelos, mas a positividade de [A1-R](README.md) não se transfere a $\mathbb F_{101}$. Tome $x_i=1+3i^2t$, $Q=(0,10)$ e as nove arestas bipartidas abaixo. A extrapolação daria polo 8. O polo é **7**.

No produto dos $B_{ij}$, para sobrar $Y_1\cdots Y_k$ após escolher $h$ parcelas escalares, a ordem é pelo menos $(9+h-k)/2$. Logo em ordem 1 só cabe $k=7$ com $h=0$. Em ordem 2 para $k=5$ também é preciso $h=0$. Basta usar $B_{ij}\equiv Y_i-Y_j\bmod t$ nas escolhas de variáveis e $Y_i^2\equiv9i^2t\bmod t^2$. O sinal é constante em cada suporte pela bipartição $\{1,2,6\}$ e seu complemento, com três arestas invertidas para impor $i<j$. A enumeração dá $-1818\equiv0$ e $729081\equiv63$, respectivamente. Assim a ordem do numerador é 2. Cada ramo ainda tem polo 9 em $u$.

~~~python
from itertools import product
from math import prod
E = [(1,3),(1,5),(2,4),(2,5),(2,7),(3,6),(4,6),(5,6),(6,7)]
def coef(k):
    soma = 0
    for s in product(*E):
        if all(s.count(i)%2 == (i <= k) for i in range(1,8)):
            soma += prod(1 if v == i else -1 for v,(i,j) in zip(s,E)) * prod((9*i*i)**(s.count(i)//2) for i in range(1,8))
    return soma
assert (coef(7),coef(5)) == (-1818,729081)
~~~
