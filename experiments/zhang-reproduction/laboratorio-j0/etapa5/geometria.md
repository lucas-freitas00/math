# Que parte da rotação cúbica sobrevive ao quociente?

Seja $E:y^2=x^3+b$ sobre $\mathbb F_p$, com $p>3$ primo, $p\equiv1\bmod 3$, $b\ne0$ e $n=\#E(\mathbb F_p)$ primo, $n>3$, $n\ne p$. Fixe $\beta$ de ordem 3 em $\mathbb F_p^\times$ e $\rho(x,y)=(\beta x,y)$. Para uma isogenia de grau 3 definida sobre o corpo base, escreva $f:E\to E'$ e $X(P)=x(f(P))$ no modelo curto de Vélu.

**Resultado.** A duplicação e o sinal conservam seus períodos sob $f$. Já a igualdade $X(\rho P)^3=X(P)^3$ vale para todos os pontos racionais afins exatamente quando $\rho$ preserva o núcleo. Nos demais casos, **nenhuma tripla** $P,\rho P,\rho^2P$ conserva a igualdade nas três arestas. O número $C$ de pontos afins em que a igualdade vale satisfaz

$$
C\le \min\left(16,\frac{n-1}{3}\right)
$$

nesses casos. A prova independe do limite de primos do censo.

## Núcleos definidos no corpo base

Como $p>3$, os graus 2 e 3 são separáveis. O núcleo geométrico tem tantos elementos quanto o grau e é estável pelo Frobenius $\pi$ se a isogenia está definida sobre $\mathbb F_p$. Em grau 2, o único ponto não nulo do núcleo seria racional, o que contraria a ordem ímpar de $E(\mathbb F_p)$.

Em grau 3, o núcleo é $K_a=\{O,Q,-Q\}$ com $a=x(Q)$. Ele é estável se e somente se $a\in\mathbb F_p$. Para $Q=(a,v)$ com $v\ne0$, a condição $x(2Q)=a$ equivale a $2Q=-Q$, pois $2Q=Q$ exigiria $Q=O$. Pela tangente,

$$
\frac{9a^4}{4(a^3+b)}-2a=a
\quad\Longleftrightarrow\quad
a(a^3+4b)=0.
$$

Nenhuma raiz anula o denominador. Há um núcleo com $a=0$ e, se $-4b$ é cubo, mais três. Todos dão quocientes definidos sobre $\mathbb F_p$ pelas fórmulas abaixo. Como $3\nmid n$, os dois geradores são conjugados sobre $\mathbb F_{p^2}$ e $\pi Q=-Q$. Isso explica por que contar apenas geradores racionais omitiria todos os mapas.

A restrição de $f$ aos pontos racionais é injetiva, pois $K_a$ só tem $O$ racional. É também sobrejetiva. Para uma pré-imagem geométrica $R$ de um ponto racional do destino temos $\pi R-R=U\in K_a$. Escolha $V\in K_a$ com $2V=U$. Então $\pi(R+V)=R+U-V=R+V$. A bijeção comuta com cada multiplicação $[m]$, inclusive duplicação, negação e $[p]$. Logo conserva os períodos nos pontos e nas classes $\{P,-P\}$ observadas pela abscissa.

## Rotação no grupo e rotação na curva

No grupo racional sempre existe a permutação transportada $f\rho f^{-1}$, usando a inversa da bijeção finita. Para existir um automorfismo da curva $\rho'$ com $f\rho=\rho'f$ como morfismos é necessário $\rho K_a=K_a$. Como $\rho K_a=K_{\beta a}$, isso exige $a=0$.

