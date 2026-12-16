# A cota de 16 é ótima, inclusive para a família com coeficiente 7

Para o quociente de grau 3 com $a\ne0$, o máximo universal de $C$ é **16 pontos afins**. Isso corresponde a oito abscissas. Abaixo há dois exemplos de ordem prima que atingem o limite. O segundo tem $b=7$ em um corpo de 29 bits.

Usamos as hipóteses e as fórmulas de [geometria da etapa 5](../etapa5/geometria.md). Seja $p>3$ primo com $p\equiv1\pmod 3$. Para $E:y^2=x^3+b$, suponha $b\ne0$ e $n=\#E(\mathbb F_p)>3$ primo, $n\ne p$. Fixe $a\in\mathbb F_p^\times$ com $a^3=-4b$ e $\beta$ de ordem 3. Escreva $\rho(x,y)=(\beta x,y)$ e denote por $X(P)$ a abscissa no quociente de Vélu pelo núcleo com abscissa $a$. Contamos os pontos afins racionais com $X(\rho P)^3=X(P)^3$. O caso $a=0$ tem outro comportamento, com $C=n-1$.

## Dois polinômios inteiros

Ponha $t=x/a$, $t=\beta z$ e $w(z)=1-4z^3$. Como $b$ é não quadrado e $y^2=bw(z)$, cada $z$ com $\chi(w(z))=-1$ dá duas ordenadas. Aqui $\chi$ é o caráter quadrático em $\mathbb F_p$. O caso $w(z)=0$ daria torção racional de ordem 2. A condição de caráter também exclui os polos, pois $z^3=1$ implica $w(z)=-3=(2\beta+1)^2$.

Com $N(T)=T^3-2T^2+7T-3$, $D(T)=(T-1)^2$ e $H_u(T)=N(\beta T)D(T)-uN(T)D(\beta T)$, expandir e reduzir por $\beta^2+\beta+1=0$ dá

$$
\begin{aligned}
H_\beta(\beta z)&=3(\beta-1)P_3(z),\\
H_{\beta^2}(\beta z)&=-(\beta+2)P_5(z),\\
P_3(z)&=2z^3+4z^2+2z+1,\\
P_5(z)&=z^5+2z^4+3z^3+11z^2+7z+3.
\end{aligned}
$$

Os dois multiplicadores são não nulos. Como a isogenia é injetiva nos pontos racionais, $X(P)=X(\rho P)$ implicaria $P=\pm\rho P$, impossível para $x\ne0$. E $x=0$ daria torção racional de ordem 3. Portanto os dois ramos esgotam as possibilidades e

$$
C=2\#\{z\in\mathbb F_p:P_3(z)P_5(z)=0,\ \chi(w(z))=-1\}.
$$

Em particular, $C=16$ equivale às duas congruências simultâneas

$$
z^p\equiv z,\qquad w(z)^{(p-1)/2}\equiv-1
\pmod{P_3(z)P_5(z)}.
$$

De fato, a primeira garante oito raízes distintas no corpo base, porque $z^p-z$ tem todas as raízes simples. A segunda testa as oito condições de caráter de uma só vez.

## Quando é possível reduzir a cota

Os determinantes de Sylvester dão $\operatorname{Res}(P_3,P_5)=513=3^3\cdot19$ e os valores da tabela.

| Polinômio $P$ | Discriminante | $\operatorname{Res}(P,w)$ | $\prod_{P(r)=0}w(r)$ |
|---|---:|---:|---:|
| $P_3$ | $-4\cdot19$ | $24$ | $3$ |
| $P_5$ | $3^6\cdot13921$ | $10125$ | $45^2\cdot5$ |

O produto percorre as raízes com multiplicidade no fecho algébrico. Para obtê-lo, divide-se a resultante pelo cubo do coeficiente líder de $P$.

Suponha primeiro $p\notin\{19,13921\}$. Os polinômios são separáveis e sem raiz comum. Defina $(\delta_3,\nu_3)=(-19,3)$ e $(\delta_5,\nu_5)=(13921,5)$. Para $d\in\{3,5\}$ ponha

$$
L_d=\begin{cases}
2 & \text{se }\chi(\delta_d)=-1,\\
1 & \text{se }\chi(\delta_d)=1\text{ e }\chi(\nu_d)=1,\\
0 & \text{caso contrário}.
\end{cases}
$$

Então

$$
\boxed{C\le \min\left(\frac{n-1}{3},\ 16-2L_3-2L_5\right).}
$$

O primeiro termo vem da [prova por triplas](../etapa5/geometria.md). Para o segundo, um polinômio que não se decompõe completamente perde pelo menos duas raízes, pois tem um fator de grau pelo menos 2. Em particular isso ocorre quando o discriminante é não quadrado, já que uma decomposição em fatores lineares tornaria o discriminante quadrado. Se a decomposição é completa, o produto dos caracteres nas $d$ raízes é $\chi(\nu_d)$. Como $d$ é ímpar, um produto positivo impede que todas contribuam. Somar essas perdas dá a cota.

Assim, **atingir 16 exige** $\chi(-19)=\chi(13921)=1$ e $\chi(3)=\chi(5)=-1$. Em particular, $p\equiv7\pmod{12}$, pois $\chi(-3)=1$. Para $C=14$, ambos os polinômios também precisam se decompor completamente e exatamente um dos dois produtos de caracteres precisa ser positivo. Essas condições necessárias servem como filtros. As congruências polinomiais acima decidem a igualdade $C=16$.

