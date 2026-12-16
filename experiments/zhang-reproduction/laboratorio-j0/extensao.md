# A coincidência total pode ocorrer nos dois lados?

**Não, para nenhum dos primos do laboratório.** Se $\pi(P)=\bar\pi(P)$ em toda a base, há um ponto na torção quadrática que distingue os conjugados, e reciprocamente. Para $p\equiv7\pmod{12}$, o lado oposto tem no máximo **11 coincidências afins**.

Usamos a [notação e o critério de divisibilidade](criterio.md) com $E_c:y^2=x^3+c$, $c\ne0$, $p>7$ primo e $p\equiv1\pmod3$. O argumento do critério vale para todo $c$ nessas condições. Para uma raiz cúbica primitiva $\beta$ da unidade, a rotação $\phi(x,y)=(\beta x,y)$ fixa apenas $O$ e os pontos de abscissa zero. Logo $\#E_c(\mathbb F_p)\equiv2+(\frac cp)\pmod3$, onde $(\frac cp)$ é o símbolo de Legendre. O traço $t$ é não nulo e, por Hasse, $|t|<p$, o que garante ordinariedade.

O sinal $s=1$ denota a base e $s=-1$ a torção quadrática. Para um não quadrado $\nu$, a mudança $(x,y)\mapsto(\nu x,\nu\sqrt\nu\,y)$ leva $E_c$ a $E_{\nu^3c}$ e troca os sinais do Frobenius sob o transporte. Se $p\equiv7\pmod{12}$, serve $\nu=-1$. Se $p\equiv1\pmod{12}$, $-1$ é uma sexta potência e $E_{-7}$ é isomorfa a $E_7$ sobre o próprio corpo.

## As três formas e a exclusão simultânea

Escreva $\pi=A+B\phi$, $x_s=st-2$ e $N_s=p-1-x_s$. Temos $4N_s=x_s^2+3B^2$. Pelo [critério](criterio.md), há coincidência total exatamente quando $r=x_s^2/N_s$ é inteiro, caso em que $r\in\{0,1,3\}$. Resolver essas três equações dá a tabela. Em cada linha, as igualdades para $p$ e $st$ juntas são necessárias e suficientes.

| Forma | $p$ | $st$ | $N_s$ | Um elemento $\alpha$ de norma $p$ e traço $st$ |
| --- | --- | --- | --- | --- |
| 0 | $1+3k^2$ | $2$ | $3k^2$ | $1+k(1+2\phi)$ |
| I | $1+k(k+1)$ | $2+k$ | $k^2$ | $1-k\phi$ |
| III | $1+3k(k+1)$ | $2+3k$ | $3k^2$ | $1+k(1-\phi)$ |

Na forma 0, $B$ é par e $k=|B|/2$ é par porque $p$ é ímpar. Assim, $p\equiv1\pmod{12}$. Nas formas I e III temos $k=x_s/r$ e $|k|=|B|$. É essencial testar os dois inteiros $k$ e $-k-1$ que dão o mesmo $p$.

**Prova da exclusão.** Se ambos os sinais passam, $x_++x_-=-4$. Se nenhum é zero, cada um é $|B|$ vezes um dos números $\pm1,\pm3$. A soma dos multiplicadores é par, logo $|B|$ divide 2. Com $|B|=1$, o par só pode ser $(-1,-3)$, em alguma ordem. Com $|B|=2$, os pares são $(-2,-2)$ e $(2,-6)$. A tabela dá respectivamente $p=1,3,7$. Se um dos $x_s$ é zero, o outro é $-4$, o que exige $|B|=4$ e $p=13$. Essa exceção existe fora do intervalo. Em $\mathbb F_{13}$, $E_1$ tem traço 2 e as duas ordens, 12 e 16, dividem $12^2$.

## Quantas das seis classes passam?

Há seis classes de $c$ módulo sextas potências. Para $p>13$, **cada campo da forma I ou III dá duas classes com base totalmente coincidente. A forma 0 dá uma. Fora das três formas não há nenhuma.** Os números para a torção são iguais, em classes disjuntas.

Para provar, identifique $R=\mathbb Z[\phi]$ com os inteiros de Eisenstein. Como $R/(\alpha)$ tem $p$ elementos, a redução de $\phi$ nesse corpo fornece a raiz $\beta$ com $\alpha(\beta)=0\bmod p$. Use essa escolha na rotação. O diferencial de $\phi$ age por $\beta$ e o de $\pi$ é zero. Assim, $\pi$ pertence ao núcleo $(\alpha)$ da avaliação $R\to\mathbb F_p$. Como as normas são iguais, $\pi=u\alpha$ com $u\in\{\pm1,\pm\phi,\pm\phi^2\}$.

