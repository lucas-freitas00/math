# A orientação da rotação determinada pela duplicação

## Enunciado

Sejam $p>3$ primo com $p\equiv1\pmod3$ e $E_c:y^2=x^3+c$ sobre $\mathbb F_p$, com $c\ne0$ e $n=\#E_c(\mathbb F_p)>3$ primo. Defina

$$
\gamma=c^{(p-1)/3}\in\mathbb F_p,\qquad
\rho(x,y)=(\gamma x,y),\qquad D(P)=[2]P.
$$

Fixar $\gamma$ especifica qual das duas rotações chamamos de direta. A definição é importante porque trocar arbitrariamente a raiz cúbica trocaria os nomes dos dois sentidos. A rotação $\rho$ fixa o infinito. Não é a identidade, pois $c$ cubo implicaria um ponto racional de ordem 2 em $y=0$.

**Proposição.** A ação de $D^{(n-1)/3}$ no grupo racional é dada por esta tabela. As duas primeiras condições são disjuntas.

| Condição | Ação em todo o grupo | Valor no CSV |
| --- | --- | ---: |
| $p+n\equiv5\pmod9$ | $\rho^{-1}$ | −1 |
| $n=X^2+27Y^2$ para inteiros $X,Y$ | Identidade | 0 |
| Demais casos | $\rho$ | 1 |

Somente os resíduos 2 e 5 podem ocorrer para a soma. Quando a ordem de 2 módulo $n$ é $3R$ e $n-1=192R$, a segunda linha é impossível. Além disso,

$$
D^{(n-1)/3}=D^{64R}=D^R
$$

pois $63R$ é múltiplo de $3R$. **Nesse perfil, uma soma módulo 9 determina o sentido da rotação após um terço do ciclo de duplicações.**

## 1. Um caráter em dois corpos

Na [notação da rodada anterior](../README.md), escreva $\pi=A+B\phi$, com $\pi$ o Frobenius e $\phi(x,y)=(\beta x,y)$ para uma raiz cúbica primitiva da unidade. A curva é ordinária. De fato, as órbitas de $\phi$ fora de $O$ têm tamanho 3, pois $x=0$ daria pontos de ordem 3. Segue $n\equiv1\pmod3$, e $p+1-n\equiv1\pmod3$ é não nulo e tem valor absoluto menor que $p$ por Hasse. O [anel de endomorfismos](../../criterio.md) é o dos inteiros de Eisenstein. Escreva $\mathcal O=\mathbb Z[\omega]$ com $\omega^2+\omega+1=0$ e identifique $\omega$ com $\phi$.

Ponha $f=\pi-1=(A-1)+B\omega$. Então $N(\pi)=p$ e $N(f)=n$. A ação de $\mathcal O$ no grupo racional induz um isomorfismo de $\mathcal O/(f)$ com $\mathbb F_n$. Com efeito, $f$ age por zero, o quociente tem $n$ elementos, e as multiplicações inteiras já fornecem os $n$ endomorfismos do grupo cíclico de ordem prima. Denote por $\lambda$ a redução de $\omega$ nesse quociente.

O traço $t=2A-B=p+1-n$ é ímpar, portanto $B$ é ímpar. Nos pontos de ordem 2 do fecho algébrico, $\pi$ age como $\phi^e$ onde $e=1+(A\bmod2)$, pois $\pi\equiv\omega^e$ em $\mathcal O/2\mathcal O$. Por outro lado, se $z^3=-c$, então $z^p=\gamma z$. Isso identifica $\rho=\phi^e$ e determina a orientação. Nos pontos $(0,y)$ de ordem 3, $\phi$ é trivial e o Frobenius troca o sinal de $y$ porque $c$ é não quadrado. Consequentemente $U=A+B\equiv-1\pmod3$.

## 2. Cálculo da soma de Jacobi

Escolha $\chi:\mathbb F_n^\times\to\{1,\omega,\omega^2\}$ tal que $\chi(z)\equiv z^{(n-1)/3}\bmod f$ e estenda por $\chi(0)=0$. A redução é uma bijeção nas raízes cúbicas, pois $n\ne3$. Seja

$$
J=\sum_{z\in\mathbb F_n}\chi(z)\chi(1-z).
$$

Precisamos determinar a unidade que multiplica $f$ em $J$. Seguem os detalhes para evitar uma ambiguidade de sinal.

