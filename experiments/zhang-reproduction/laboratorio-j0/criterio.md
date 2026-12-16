# Quando os dois conjugados coincidem em todos os pontos?

Esta nota dá um critério para avaliar um teste de implementação. O objeto observado é a **ação de dois endomorfismos** sobre um conjunto finito. A igualdade das ações nesse conjunto pode esconder que os endomorfismos são diferentes.

## Hipóteses e enunciado

Seja $E:y^2=x^3+7$ ordinária sobre $\mathbb F_p$, com $p>7$ primo e $p\equiv 1\bmod 3$. Escreva $\pi$ para o Frobenius, $\bar\pi$ para o seu conjugado e $t=p+1-\#E(\mathbb F_p)$. Fixe $s\in\{1,-1\}$ e trabalhe sobre o fecho algébrico. Defina

$$
G_s=\ker(\pi-[s]),\qquad N_s=\#G_s=p+1-st.
$$

Aqui $G_1$ é o grupo racional. No laboratório $p\equiv3\bmod 4$ também, então $G_{-1}$ pode ser representado pela torção quadrática $y^2=x^3-7$. De fato, para $i^2=-1$ a mudança $(u,v)\mapsto(-u,iv)$ identifica essa torção com $E$ sobre $\mathbb F_{p^2}$. Como $i^p=-i$, o Frobenius age como a negação nos pontos racionais transportados. Reciprocamente, os pontos afins com $\pi(P)=-P$ têm abscissa em $\mathbb F_p$ e ordenada em $i\mathbb F_p$.

**Critério.** Sob essas hipóteses,

$$
\big(\forall P\in G_s,\ \pi(P)=\bar\pi(P)\big)
\quad\Longleftrightarrow\quad
N_s\mid(p-1)^2.
$$

O teste só precisa de $p$ e $N_s$. A equivalência usa a estrutura especial de $j=0$.

## Demonstração

Escolha uma raiz cúbica da unidade $\beta\ne1$ em $\mathbb F_p$ e ponha $\phi(x,y)=(\beta x,y)$. O anel de endomorfismos contém $\mathbb Z[\phi]$, com $\phi^2+\phi+1=0$. Como a curva é ordinária, o anel é uma ordem em um corpo quadrático imaginário. A ordem de Eisenstein $\mathbb Z[\phi]$ já é maximal, de modo que podemos calcular nesse anel. Em particular $\bar\phi=\phi^2$, $\pi\bar\pi=[p]$ e $\pi+\bar\pi=[t]$.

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

De fato, pelo passo 1 queremos o núcleo comum de $f$ e $[m]$. No anel euclidiano $R=\mathbb Z[\phi]$, o ideal $(f,m)$ tem um gerador $g$. Por Bézout, o núcleo comum é $\ker g$. Como $g$ divide $[m]$, ele é separável. Seu núcleo tem cardinalidade igual ao grau, que é a norma de $g$, ou seja, o índice $[R:(f,m)]$.

Na base $(1,\phi)$ a multiplicação por $f$ tem matriz

$$
\begin{pmatrix}u&-B\\ B&u-B\end{pmatrix}.
$$

O máximo divisor comum das entradas é $d$ e o determinante é $N_s$. A forma normal de Smith tem diagonal $(d,N_s/d)$. Reduzir também por $m$ dá o produto dos dois máximos divisores comuns. Subtraímos um para excluir $O$. A forma abreviada $\gcd(N_s,m)-1$ só é garantida quando o grupo é cíclico.

## Dois exemplos do registro

* **Coincidência total.** Para $p=271$, $s=1$, $N_s=243$, temos $270^2=300\cdot243$. Os 242 pontos afins deixam passar a troca. O outro sinal tem ordem 301 e nenhum de seus 300 pontos afins deixa passar a troca.
* **Coincidência parcial.** Para $p=1303$, $s=-1$, $N_s=1359$ e $d=3$. A conta dá $\gcd(3,1302)\gcd(453,1302)-1=8$. A hipótese de grupo cíclico daria 2. O [registro de testemunhas](resumo.json) mostra os dois comportamentos nessa mesma torção.

## Referências e limites

A motivação é a condição de orientação na [nota de Panu Horsmalahti, §2.1, equações (2.1)–(2.2)](https://github.com/panuhorsmalahti/ecdlp-cm-matrix-gate-sqrt6/blob/ffd7c37c71d154d9d62f2a68c016b457229aa2a4/NOTE.md). Para a teoria de base, ver as notas de Andrew Sutherland, MIT 18.783, outono de 2023, sobre [torção, grau e norma](https://math.mit.edu/classes/18.783/2023/LectureNotes6.pdf), [Frobenius](https://math.mit.edu/classes/18.783/2023/LectureNotes8.pdf) e [anéis de endomorfismos](https://math.mit.edu/classes/18.783/2023/LectureNotes13.pdf). A dedução aqui é uma demonstração em texto, sem formalização em Lean ou reivindicação de prioridade.

[Voltar aos resultados](README.md)