Dois conjuntos de pontos sobre o fecho algébrico determinam a unidade $u$.

* Nos três pontos $(z,0)$, com $z^3=-c$, o Frobenius multiplica $z$ por $c^{(p-1)/3}$. A redução de $\alpha$ em $R/2R\simeq\mathbb F_4$ é invertível, pois sua norma é ímpar. Ela determina uma das três rotações desses pontos, e o sinal não interfere.
* Em $(0,y)$, com $y^2=c$, a rotação é trivial e o Frobenius multiplica $y$ por $(\frac cp)$. Esses pontos têm ordem 3, pois $1+\phi+\phi^2=0$. A ação de $\alpha$ é a multiplicação por $\alpha(1)\bmod3$, que é invertível porque $p\ne3$.

Como $\mathbb F_p^\times$ é cíclico, o par de caracteres cúbico e quadrático assume os seis valores uma vez por conjunto de representantes. Logo as seis unidades ocorrem uma vez cada. Os traços de $\alpha,\phi\alpha,\phi^2\alpha$ e de seus negativos dão, usando aqui o representante $k>0$,

$$
\begin{aligned}
0   &\quad \pm2,\ \pm(3k-1),\ \pm(3k+1),\\
\mathrm{I} &\quad \pm(k+2),\ \pm(k-1),\ \pm(2k+1),\\
\mathrm{III} &\quad \pm(3k+2),\ \pm(3k+1),\ \pm1.
\end{aligned}
$$

Para $p>13$ os seis valores de cada linha são distintos. As formas são disjuntas, pois só a forma 0 contém o traço 2 e só a III contém o traço 1. Na forma 0 o único traço total na base é 2. Nas outras duas, os traços totais na base são $2+rk$ e $2-r(k+1)$, um par e um ímpar. A torção muda o sinal desses traços.

Na forma 0, $k$ é par, $\alpha\equiv1\bmod 2R$ e $\alpha(1)\equiv1\pmod3$. Portanto há um lado total exatamente quando $c$ é cubo, com $s=(\frac cp)$.

## Quantos pontos passam no lado oposto?

Suponha o sinal $s$ total e escolha o $k$ correspondente. Então $\pi=s\alpha$, pois o traço e a norma só deixam a alternativa conjugada e o diferencial a exclui. Ponha $\zeta=(\bar\alpha-1)/(\alpha-1)$. No grupo do outro sinal queremos o núcleo comum de $\alpha+1$ e $\bar\alpha+1$. Como

$$
\bar\alpha+1=\zeta(\alpha+1)+2(1-\zeta),
$$

o número $D$ de coincidências **incluindo $O$** é a norma do máximo divisor comum de $\alpha+1$ e $2(1-\zeta)$ em $R$, pelo mesmo argumento de Bézout do [critério](criterio.md). Denote por $[Q]$ o valor 1 se $Q$ vale e 0 caso contrário.

* **I.** $\zeta=\phi$. O primo 2 divide $2-k\phi$ se $k$ é par, e $1-\phi$ o divide se $k\equiv2\pmod3$. Como as normas desses primos são 4 e 3, $D=4^{[2\mid k]}3^{[k\equiv2\bmod3]}$.
* **III.** $\zeta=1+\phi$, logo $1-\zeta$ é unidade. Resta $D=4^{[2\mid k]}$.
* **0.** $\zeta=-1$. O elemento $2+k(1+2\phi)$ é múltiplo de 2 e é múltiplo de 4 exatamente quando $k\equiv2\pmod4$. Portanto $D=4$ se $4\mid k$ e $D=16$ no outro caso.

Nos registros afins contam-se $D-1$ pontos. Para $p=463$ e $c=7$, a base passa inteira na forma I com $k=-22$. A torção atinge o máximo de $4\cdot3-1=11$ coincidências afins do recorte $p\equiv7\pmod{12}$.

## O coeficiente 7 e as classes módulo 84

Fixe agora $c=7$ e $p\equiv7\pmod{12}$. Para $r=1,3$, tome $p=1+rk(k+1)$ primo maior que 7. O teste a seguir usa apenas o **parâmetro inteiro com sinal**.

| Forma | $k\bmod84$ com base total | $k\bmod84$ com torção total |
| --- | --- | --- |
| I | 54, 57, 62 | 17, 42, 50, 69 |
| III | 2, 9, 18, 25 | 10, 17, 42, 49, 62, 69 |

Por exemplo, $211=1+14\cdot15$. O parâmetro $14$ não aparece na tabela, mas $-15\equiv69\pmod{84}$ prevê a torção. Já $8191=1+90\cdot91$ dá os resíduos 6 e 77. Para $c=7$, nenhum dos lados passa inteiro nesse campo.

