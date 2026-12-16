# Quando a composição percorre a órbita conjunta?

**As ordens individuais não bastam para decidir.** Seja $n$ primo, com $n-1=192R$ e $\gcd(R,6)=1$. No grupo cíclico $G=\mathbb F_n^\times$, sejam $t,d$ de ordens $32R$ e $3R$. Estudamos as permutações $z\mapsto tz$ e $z\mapsto dz$. Ponha

$$
H=\langle t,d\rangle,\qquad L=96R,\qquad u_+=td,\qquad u_-=t/d.
$$

Como $G$ é cíclico, a ordem de $H$ é o mínimo múltiplo comum das duas ordens, ou seja, $L$. Cada órbita conjunta é uma classe lateral $zH$. A multiplicação por $u_\pm$ divide cada uma em exatamente

$$
\Delta_\pm=\frac{L}{\operatorname{ord}(u_\pm)}
$$

ciclos de mesmo comprimento. A composição $td$ percorre a órbita conjunta inteira se e somente se $\Delta_+=1$.

## Onde o período pode diminuir

Os elementos $t^R$ e $d^R$ têm ordens coprimas 32 e 3. Por isso $u_\pm^R$ tem ordem 96. Segue que $96\mid\operatorname{ord}(u_\pm)$ e $\Delta_\pm\mid R$. Além disso, $t^{96}$ e $d^{96}$ têm ambos ordem $R$ e geram o mesmo subgrupo. É ali que pode haver cancelamento.

Para cada divisor $e$ de $R$, vale o teste exato

$$
e\mid\Delta_\pm
\quad\Longleftrightarrow\quad
u_\pm^{L/e}=1
\quad\Longleftrightarrow\quad
t^{L/e}=d^{\mp L/e}.
$$

A primeira equivalência decorre de $\operatorname{ord}(u_\pm)\mid L/e$. Para decidir se o período é máximo basta testar os divisores primos de $R$. Para obter o defeito inteiro, testa-se para cada primo a maior potência que satisfaz a igualdade.

## Por que os dois defeitos são coprimos

O quociente $u_+/u_-=d^2$ gera $\langle d\rangle$ porque $3R$ é ímpar. Recuperamos também $t=u_+/d$. Logo $\langle u_+,u_-\rangle=H$ e

$$
L=\operatorname{mmc}\bigl(L/\Delta_+,L/\Delta_-\bigr)
=\frac{L}{\gcd(\Delta_+,\Delta_-)}.
$$

Portanto um mesmo primo nunca reduz os dois períodos. Quando $R$ é potência de um único primo, pelo menos uma das duas composições percorre cada órbita conjunta inteira.

## Contraexemplo e controle com as mesmas ordens

Tome $n=2113$, $R=11$ e $d=19$. O número 2113 é primo por divisão pelos primos até 43. Em ambos os casos abaixo, $t$ tem ordem 352 e $d$ tem ordem 33.

| $t$ | $td$ | $t/d$ | Ordem de $td$ | Ordem de $t/d$ | $(\Delta_+,\Delta_-)$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 54 | 1026 | 1671 | 96 | 1056 | $(11,1)$ |
| 27 | 513 | 1892 | 1056 | 1056 | $(1,1)$ |

Em ambos os casos a enumeração a partir de 1 encontrou os mesmos 1.056 resíduos com os geradores $t,d$ e com $u_+,u_-$. Na primeira linha, $54^{96}\equiv520$ e $19^{96}\equiv256$, com $520\cdot256\equiv1\pmod{2113}$. A composição deixa 11 ciclos de 96 resíduos dentro de cada órbita conjunta.

Para conferir os valores sem enumerar órbitas, verifique $a^m\equiv1\pmod{2113}$ para cada ordem $m$ da tabela e para as duas ordens individuais. Para cada primo $\ell\mid m$, deve valer $a^{m/\ell}\not\equiv1\pmod{2113}$. Por exemplo, $1026^{48}\equiv2112$ e $1026^{32}\equiv438$, o que certifica o período 96 após o retorno.
