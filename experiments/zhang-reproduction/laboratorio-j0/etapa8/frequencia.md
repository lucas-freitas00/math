# Quando a projeção esconde o polo?

**Nos 224 trios originais, as 1.792 escolhas de sinais preservaram a ordem dos dois polos.** Ao variar a segunda abscissa em cada trio, encontramos exceções em todos os 28 corpos. A contagem exata dá uma cota de ordem $1/p$ para a frequência dessas exceções sob escolha uniforme. A cota vale para esta família e esta projeção.

## O que foi contado

Fixamos $x_1=a$ e $x_3=c$ de cada linha do [painel de curvas](curvas.md). Variamos $x_2$ entre todas as $m=(n-1)/2$ abscissas afins da curva final $y^2=x^3+7$. Como $n$ é primo ímpar, cada uma admite duas ordenadas distintas. Para cada trio elegível há oito escolhas de sinais de $(y_1,y_2,y_3)$. Cada linha do painel contribui separadamente para a soma.

Na [etapa 7](../etapa7/potencias.md), $UB^2=\delta^2P_2$ mostrou que $U$ cancela duas cópias do denominador de $W=B/\delta$ na base livre. Em $UW^{2+k}=P_2B^k/\delta^k$, sob as hipóteses abaixo, o polo restante tem ordem exata $k$ nessa base. **Perda** na tabela significa que o numerador, reduzido e depois projetado nas ordenadas finais, zera na colisão. Em $UW^3$ desaparece o polo simples. Em $UW^4$ a ordem cai pelo menos uma unidade. Não contamos quantas vezes ela cai duas.

| Bits de $p$ | Abscissas excluídas | Projeções elegíveis | Perdas em $UW^3$ | Perdas em $UW^4$ |
|---:|---:|---:|---:|---:|
| 12 | 122 | 482.096 | 252 | 132 |
| 15 | 130 | 3.060.016 | 256 | 130 |
| 18 | 126 | 24.821.904 | 256 | 130 |
| 21 | 112 | 174.443.968 | 256 | 140 |
| 24 | 129 | 1.404.483.192 | 256 | 138 |
| 27 | 115 | 11.798.998.120 | 256 | 122 |
| 30 | 135 | 74.206.769.736 | 256 | 104 |
| **Total** | **869** | **87.613.059.032** | **1.788** | **896** |

A tabela é um censo algébrico. O programa contou raízes de polinômios de grau baixo, sem percorrer individualmente as 87,6 bilhões de projeções. Para conferir o método, enumerou todas as 3.545.880 abscissas com multiplicidade nos 12 corpos de até 18 bits. As contagens diretas de exclusões e dos dois eventos coincidiram com o censo em cada um dos 96 trios.

## Colisão e exceções

As abscissas móveis são $X_i(S)=(1-S)\xi_i+Sx_i$, com $\xi=(2,3/4,4/9)$. Escreva $r=x_2-a$, $d=5/4$, $q=d+r$. Então $\delta=X_2-X_1=qS-d$ tem raiz $h=d/q$ quando $q\ne0$. Nessa fibra definimos

$$
\begin{aligned}
X&=X_1(h), &\eta&=X_3(h)-X, & L&=(1-h)X,\\
N&=X^3+h+6h^2, & E&=L^2+4N,\\
\psi_3&=3XE-9X^4-3(1-h)LX^2+(1-h)^2N .
\end{aligned}
$$

Excluímos $r=0$ (colisão em $h=1$), $q=0$ (diferença constante), $a+r=c$ (abscissas finais repetidas) e $\eta E\psi_3=0$ (falha da hipótese da etapa 7). O painel já tem $a\ne c$. O censo ampliado permite quaisquer outras abscissas, inclusive as que dariam produto final nulo. A questão é a ordem local em $h$.

Ponha $A=2r+da$, $J=rA$, $T=A^3+dq^2+6d^2q$. Assim $X=A/q$, $L=J/q^2$, $N=T/q^3$. Os numeradores de $E$ e $\psi_3$ com denominadores $q^4$ e $q^5$ são

$$
E_*=J^2+4Tq,\qquad
\psi_* = 3AE_*-9A^4q-3rJA^2+r^2T.
$$

A união das exclusões é o conjunto de zeros de

$$
Z=rq(a+r-c)\big((4/9-2)r+d(c-a)\big)E_*\psi_*.
$$

Seu grau é no máximo 13. Os dois últimos fatores são não nulos em $r=0$, pois $E(1)=4y_1^2\ne0$ e o primeiro ponto tem ordem prima maior que 3. Logo restam pelo menos $m-13$ abscissas por linha.

## Por que os eventos são raros