**Derivação.** Escreva $\alpha=a-k\phi$, com $a=1$ na I e $a=1+k$ na III. Aqui $\beta=a/k$ em $\mathbb F_p$. Defina $e$ por $\alpha\equiv\phi^e\bmod 2R$. Temos $e=0$ para $k$ par. Para $k$ ímpar, $e=2$ na I e $e=1$ na III. Os pontos de ordens 2 e 3 usados acima dão o teste exato

$$
7^{(p-1)/3}\equiv\beta^e\pmod p,\qquad
s\equiv\left(\frac7p\right)(a-k)\pmod3.
$$

A primeira congruência decide se $\pi=\pm\alpha$. A segunda escolhe o sinal. Pela [reciprocidade quadrática, teorema 1.1 de Andrew Snowden](https://websites.umich.edu/~asnowden/teaching/2019/776/cft-04.pdf), $(\frac7p)=-(\frac p7)$ neste recorte.

Para reduzir a primeira congruência, use $\omega$ como realização complexa de $\phi$. Seja $\chi$ o caráter cúbico com $\chi(z)\equiv z^{(p-1)/3}\bmod\alpha$, estendido por zero na origem. Para uma raiz primitiva $p$-ésima $\xi$, ponha $g=\sum_z\chi(z)\xi^z$ e $J=\sum_z\chi(z)\chi(1-z)$, com somas sobre $\mathbb F_p$. Pelas [identidades de Gauss e Jacobi, Jeremy Booher, §3, teorema 13 e proposição 14](https://www.math.canterbury.ac.nz/~j.booher/expos/cubic_rec_promys.pdf#page=4), $g\bar g=p$, $g^3=pJ$ e $J$ é o associado de $\alpha$ congruente a $-1\bmod 3R$. Assim $J=\pm\omega^h\alpha$, onde $h\in\{0,1,2\}$ satisfaz $h\equiv(r-2)k\pmod3$, como se verifica multiplicando $\alpha$ por $\omega^h$ módulo 3.

Reduza num primo sobre 7 com $\omega\mapsto2$. A sétima potência dá $g^7\equiv\sum_z\chi(z)\xi^{7z}=\chi(7)^{-1}g$. Podemos cancelar $g$ porque $g\bar g=p\ne0\bmod7$. Como $g^6=p^2J^2$ e as três raízes cúbicas continuam distintas, $\chi(7)=\omega^e$ equivale a

$$
2^{e+2h}p^2(a-2k)^2\equiv1\pmod7.
$$

Para reproduzir a tabela, percorra $0\le k<84$ com $k\equiv1,2\pmod4$. Na I exclua $k\equiv1\pmod3$ e $k\equiv2,4\pmod7$. Na III exclua $k\equiv1,5\pmod7$. Esses filtros garantem $p\equiv7\pmod{12}$ e $7\nmid p$. Aplique a congruência módulo 7 e depois a do sinal. A primalidade do valor efetivo de $p$ é uma hipótese separada.

## Previsões finitas e hipótese de extrapolação

Para $131\le p\le8191$, basta procurar quadrados inteiros em $(p-1)/3$ e em $1+4(p-1)/r$ para $r=1,3$. As previsões podem ser confrontadas com as [ordens das seis classes](registros/sexticas.csv) e com a [ação dos conjugados ponto a ponto](registros/curvas_8191.csv).

* **$p\equiv7\pmod{12}$.** Dos 249 primos, 16 estão na forma I e 14 na III. Para $c=7$, a tabela prevê respectivamente 4 e 2 bases totais, 7 e 7 torções totais e 5 e 5 campos sem lado total nessas formas. Entre as seis classes por campo, a previsão é de 60 bases totais.
* **$p\equiv1\pmod{12}$.** Dos 242 primos, 9 estão na forma 0, 9 na I e 7 na III. A previsão é de $9+2(9+7)=41$ bases totais entre as seis classes por campo.

**Conjectura testável, em aberto nesta nota.** Para cada uma das formas I e III, suponha que os $k>0$ que produzem primos $p\equiv7\pmod{12}$ se equidistribuam entre os resíduos admissíveis módulo 84 conforme o limite cresce. Os filtros deixam 20 e 30 resíduos, respectivamente. Agrupá-los em pares $\{k,-k-1\}$ dá 10 e 15 pares. Sob essa hipótese, as proporções de base total, torção total e nenhum lado total para $c=7$ tenderiam a $(3,4,3)/10$ na I e $(4,6,5)/15$ na III. A classificação algébrica independe dessa hipótese. Nenhuma das amostras finitas resolve a distribuição assintótica.

[Voltar ao laboratório](README.md)