As [fórmulas de Vélu](https://aghitza.github.io/publications/translation-velu.pdf#page=2) para o par $\pm Q$ dão, com $u=4(a^3+b)$ e $v_1=6a^2$,

$$
X(P)=x+\frac{v_1}{x-a}+\frac{u}{(x-a)^2},
\qquad
E':y^2=x^3+Ax+B,\quad A=-5v_1,\quad B=b-7(av_1+u).
$$

Se $a=0$, temos $E':y^2=x^3-27b$ e $X(\rho P)=\beta X(P)$. A ordenada de Vélu é invariante sob $\rho$ porque essa rotação fixa as ordenadas e permuta o núcleo na soma de Vélu. Assim $\rho'(x,y)=(\beta x,y)$ satisfaz a igualdade de morfismos. Aqui $C=n-1$.

Se $a\ne0$, então $A=-30a^2$, $B=-253a^3/4$ e $4A^3+27B^2=243a^6/16$. Segue $j(E')=-12\,288\,000$. A redução dá $j=0$ apenas para divisores primos de $2^{15}\cdot3\cdot5^3$ e $j=1728$ apenas para divisores primos de $2^6\cdot3\cdot11^2\cdot23^2$. Nenhum pertence ao recorte. Portanto os únicos automorfismos geométricos do destino que fixam $O$ são $\pm1$.

## Um limite para qualquer homomorfismo injetivo

O limite $C\le(n-1)/3$ vale para **todo homomorfismo injetivo nos pontos racionais** de $E$ com destino em uma curva curta $Y^2=X^3+AX+B$ de $j'\ne0$ sobre o mesmo corpo. O argumento dispensa o grau e as fórmulas de Vélu.

Nenhum ponto racional afim de $E$ tem abscissa zero, pois teria ordem 3. Assim $P,\rho P,\rho^2P$ têm abscissas distintas, estão numa horizontal e somam $O$. Suas imagens também somam $O$ e têm abscissas distintas, pois duas abscissas iguais implicariam pontos iguais a menos do sinal, contrariando a injetividade. As três imagens estão portanto numa reta não vertical $Y=mX+c$. Suas abscissas são as três raízes de

$$
X^3-m^2X^2+(A-2mc)X+B-c^2.
$$

Se os três cubos valessem $u$, esse polinômio mônico seria $X^3-u$. A comparação dos coeficientes força $m=0$ e depois $A=0$, em contradição com $j'\ne0$. Em cada tripla, no máximo uma das três comparações consecutivas dá igualdade. As triplas particionam os $n-1$ pontos afins, o que prova o limite.

## Uma identidade de controle para o grau 3

Voltemos a $a\ne0$ e $P=(x,y)$ racional afim. Temos $y\ne0$ pela ausência de pontos de ordem 2. Ponha $t=x/a$, $s=t^3$. Segue $s\ne1$ porque as três abscissas com $x^3=-4b$ pertencem à torção de ordem 3. Como $y^2=b(1-4s)$, também $4s\ne1$.

Escreva $X(P)=aF(t)$ com $F(t)=t+6/(t-1)+3/(t-1)^2$. Somando em $z=t,\beta t,\beta^2t$ e usando $\prod_z(T-z)=T^3-s$ para calcular as duas somas de frações, obtemos

$$
\sum_z F(z)=6\frac{3}{s-1}+3\frac{3+6s}{(s-1)^2}
=\frac{9(4s-1)}{(s-1)^2}\ne0.
$$

Pela cúbica da seção anterior e pela relação de Viète, $m^2=a\sum_z F(z)=36y^2/(a^2(s-1)^2)$. A reta no destino jamais é horizontal.

## Contagem sem enumerar pontos

Ponha $N(T)=T^3-2T^2+7T-3$, $D(T)=(T-1)^2$ e

$$
H_u(T)=N(\beta T)D(T)-uN(T)D(\beta T).
$$

Temos $F=N/D$. Como as abscissas são distintas, a igualdade dos cubos exige $F(\beta t)=u F(t)$ para $u=\beta$ ou $\beta^2$. Em $H_\beta$ o termo líder é $6(\beta-1)T^3$ e em $H_{\beta^2}$ é $(1-\beta)T^5$. São no máximo oito valores de $t$, cada qual com duas ordenadas possíveis. Isso dá $C\le16$.

O elemento $b$ é não quadrado, pois do contrário $x=0$ daria torção racional de ordem 3. Portanto $t$ corresponde a dois pontos racionais exatamente quando $(1-4t^3)^{(p-1)/2}=-1$. Como $T^p-T$ tem todas as raízes simples, a previsão exata é

$$
C=2\deg\gcd\left(H_\beta H_{\beta^2},\ T^p-T,\ (1-4T^3)^{(p-1)/2}+1\right).
$$

O resultado independe da escolha de $a\ne0$ e de $b$ sob as hipóteses. Trocar $\beta$ por $\beta^2$ apenas inverte cada ciclo e mantém a contagem das arestas iguais.

**Referências.** J. Vélu, [*Isogénies entre courbes elliptiques*, §2](https://aghitza.github.io/publications/translation-velu.pdf), 1971, tradução de A. Ghitza. A. Sutherland, [núcleos e quocientes, teoremas 5.8, 5.11 e 5.15](https://math.mit.edu/classes/18.783/2023/LectureNotes5.pdf) e [automorfismos, teorema 26.11](https://math.mit.edu/classes/18.782/2023sp/LectureNotes26.pdf#page=4). A [nota de Horsmalahti, §7](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/202a067d6bdbc13aba756eee9716ad10d33fd964/NOTE.md) motivou a pergunta sobre transporte. O limite aqui diz respeito exclusivamente a uma igualdade de coordenadas.