## Os dois primos excepcionais

Em $p=19$ os máximos divisores comuns mônicos de $z^{19}-z$ com $P_3$ e $P_5$ são $(z-5)(z-6)$ e $z-6$, respectivamente. Apenas $z=5$ passa o teste de caráter. Logo $C=2$.

Em $p=13921$ não existe um exemplo com as hipóteses acima. Tome $a_0=7$, $b_0=-a_0^3/4=10355$ no corpo. Temos $b_0^{6960}=-1$. Como $b$ e $b_0$ são não quadrados e $b/b_0=(a/a_0)^3$, segue que $a/a_0$ é quadrado. Escrevendo $a/a_0=u^2$, a mudança $(x,y)\mapsto(u^2x,u^3y)$ identifica a curva de coeficiente $b_0$ com a de coeficiente $b$.

Na primeira curva, o ponto $R=(11654,12538)$ satisfaz $2R=(9308,12538)$, $3R=(6880,1383)$ e $4R=(6880,12538)=-3R$ pela lei de grupo. Logo tem ordem 7. A cota inferior de Hasse é maior que 7, o que exclui ordem prima.

## A cota é ótima nas 16 classes de sinais

Escreva $s_d=(\chi(\delta_d),\chi(\nu_d))$. Em cada célula a tabela dá o par $(C,p)$ de um exemplo de ordem prima. A linha fixa $s_3$ e a coluna fixa $s_5$.

| $s_3$ por linha e $s_5$ por coluna | $+,-$ | $+,+$ | $-,+$ | $-,-$ |
|---|---:|---:|---:|---:|
| $+,-$ | (16, 63707587) | (14, 4355311) | (12, 3924079) | (12, 515323) |
| $+,+$ | (14, 23376553) | (12, 1523521) | (10, 1936021) | (10, 93253) |
| $-,+$ | (12, 5048977) | (10, 1741381) | (8, 114661) | (8, 227653) |
| $-,-$ | (12, 13337383) | (10, 967699) | (8, 144451) | (8, 386227) |

Cada entrada atinge $16-2L_3-2L_5$. Portanto nenhum limite superior que dependa só desses quatro sinais pode melhorar a cota em qualquer das 16 classes. Dentro de uma classe, o valor de $C$ pode variar.

Para reconstruir cada modelo, tome o menor inteiro positivo $a$ com $\chi(-a)=-1$, depois $b=-a^3/4$ e $\beta=b^{(p-1)/3}$. A troca de $\beta$ por sua inversa mantém $C$. O [verificador](sinais.py) lê o CSV completo de [censo.cpp](censo.cpp) com a opção `--todas`. Ele confere a cota nos 245883 campos não excepcionais do censo até 70 milhões e trata $p=19$ separadamente. Em 996 campos, $C$ atingiu o limite da própria classe. Três desses campos atingiram o máximo global de 16.

A prova de igualdade nas 16 células dispensa confiar na contagem do censo. Para cada campo da tabela, o verificador traz raízes explícitas, confere a substituição e o caráter de cada uma e testa a ordem da curva com um ponto racional pelo argumento de Hasse abaixo. As raízes dão a cota inferior e os sinais dão a superior.

## Dois certificados de igualdade com 16 pontos

Cada linha fixa um campo, um modelo e um ponto racional auxiliar $Q$.

| $p$ | $b$ | $n$ | $a$ | $\beta$ | $Q$ |
|---:|---:|---:|---:|---:|---|
| 63707587 | 47780690 | 63720169 | 1 | 28681327 | $(4,27510797)$ |
| 463294903 | 7 | 463325689 | 248863869 | 167258714 | $(1,1211303)$ |

Em ambas as linhas, $p$ e $n$ são primos por divisão até a raiz quadrada. Verificam-se $a^3=-4b$, $\beta^2+\beta+1=0$, $Q\in E(\mathbb F_p)$ e $[n]Q=O$ por aritmética modular e duplicações e somas. Assim $Q$ tem ordem $n$ e a ordem do grupo é múltipla de $n$. Como $p+1+2\sqrt p<2n$, Hasse obriga $\#E(\mathbb F_p)=n$. Para a primeira linha, a contagem direta independente também deu $63720169$ ao somar $1+\sum_{x\in\mathbb F_p}\#\{y:y^2=x^3+b\}$.

| $p$ | Polinômio | Raízes $z$ |
|---:|---|---|
| 63707587 | $P_3$ | 36896653, 44640613, 45877906 |
| 63707587 | $P_5$ | 16388484, 26002988, 29280202, 57794460, 61656625 |
| 463294903 | $P_3$ | 29778818, 192679285, 240836798 |
| 463294903 | $P_5$ | 76316912, 78094069, 171046168, 184026731, 417105924 |

Em cada campo os oito valores são distintos. Por substituição no respectivo polinômio, todos dão zero, e por exponenciação modular todos dão $w(z)^{(p-1)/2}=p-1$ em representantes inteiros. Isso prova $C=16$ nas duas curvas. A igualdade mede a coincidência dos cubos de duas abscissas após o quociente. Mesmo no máximo, a fração dos pontos afins que passam é apenas $16/(n-1)$.
