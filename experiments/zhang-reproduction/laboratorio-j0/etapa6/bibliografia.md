# Como o filtro de curvas afeta as densidades

A distribuição de [Frobenius](frobenius.md) continua válida para $b=7$ nos primos $p\equiv1\pmod3$ em que os quatro núcleos de grau 3 são estáveis e a curva tem ordem coprima com 6. Entre esses primos, a densidade de $C=16$ é $1/184\,320$. A exigência adicional de **ordem prima** do [censo](censo.cpp) fica fora desse resultado.

## De onde vêm o limite e o censo

A [expressão de Vélu, §3, fórmulas (8) e (9)](https://aghitza.github.io/publications/translation-velu.pdf#page=3) dá $t_Q=6a^2$ e $u_Q=4(a^3+b)$ para o par de pontos do núcleo com abscissa $a$. Se $a^3=-4b$, então $u_Q=3a^3$. Isso dá a função racional usada na [redução a dois polinômios](limite.md). A cota conta duas ordenadas por raiz distinta. Os oito valores de $z$ do exemplo com $b=7$ mostram que não se pode baixar essa cota em toda a família.

A fórmula de ordem de [A. Silverberg, teorema 2.5](https://www.math.uci.edu/~asilverb/bibliography/silverbergagct.pdf#page=2), para $E:y^2=x^3+b$ e $p\equiv1\pmod3$, explica a escolha do sinal do traço. Para quatro núcleos e ordem coprima com 6, $4b$ é cubo e não quadrado. Seu símbolo sêxtico é $-1$. Em $\mathbb Z[(1+\sqrt{-3})/2]$, escolha $\pi$ de norma $p$ com $\pi\equiv1\pmod3$. Então

$$
n=p+1+\pi+\bar\pi=p+1-t,\qquad
\pi=\frac{-t+3v\sqrt{-3}}2,\qquad
4p=t^2+27v^2,\quad t\equiv1\pmod3.
$$

Como $n$ é ímpar, $t$ é ímpar e a igualdade de normas força $v$ ímpar. A conjugação permite escolher $v>0$. Reciprocamente, cada par ímpar enumerado com $p$ primo define esse $\pi$ normalizado. Escolher $-a$ não quadrado e $b=-a^3/4$ dá precisamente o símbolo exigido. Duas escolhas de $b$ diferem por um fator que é quadrado e cubo, logo sexta potência. Isso justifica contar uma classe por primo. O programa verifica a ausência de duplicatas e confere $n$ e $C$ por contagem direta nos casos indicados no [censo](censo.cpp).

Excluir $n=p$ equivale a excluir $t=1$. Para $p\le x$ há apenas $O(\sqrt{x})$ possibilidades para $v$ nesse caso, de densidade nula entre os primos. Vale o mesmo ao condicionar a qualquer conjunto de primos de densidade positiva.

## O efeito de fixar o coeficiente 7

Para $p>3$, $p\ne7$, ponha $m=(p-1)/3$ quando $p\equiv1\pmod3$. O conjunto de primos em questão é

$$
\mathcal P_7=\{p>3\text{ primo},\ p\ne 7\mid p\equiv1\pmod3,\quad 7^{(p-1)/2}=-1,\quad 2^m=7^m\ne1\text{ em }\mathbb F_p\}.
$$

Como $(2^m)^3=1$, a igualdade $2^m=7^m$ equivale a $28^m=1$, ou seja, $28$ é cubo. As outras condições impedem pontos racionais de ordens 2 e 3, como na [prova geral](frobenius.md). Por exemplo, para $p=463\,294\,903$, ambas as potências de expoente $m$ valem $167\,258\,714$ e $7^{(p-1)/2}=-1$.

Sejam $F=\mathbb Q(\zeta_3)$, $N_0=F(\sqrt[3]{2},\sqrt[3]{7})$ e $N=N_0(\sqrt7)$. As classes de 2 e 7 são independentes módulo cubos em $F^\times$. Com efeito, se $2^i7^j$ é cubo em $F$, a norma $2^{2i}7^{2j}$ é cubo em $\mathbb Q$, o que força $3\mid i,j$. Pela [teoria de Kummer, J. S. Milne, teorema 5.30](https://jmilne.org/math/CourseNotes/FT.pdf#page=75), $N_0/F$ tem grupo $C_3^2$. A conjugação complexa inverte seus dois fatores. O único subcorpo quadrático de $N_0$ é $F$, pois todo homomorfismo para $C_2$ anula o subgrupo de ordem 9. Segue que

$$
\operatorname{Gal}(N/\mathbb Q)\cong(C_3^2\rtimes C_2)\times C_2.
$$

O grupo é solúvel e sua abelianização é $C_2^2$, pois os comutadores com a conjugação geram $C_3^2$. Todo quociente não trivial tem quociente abeliano não trivial e, portanto, quociente de ordem 2. Logo toda subextensão galoisiana não trivial contém um corpo quadrático de classe $-3$, $7$ ou $-21$.

Seja $L$ o corpo das 16 soluções com sinais em [frobenius.md](frobenius.md). Na prova de seu grupo de Galois é essencial obter trocas de sinal isoladas. Os graus dos fatores módulo 31 e 73 determinam os ciclos nas raízes pelo [argumento de Frobenius na prova de Dedekind, K. Conrad, teorema 1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf). A terceira potência sobre 47 e a quinta sobre 101 isolam uma única troca de sinal em cada bloco. Isso impede uma relação de paridade entre os dois blocos.

As classes dos subcorpos quadráticos de $L$ são produtos de $-19,13921,3,5$. Nenhuma contém o fator 7 com expoente ímpar, pois $13921\equiv5\pmod7$. Para obter sinal negativo seria obrigatório o fator $-19$, que não pode ser cancelado, pois $13921\equiv13\pmod{19}$. Assim $L\cap N=\mathbb Q$ e o grupo do composto é o produto direto.

O Frobenius para $\mathcal P_7$ fixa $\zeta_3$, nega $\sqrt7$ e multiplica as duas raízes cúbicas pela mesma raiz da unidade diferente de 1. Isso seleciona dois elementos conjugados entre os 36 de $\operatorname{Gal}(N/\mathbb Q)$. No outro fator, $C=16$ seleciona o único elemento que fixa as oito raízes e inverte todos os sinais. Por [Chebotarev, A. Sutherland, teorema 28.9 e observação 28.11](https://math.mit.edu/classes/18.785/2025/LectureNotes28.pdf#page=6), as densidades naturais são

| Evento | Universo de primos | Densidade |
|---|---|---:|
| $p\in\mathcal P_7$ | Todos | $1/18$ |
| $p\in\mathcal P_7$ e $C=16$ | Todos | $1/3\,317\,760$ |
| $C=16$ | $p\in\mathcal P_7$ | $1/184\,320$ |

O mesmo produto de grupos preserva todas as frequências da [tabela de Frobenius](frobenius.md). A conta é uma dedução matemática sobre primos variáveis. Os exemplos com ordem prima não estabelecem uma densidade nessa subfamília.