**Polo simples.** A etapa 7 dá a condição $y_2=y_1$. Ela exige $(a+r)^3=a^3$. Como $p\equiv1\bmod3$ e $a\ne0$, há exatamente duas alternativas a $r=0$ antes das outras exclusões. Cada abscissa elegível entre elas contribui quatro escolhas de sinais, pois $y_1$ pode ter qualquer sinal, $y_2$ fica determinado e $y_3$ é livre. De 448 candidatas nas 224 linhas, 447 passaram no filtro. A frequência é no máximo $1/(m-13)$.

**Polo duplo.** Fixe uma ordenada $y$ em $a$. A condição $(2y+L)(2y_2+L)=E$ equivale a $(2y+L)y_2=2N-Ly$. Eliminando $y_2$ obtemos

$$
G_y=(2yq^2+J)^2q^2\big((a+r)^3+7\big)-(2T-Jyq)^2 .
$$

Em uma raiz elegível, $2y+L$ não pode ser zero, pois nesse caso $2N-Ly=E/2\ne0$. Logo cada raiz determina exatamente uma ordenada $y_2$. O grau de $G_y$ é no máximo 9 e $G_y(0)=0$. Para $a\ne2$, o valor em $r=-d$ é $-4[d(a-2)]^6\ne0$. Para $a=2$, o coeficiente de grau 9 é $(2y+2)^2\ne0$, pois $y^2=15$ nos corpos usados. Restam até oito raízes elegíveis para cada sinal de $y$, cada qual com dois sinais de $y_3$. A frequência é no máximo $4/(m-13)$.

Pela [cota de Hasse usada no painel](curvas.md), $m=p/2+O(\sqrt p)$. As duas cotas dão $O(1/p)$ para a escolha uniforme descrita. Uma escolha deliberada de $x_2$ e dos sinais pode forçar o primeiro evento. A distribuição das consultas do algoritmo de Zhang e o custo global de interpolação ficam fora desta conta.

## Contagem e controles positivos

Para um polinômio $f$, usamos

$$
F(f)=\gcd\big(f,\ r^p-r,\ ((a+r)^3+7)^{(p-1)/2}-1\big).
$$

A potência de Frobenius seleciona raízes distintas em $\mathbb F_p$ e o critério de Euler seleciona as abscissas com ordenadas racionais não nulas. As potências são tomadas módulo $f$. O grau de $F(Z)$ conta as exclusões sem duplicatas. Para cada teste $f$, a diferença $\deg F(f)-\deg\gcd(F(f),Z)$ conta as raízes elegíveis. A enumeração direta usa uma tabela de quadrados e testa $y_1=y_2$ e $(2y_1+L)(2y_2+L)=E$ sem eliminar $y_2$.

No corpo $p=3511$, com $(x_1,y_1)=(121,2150)$ e $(x_3,y_3)=(847,1910)$, dois exemplos permitem verificar a interpretação.

| $(x_2,y_2)$ | $h$ | $L$ | $E$ | $\eta$ | $\psi_3$ | Efeito projetado |
|---|---:|---:|---:|---:|---:|---|
| $(190,2150)$ | 1212 | 2698 | 826 | 1315 | 3095 | $UW^3$ perde o polo simples |
| $(1382,2241)$ | 2381 | 2679 | 1045 | 605 | 3354 | $UW^4$ cai de ordem 2 para 1 |

Conferimos os dois exemplos separadamente com a [redução polinomial da etapa 6](../etapa6/interpolacao.py). Para $s=3$ na primeira linha e $s=4$ na segunda, expandimos $\Phi_y(UB^s)$ em $S-h$. Os coeficientes de graus 0, 1 e 2 são nulos. O de grau 3 dividido por $q^2$ vale 2551 e 249, respectivamente. Como $\delta^2=q^2(S-h)^2$, o numerador projetado após o cancelamento estrutural tem zero simples nos dois casos.

## Reprodução

Na pasta desta nota, com o [arquivo de entrada](registros/curvas.csv) gerado por `curvas.py`, execute

```sh
g++ -std=c++20 -fopenmp -O3 -Wall -Wextra -Wpedantic -Werror frequencia.cpp -o /tmp/frequencia
OMP_NUM_THREADS=9 /tmp/frequencia registros/curvas.csv > /tmp/frequencia.csv
sha256sum /tmp/frequencia.csv
```

O [programa](frequencia.cpp) soma por campo. As colunas `painel_*` abrangem somente os trios originais e seus oito sinais. `x2_enumeradas` informa o tamanho do controle direto, com zero nos campos maiores. As saídas com uma e nove threads têm o mesmo SHA-256, `9a85bc5f96c75c9bb9fff83bbcbceac57fdc75d1af4bf4950c508e6561049921`.
