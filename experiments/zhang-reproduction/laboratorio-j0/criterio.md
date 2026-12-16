# Quando os dois conjugados coincidem em todos os pontos?

Esta nota dá um critério para avaliar um teste de implementação. O objeto observado é a **ação de dois endomorfismos** sobre um conjunto finito. A igualdade das ações nesse conjunto pode esconder que os endomorfismos são diferentes.

## Hipóteses e enunciado

Seja $E:y^2=x^3+c$ ordinária sobre $\mathbb F_p$, com $p>7$ primo, $p\equiv 1\bmod 3$ e $c\ne0$. O primeiro censo fixou $c=7$. Escreva $\pi$ para o Frobenius, $\bar\pi$ para o seu conjugado e $t=p+1-\#E(\mathbb F_p)$. Fixe $s\in\{1,-1\}$ e trabalhe sobre o fecho algébrico. Defina

$$
G_s=\ker(\pi-[s]),\qquad N_s=\#G_s=p+1-st.
$$

Aqui $G_1$ é o grupo racional. Quando $p\equiv3\bmod 4$, $G_{-1}$ pode ser representado pela torção quadrática $y^2=x^3-c$. Para $i^2=-1$ a mudança $(u,v)\mapsto(-u,iv)$ identifica essa torção com $E$ sobre $\mathbb F_{p^2}$. Como $i^p=-i$, o Frobenius age como a negação nos pontos racionais transportados. Reciprocamente, os pontos afins com $\pi(P)=-P$ têm abscissa em $\mathbb F_p$ e ordenada em $i\mathbb F_p$. Para $p\equiv1\bmod4$ veja a [escolha da torção](extensao.md).

**Critério.** Sob essas hipóteses,

$$
\big(\forall P\in G_s,\ \pi(P)=\bar\pi(P)\big)
\quad\Longleftrightarrow\quad
N_s\mid(p-1)^2.
$$

Há uma versão quantitativa. **A quantidade exata de coincidências afins é $C_s=\gcd(N_s,(p-1)^2)-1$.** Essa fórmula vale na família acima. A [classificação para outras curvas](classificacao.md) explica quando a divisibilidade deixa de ser suficiente.

## Demonstração

Escolha uma raiz cúbica da unidade $\beta\ne1$ em $\mathbb F_p$ e ponha $\phi(x,y)=(\beta x,y)$. O anel de endomorfismos contém $\mathbb Z[\phi]$, com $\phi^2+\phi+1=0$. Como a curva é ordinária, o anel é uma ordem em um corpo quadrático imaginário. A ordem de Eisenstein $\mathbb Z[\phi]$ já é maximal, de modo que podemos calcular nesse anel. Em particular $\bar\phi=\phi^2$, $\pi\bar\pi=[p]$ e $\pi+\bar\pi=[t]$.

No diferencial invariante $dx/(2y)$, a ação induzida por $\phi$ é multiplicação por $\beta$ e a do Frobenius é zero. Assim, se $\pi=A+B\phi$, escolhemos a orientação por $A+B\beta=0$ no corpo. O conjugado age no diferencial por $t\bmod p$, não nulo por ordinariedade. Já $\pi-[s]$ tem diferencial $-s$, logo é separável e a cardinalidade do núcleo é seu grau, igual à norma $p+1-st$.

**Passo 1.** Em $G_s$ temos $\pi(P)=[s]P$ e $\bar\pi(P)=[sp]P$. Portanto

$$
\pi(P)=\bar\pi(P) \quad\Longleftrightarrow\quad [p-1]P=O.
$$

Se todos os pontos coincidem, $G_s$ está contido em $E[p-1]$, de ordem $(p-1)^2$, pois $p$ é coprimo com $p-1$. Isso prova a necessidade.

**Passo 2.** Suponha agora que $N_s\mid(p-1)^2$. Escreva $f=\pi-s$ e $\bar f=\bar\pi-s$ no anel de Eisenstein. Temos $f\bar f=N_s$ e $f+\bar f=t-2s$. Como $p-1-N_s=s(t-2s)$, o número

$$
r=\frac{(t-2s)^2}{N_s}=\frac{(p-1-N_s)^2}{N_s}
$$

é inteiro. Escrevendo $f=u+v\phi$, obtemos $4N_s=(2u-v)^2+3v^2$ e $2u-v=t-2s$. Vale $v\ne0$, pois um Frobenius inteiro teria norma quadrada, enquanto $p$ é primo. Logo $0\le r<4$. O valor 2 exigiria $(2u-v)^2=3v^2$, impossível para $v\ne0$ inteiro.

**Passo 3.** No corpo de frações, $\zeta=\bar f/f$ satisfaz

