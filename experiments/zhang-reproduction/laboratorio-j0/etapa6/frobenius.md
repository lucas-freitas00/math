# Por que a contagem pode chegar a 16?

**Resultado.** Entre os primos $p\equiv1\pmod3$ para os quais $2$ é não cubo, $C=16$ tem densidade natural relativa $1/184\,320$. Nesse conjunto ampliado a média de $C$ é 2 e todo valor par de 0 a 16 tem densidade positiva. O cálculo conta cada primo uma vez e usa os núcleos $K_a$ com $a\ne0$ da [etapa 5](../etapa5/geometria.md).

**Limitação.** Admitimos $\gcd(\#E(\mathbb F_p),6)=1$ e não impomos os filtros adicionais de ordem prima e ordem diferente de $p$. O teorema de densidade usado aqui não estabelece as frequências depois desses filtros. O exemplo $p=63\,707\,587$ pode ser verificado diretamente, sem nenhuma previsão estatística.

## Quais curvas entram no cálculo?

Sejam $E:y^2=x^3+b$ com $b\ne0$, $p>3$ e $p\equiv1\pmod3$. A ausência de torção racional de ordens 2 e 3 exige $b$ não cubo e não quadrado, respectivamente. De fato, $y=0$ equivale a $x^3=-b$, e $x=0$ com $y^2=b$ dá pontos de ordem 3. Para haver $K_a$ com $a\ne0$ exige-se $a^3=-4b$, o que então implica que 2 é não cubo.

Reciprocamente, se 2 é não cubo, escolha $a$ com $-a$ não quadrado e ponha $b=-a^3/4$. Assim $b$ é não cubo e não quadrado. As únicas abscissas possíveis de pontos de ordem 3 são $x=0$ ou $x^3=-4b$. As respectivas ordenadas ao quadrado seriam $b$ ou $-3b$, ambas não quadradas, pois $-3=(2\beta+1)^2$ para $\beta$ de ordem 3. Não há pontos de ordem 2. Isso dá exatamente o conjunto de primos indicado acima. A injetividade do quociente nos pontos racionais, usada na etapa 5, continua válida pela ausência de torção racional de ordem 3.

## Dezesseis pontos sobre oito raízes

Com $t=x/a=\beta z$, os polinômios da etapa 5 satisfazem

$$
\begin{aligned}
H_\beta(\beta z)&=3(\beta-1)h_3(z),&
h_3(z)&=2z^3+4z^2+2z+1,\\
H_{\beta^2}(\beta z)&=-(\beta+2)h_5(z),&
h_5(z)&=z^5+2z^4+3z^3+11z^2+7z+3 .
\end{aligned}
$$

Ponhamos $q(z)=1-4z^3$. Cada raiz racional de $h_3h_5$ dá duas ordenadas em $y^2=bq(z)$ precisamente quando $q(z)$ é não quadrado. Para controlar a redução, os determinantes de Sylvester dão

| Polinômio $h$ | Discriminante | $\prod_{h(z)=0}q(z)$ | $\operatorname{Res}(h,z^3-1)$ |
|---|---:|---:|---:|
| $h_3$ | $-4\cdot19$ | $3$ | $-27$ |
| $h_5$ | $3^6\cdot13921$ | $45^2\cdot5$ | $-729$ |

Além disso, $\lvert\operatorname{Res}(h_5,h_3)\rvert=513=27\cdot19$. Exclua os primos que dividem $2\cdot3\cdot5\cdot19\cdot13921$, sem efeito na densidade. As oito raízes permanecem distintas, nenhuma delas é polo e nenhum $q(z)$ se anula.

Considere o conjunto geométrico $\Omega$ das 16 soluções de $h_3(z)h_5(z)=0$, $w^2=q(z)$, a involução $\iota(z,w)=(z,-w)$ e o Frobenius aritmético $\pi_p$ na redução. A igualdade $y=w\sqrt b$ e o fato de $\pi_p(\sqrt b)=-\sqrt b$ dão

$$
C=\#\operatorname{Fix}_{\Omega}(\iota\pi_p).
$$

Portanto $C=16$ equivale a $\pi_p=\iota$ em $\Omega$. O Frobenius precisa fixar as oito raízes e trocar os dois sinais em cada uma delas. A contagem independe das escolhas de $a$, $b$ e $\beta$ no recorte.

## Prova do grupo de Galois por quatro primos

Seja $L/\mathbb Q$ o corpo gerado pelas coordenadas de $\Omega$. É uma extensão de Galois cujo grupo $G$ age fielmente por permutações de pares, preservando cada bloco de raízes. Logo

$$
G\ \subseteq\ W_3\times W_5,\qquad
W_m=(\mathbb Z/2\mathbb Z)^m\rtimes S_m .
$$

Nos primos admitidos acima, as coordenadas são inteiras localmente e os pares permanecem distintos na redução. A inércia fixa todos os geradores e a extensão é não ramificada nesses primos. Para determinar $G$ podemos usar quaisquer primos de boa redução da cobertura, mesmo fora do recorte das curvas.

Cada fator irredutível mônico $g$ de grau $d$ de $h_3$ ou $h_5$ módulo $p$ dá um ciclo de $d$ raízes. Após $d$ passos o Frobenius preserva ou troca os sinais de $w$ de acordo com

$$
\varepsilon
=q(z)^{(p^d-1)/2}
=\operatorname{Norm}_{\mathbb F_{p^d}/\mathbb F_p}(q(z))^{(p-1)/2}
=\operatorname{Res}(g,q)^{(p-1)/2}\pmod p .
$$

A tabela exibe $d$ com o sinal $\varepsilon$ como expoente. O [verificador](frobenius.py) contém os fatores explícitos e certifica sua multiplicação, irredutibilidade e sinal.

| $p$ | $h_3$ | $h_5$ |
|---:|---|---|
| 31 | $1^+,2^-$ | $5^+$ |
| 73 | $3^+$ | $1^-,1^+,1^+,2^+$ |
| 47 | $3^+$ | $1^-,1^+,3^+$ |
| 101 | $1^-,1^+,1^+$ | $5^+$ |

1. **Permutações das raízes.** Esqueça os sinais. As potências 5 e 6 do elemento sobre 31 isolam uma transposição no primeiro bloco e um 5-ciclo no segundo. As potências 4 e 3 do elemento sobre 73 isolam um 3-ciclo no primeiro e uma transposição no segundo. Para $m$ primo, um $m$-ciclo e qualquer transposição geram $S_m$. De fato, os conjugados da transposição pelo ciclo ligam pares a uma distância fixa não nula módulo $m$, formando um grafo conexo. As transposições de suas arestas geram todas as transposições. Logo a projeção de $G$ é $S_3\times S_5$.
2. **Trocas individuais de sinal.** A terceira potência do Frobenius sobre 47 troca só o par sobre a raiz $25$ de $h_5$. A quinta potência do Frobenius sobre 101 troca só o par sobre a raiz $83$ de $h_3$. Conjugar essas trocas por elementos com as permutações do passo anterior produz cada uma das oito trocas individuais.

Isso prova $G=W_3\times W_5$, de ordem $2^8\cdot 3!\cdot 5!=184\,320$. Em particular $\iota$ pertence a $G$ e é central.

## Por que a condição sobre 2 não muda a distribuição?

Seja $M=\mathbb Q(\sqrt[3]2,\zeta_3)$, corpo de decomposição de $T^3-2$. Seu grupo é $S_3$ pela irredutibilidade e pelo discriminante $-108$. Toda subextensão galoisiana não trivial de $M/\mathbb Q$ contém $\mathbb Q(\sqrt{-3})$, pelo rol dos subgrupos normais de $S_3$.

Já em cada $W_m$ todo caráter quadrático é produto de potências da assinatura da permutação e da paridade do total de trocas de sinal. Isso segue porque as trocas individuais são conjugadas, assim como as transposições de $S_m$. A primeira assinatura atua na raiz quadrada do discriminante e a segunda no produto dos $w$ escolhidos, um para cada raiz. A tabela de resultantes dá, para os dois blocos, as classes quadráticas

$$
-19,\quad 13921,\quad 3,\quad 5 .
$$

Nenhum produto representa $-3$ módulo quadrados. O sinal negativo exige o fator $-19$, e $19\nmid13921\cdot3\cdot5$. Assim $L\cap M=\mathbb Q$ e o grupo do composto é $G\times S_3$.

Em $M$, pedir $p\equiv1\pmod3$ e $2$ não cubo equivale a pedir um 3-ciclo. O Frobenius fixa $\zeta_3$ e não fixa nenhuma raiz de $T^3-2$. Pelo [teorema de Chebotarev, teorema 28.9 e observação 28.11 de A. Sutherland](https://math.mit.edu/classes/18.785/2025/LectureNotes28.pdf#page=6), qualquer união $A$ de classes de conjugação de $G$ tem, sob essa condição, densidade natural relativa

$$
\frac{|A|\cdot2/(6|G|)}{2/6}=\frac{|A|}{|G|}.
$$

Tomar $A=\{\iota\}$ prova a densidade anunciada. Entre **todos** os primos, a condição conjunta de pertencer ao recorte e ter $C=16$ tem densidade $1/552\,960$.

## Distribuição e exemplo

Para $\sigma\in S_m$ com $r(\sigma)$ raízes fixas, os sinais nas posições móveis são livres e cada raiz fixa contribui 0 ou 2 para $C$. A quantidade de elementos com $C=2k$ é o coeficiente de $U^k$ em

$$
\prod_{m\in\{3,5\}}\left(\sum_{\sigma\in S_m}
 2^{m-r(\sigma)}(1+U)^{r(\sigma)}\right).
$$

| $C$ | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerador sobre $184\,320$ | 67541 | 68720 | 32872 | 11624 | 2930 | 544 | 80 | 8 | 1 |

Para $p=63\,707\,587$, $a=1$ e $b=-1/4=47\,780\,690\bmod p$, o verificador confirma as três e cinco raízes racionais distintas e o sinal negativo nas oito. Assim $C=16$. O certificado de Frobenius independe da contagem da ordem da curva.

Execute `python3 -ISB frobenius.py` nesta pasta. O programa verifica os dados finitos da prova com aritmética inteira, sem dependências. O argumento de Galois e a aplicação de Chebotarev são os passos matemáticos expostos no texto.