* **Divisibilidade por $f$.** No quociente, a soma é a de um polinômio de grau $2(n-1)/3<n-1$. A soma de cada monômio nesse intervalo sobre $\mathbb F_n$ é zero no corpo, incluindo o termo constante.
* **Norma.** Em $J\bar J$, substitua $x=uy$ no par de índices e exclua $y=0,1$, que contribuem zero. A soma interna de $\chi((1-uy)/(1-y))$ vale $n-2$ se $u=1$. Se $u\ne1$, a transformação fracionária percorre o corpo exceto $1,u$, dando $-1-\chi(u)$. Multiplicando por $\chi(u)$ e somando em $u$, as somas completas de $\chi$ e $\chi^2$ são zero. Obtemos $J\bar J=n$.
* **Normalização módulo 3.** Escreva $\delta=\omega-1$, de modo que $\delta^2=-3\omega$. Para $z\ne0$, escreva $\chi(z)=\omega^{r(z)}$, com $r(z)\in\{0,1,2\}$. Cada valor ocorre $(n-1)/3$ vezes e $r(1)=0$. Logo $J\equiv n-2+2\delta(n-1)\equiv-1\bmod3\mathcal O$.

Temos $f=U-1+B\delta\equiv1+B\delta\equiv\omega^B\bmod3\mathcal O$. Como as seis unidades têm imagens distintas módulo $3\mathcal O$, os três fatos anteriores fixam

$$
J=-\omega^{-B}f.
$$

Agora emparelhe $z$ e $1-z$ no somatório de $J$ módulo $2\mathcal O$. Só sobra $z=1/2$. Esse termo é $\chi(2)^{-2}=\chi(2)$. Como $f\equiv\omega^e-1\equiv\omega^{-e}\bmod2\mathcal O$ e as três raízes continuam distintas em $\mathbb F_4$, resulta a identidade exata

$$
\chi(2)=\omega^{-B-e}.
$$

## 3. Regra módulo 9

A rotação inversa corresponde a $\omega^{-e}$. Pela identidade, essa ação ocorre se e somente se $3\mid B$. Somando as duas normas e usando $U=3w+2$, obtemos

$$
p+n=2U^2-2U+1-3(2U-1)B+6B^2
\equiv5+6B^2\pmod9.
$$

Quando $3\mid B$, a soma vale 5 módulo 9. Nos outros casos vale 2. Trocar $\phi$ por $\phi^2$ troca $B$ por $-B$ e $e$ por $-e\bmod3$, preservando a conclusão relativa a $\rho$.

Para distinguir a identidade da rotação direta, escreva $J=a+b\omega$. A normalização dá $3\mid b$. A condição $\chi(2)=1$ equivale a $J\equiv1\bmod2\mathcal O$, ou a $2\mid b$ porque a norma é ímpar. Com $b=6Y$ segue $n=(a-3Y)^2+27Y^2$. Reciprocamente, se $n=X^2+27Y^2$, o elemento $X+3Y(1+2\omega)$ tem norma $n$ e vale 1 módulo 2. Escolha o sinal que o torna $-1$ módulo $3\mathcal O$, possível pois $3\nmid X$. Pela fatoração única e pela normalização, o elemento obtido é $J$ ou $\bar J$. Logo $J\equiv1\bmod2\mathcal O$. Resta apenas a rotação direta quando nenhuma das condições especiais vale.

## 4. Aplicação e limites

Na secp256k1, $p\equiv n\equiv7\pmod9$, portanto a soma vale 5. A rotação determinada por $D^R$ é **a inversa** da referência construída com o coeficiente 7. Há uma segunda verificação aritmética. Os $A,B$ da [prova dos parâmetros](../Periodo.lean) satisfazem $A$ ímpar, $\gcd(B,n)=1$ e $A+B(2^R\bmod n)\equiv1\bmod n$. Assim $2^R$ age como $\phi$ e $\rho=\phi^2$.

[Composicao.lean](Composicao.lean) verifica a redução da soma módulo 9 e as congruências específicas, incluindo $2^R\bmod n$. A identificação geométrica, a soma de Jacobi e a classificação geral são provas em texto. A caracterização clássica de 2 como cubo por $X^2+27Y^2$ aparece em [Cox, Primes of the Form x² + ny², §4](https://www.math.utoronto.ca/~ila/Cox-Primes_of_the_form_x2%2Bny2.pdf#page=97). Para a normalização de Jacobi, veja [Booher, teorema 13 e proposição 14](https://www.math.canterbury.ac.nz/~j.booher/expos/cubic_rec_promys.pdf#page=4). Não reivindicamos prioridade da classificação.

[Resultados e reprodução](README.md)