$$
\zeta+\zeta^{-1}=r-2\in\{-2,-1,1\}.
$$

Assim $\zeta$ é $-1$, uma raiz cúbica primitiva ou uma raiz sexta primitiva. Todas são unidades de $\mathbb Z[\phi]$. Segue que $\bar f=\zeta f$ tem o mesmo núcleo que $f$. Em cada ponto desse núcleo, ambos os conjugados agem como $[s]$. Isso prova a suficiência.

## Quantos pontos deixam o erro passar?

O critério acima decide se **todos** passam. Para prever quantos passam, escreva $\pi=A+B\phi$, $u=A-s$, $m=p-1$ e $d=\gcd(u,B)$. A contagem de pontos afins em que os resultados coincidem é

$$
C_s=\gcd(d,m)\gcd(N_s/d,m)-1.
$$

De fato, pelo passo 1 queremos o núcleo comum de $f$ e $[m]$. O anel $R=\mathbb Z[\phi]$ é euclidiano. Arredondar as duas coordenadas de um quociente na base $(1,\phi)$ deixa um erro de norma no máximo $3/4$. Seja $g$ um gerador do ideal $(f,m)$. Por Bézout, $g$ é combinação de $f$ e $m$, portanto anula o núcleo comum. Como ambos são múltiplos de $g$, também anulam $\ker g$. Logo o núcleo comum é $\ker g$. Como $g$ divide $[m]$, ele é separável. Seu núcleo tem cardinalidade igual ao grau, que é a norma de $g$, ou seja, o índice $[R:(f,m)]$.

Na base $(1,\phi)$ a multiplicação por $f$ tem matriz

$$
\begin{pmatrix}u&-B\\ B&u-B\end{pmatrix}.
$$

O máximo divisor comum das entradas é $d$ e o determinante é $N_s$. A forma normal de Smith tem diagonal $(d,N_s/d)$. Reduzir também por $m$ dá o produto dos dois máximos divisores comuns. Subtraímos um para excluir $O$. A forma abreviada $\gcd(N_s,m)-1$ só é garantida quando o grupo é cíclico.

## Como eliminar o divisor de Smith da fórmula

Escreva $u=da$, $B=db$, com $\gcd(a,b)=1$. Ponha $n=a^2-ab+b^2$ e $h=2a-b$. Então $N_s=d^2n$ e $m=N_s+s d h=d(dn+s h)$. Segue que

$$
C_s+1=d^2\gcd(n,h),\qquad \gcd(N_s,m^2)=d^2\gcd(n,h^2).
$$

Como $n\equiv a^2\bmod b$, temos $\gcd(n,b)=1$. A identidade $4n=h^2+3b^2$ implica $\gcd(n,h^2)=\gcd(n,3)$. Esse número é 1 ou 3. Ambos os máximos divisores comuns com $h$ e $h^2$ têm os mesmos fatores primos e o segundo é livre de quadrados, logo são iguais. Isso prova a fórmula quantitativa, inclusive nos grupos não cíclicos.

## Dois exemplos do registro

* **Coincidência total.** Para $p=271$, $s=1$, $N_s=243$, temos $270^2=300\cdot243$. Os 242 pontos afins deixam passar a troca. O outro sinal tem ordem 301 e nenhum de seus 300 pontos afins deixa passar a troca.
* **Coincidência parcial.** Para $p=1303$, $s=-1$, $N_s=1359$ e $d=3$. A conta dá $\gcd(3,1302)\gcd(453,1302)-1=8$. A hipótese de grupo cíclico daria 2. O [registro de testemunhas](resumo.json) mostra os dois comportamentos nessa mesma torção.

## Referências e limites

A motivação é a condição de orientação na [nota de Panu Horsmalahti, §2.1, equações (2.1)–(2.2)](https://github.com/panuhorsmalahti/ecdlp-cm-matrix-gate-sqrt6/blob/ffd7c37c71d154d9d62f2a68c016b457229aa2a4/NOTE.md). Para a teoria de base, ver as notas de Andrew Sutherland sobre [torção, grau e norma](https://math.mit.edu/classes/18.783/2023/LectureNotes6.pdf), [Frobenius](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf) e [anéis de endomorfismos](https://math.mit.edu/classes/18.783/2023/LectureNotes13.pdf), além da [exposição de Richard Stanley sobre Smith, teoremas 2.3 e 2.4](https://math.mit.edu/~rstan/papers/snf_survey.pdf).

As partes aritméticas do [critério](lean/Criterio.lean) e da [contagem](lean/Contagem.lean) foram verificadas em Lean. As hipóteses geométricas, incluindo a contagem do núcleo pela forma de Smith, são justificadas em texto. Não reivindicamos prioridade.

[Voltar aos resultados](README.md)
