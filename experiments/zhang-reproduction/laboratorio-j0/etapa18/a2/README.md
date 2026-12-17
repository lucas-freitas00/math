# A2 · Até que ordem truncar e quantos nós usar?

**Não encontrei contraprova ao passo algébrico do §14.3.** A interpolação e o truncamento continuam válidos numa fibra com multiplicidades, desde que as séries regulares e as inversas exigidas já estejam disponíveis. Para a fibra múltipla ficam em aberto a construção das séries pelo jacobiano e a escolha da base do §14.1.

Conferi [Kiltz v1, pp. 21–23](https://hexagonmath.org/pdf/2612.03048v1#page=21) e o [fonte](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex), linhas 1653–1655, 1691–1708, 1720–1757 e 1806–1847. A previsão anterior aos testes era preservar a janela com o grau completo, inclusive com uma componente nula num nó, e perder informação ao usar apenas $K_1+1$ nós em geral.

## O que se pode provar

Seja $A$ uma álgebra comutativa livre de posto finito positivo sobre uma $\mathbb Q$-álgebra não nula. Ponha $K=K_1=M+K_0$. No quociente por $t^{K+1}$, os representantes $L^+,L^-$ de uma unidade e de sua inversa satisfazem $L^+L^-=1$. Logo $(L^+)^{Q+J}(L^-)^J=L^Q$ para $J>|Q|$, inclusive se $Q<0$. A avaliação num inteiro positivo não desce ao quociente, pois envia $t^{K+1}$ a uma unidade. Por isso o §14.3 interpola o produto polinomial completo antes de reduzi-lo.

Em cada parcela, seja $s=M+E\ge1$ e suponha os fatores externos regulares como no §13.2. Se $s\le K$, basta conhecer os fatores regulares até o grau $K-s$ incluso. O erro no produto desses fatores pertence a $(t^{K-s+1})$ e o deslocamento o leva a $(t^{K+1})$. Se $s>K$, a parcela inteira desaparece. O produto já deslocado pode exigir o grau $K$ inteiro. O traço de multiplicação é linear e comuta com o truncamento e a especialização, pois se calcula pela diagonal de uma matriz na base livre. No caso étale do §14.1, após cisão essa diagonal dá a soma sobre os ramos.

**Limite exato usando só grau e ordem.** Para $P\in t^d A[t]$ com grau até $D\ge d$, bastam $D-d+1$ nós inteiros positivos distintos. Divida cada valor por $x^d$ e interpole. As diferenças dos nós são unidades. Com um nó a menos, $t^d\prod_{i=1}^{D-d}(t-x_i)$ e zero coincidem nas amostras. Todos os coeficientes dos graus $d$ a $D$ diferem, pois as somas simétricas elementares dos nós positivos são positivas. Isso vale até para recuperar um único desses coeficientes. A v1 usa $D_2+1$ nós, com folga pela ordem positiva.

## Controle com produtos da forma (14.1)

Em $A=\mathbb Q^2$, tome $a=(1,2)$, $M=2$, $E=\pm1$, $K_0=1$, $K=3$, $Q=-1$ e $J=2$. Defina

$$
F_a=(1-at)(1+at+a^2t^2+a^3t^3)^2,\qquad P=(t+t^3)F_a.
$$

O grau é $D_2=10$. Temos $P(1)=(0,-450)$ e $P\equiv t+at^2+(1+a^2)t^3\pmod{t^4}$. A tabela mostra o traço nos graus 2 e 3.

| Ensaio | Resultado |
|---|---|
| 11 nós da v1 ou 10 após extrair $t$ | $(3,7)$ |
| Interpolação de grau 3 em 4 nós | $(129694800,-22425850)$ |
| Inversa até o grau 2 ou até o grau 1 | $(3,7)$ ou $(3,-3)$ |
| Produto cortado antes do grau 3 | $(3,0)$ |
| Fator externo $t^{-1}$, antes ou depois do corte no grau 3 | $(7,12)$ ou $(7,0)$ |

**Nove nós falham mesmo com pesos inteiros positivos.** Para $a=1,\ldots,8$, os coeficientes de $F_a$ são $a^i$ para $0\le i\le3$ e $-a^i$ para $4\le i\le7$. Por Vandermonde, esses oito polinômios formam base até grau 7. Assim $tF_a,t^3F_a$ geram os graus 1 a 10. Para $h=t\prod_{i=1}^9(t-i)$, os nove valores são zero, mas $([t^2]h,[t^3]h)=(1026576,-1172700)$.

O ensaio decompõe $7!h$ nos 16 produtos. Os pesos $w$ são inteiros porque os denominadores de Lagrange nos pontos de 1 a 8 dividem $7!$. Aplicar a cada peso $1+\max(w,0)$ numa soma e $1+\max(-w,0)$ na outra dá duas somas de ordem 1 e grau 10 cuja diferença é $7!h$. O teste verifica a igualdade coeficiente por coeficiente. Os pesos são livres neste controle abstrato. A construção não demonstra que provenham da geometria da v1.

**Fibra dupla.** Em $\mathbb Q[\varepsilon]/(\varepsilon^2)$, use $a=1+\varepsilon$. A interpolação dá $P(1)=-32\varepsilon$ e recupera $1+\varepsilon,2+2\varepsilon$ na janela. O traço vale $(2,4)$. Contar o ponto uma vez dá $(1,2)$. O traço anula a parte nilpotente, por isso o teste confere também cada coordenada.

Execute `sh verificar.sh` nesta pasta. O [verificador](verificar.py) usa apenas Python 3 e sua biblioteca padrão, sem rede. Além dos controles, compara 80 interpolações com a expansão binomial exata de $t(1-at)^Q$.
