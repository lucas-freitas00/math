# Da projeção ao limite de tempo

[Resultados e reprodução](README.md) · [Demonstrações condicionais em Lean](Custos.lean)

## 1. O que a v1 conta

Fixamos o [preprint de Zhang de 16 de dezembro, v1](https://hexagonmath.org/2612.02490v1), na [revisão 2497f9b3](https://github.com/kzoacn/math/commit/2497f9b3a12b89fcedf0568245486fd770fc0ed3). O objeto é o [teorema 1.2](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/introduction.tex#L9-L51). A prova formal de existência do teorema 1.1 é separada. A versão explícita da constante ainda depende da análise escrita.

Sejam $n=3+\lceil\log_2 q\rceil$, $X_n=\sqrt{n\log_2 n}$ e $D_*=2^{O(\sqrt n)}$. Cada ocorrência de $D_*$ pode ter constantes diferentes. Seu logaritmo é $o(X_n)$. Na [seção 10](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L9-L33) um grupo fixa a soma, o ramo e as diferenças. Um nó devolve um elemento do anel por chamada. Um mesmo nó em dois grupos conta duas vezes.

| Parcela | Cota de operações, omitindo $D_*$ | Após contabilizar o movimento da cabeça |
|---|---:|---:|
| Construção de séries, incluindo recomputações | $K^4\le D_*Y^8$ | $D_*Y^{10}$ |
| Avaliação externa de representantes | $NK\le D_*Y^4$ | $D_*Y^6$ |
| Interpolação de Lagrange descrita na v1 | $N^3\le D_*Y^6$ | $D_*Y^8$ |
| Demais leituras e divisões, ordem $K+N$ | $D_*Y^2$ | $D_*Y^4$ |
| Até $D_*Y^2$ chamadas locais | $D_*Y^4n^{d/2}$ por chamada | $D_*Y^6n^{d/2}$ no total |

As linhas externas usam a mesma cota de varredura $D_*Y^2$. A última linha usa o espaço curto da chamada. A [conta da fita](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L105-L166) limita as transições por um fator polinomial no tamanho $R_0$ do registro vezes

$$
(G+N_0+1)(1+S+S_0)+N_0(L_0+1)(1+S_0).
$$

Aqui $G\le D_*Y^8$, $N_0,S\le D_*Y^2$, $L_0\le D_*Y^4n^{d/2}$ e $S_0,R_0\le D_*$. O espaço publicado é limitado por $D_*Y^2$ bits. A tabela reparte **limites superiores**, sem atribuir percentuais de tempo às linhas. Os produtos modulares e bytes do painel têm outras unidades.

## 2. O teste de custo zero

A primeira observação é que a interpolação isolada contribui no máximo $D_*Y^8$ transições nessa conta. Removê-la deixa o termo $D_*Y^{10}$ da construção de séries. Como teste ainda mais favorável, atribuímos custo zero a toda a parte externa, inclusive a essa construção. Mantemos a cota dos nós. Este é um exercício sobre a expressão, sem alegar que tal máquina existe.

Com $d\sim\alpha\sqrt{n/\log_2 n}$, $\alpha>0$, temos $\log_2Y/X_n\to1/\alpha$. A soma original é limitada por $D_*(Y^{10}+Y^6n^{d/2})$. O coeficiente obtido para $\log_2 T/X_n$ é

$$
F_e(\alpha)=\max\left\{\frac e\alpha,\frac6\alpha+\frac\alpha2\right\},
\qquad 0\le e\le10,
$$

onde $e=10$ representa o termo externo original. Em $e=0$ o primeiro termo é irrelevante. Para qualquer $\alpha>0$,

$$
\frac6\alpha+\frac\alpha2-\sqrt{12}
=\frac{(\alpha-\sqrt{12})^2}{2\alpha}\ge0.
$$

Em $\alpha=\sqrt{12}$, até $10/\alpha\approx2{,}887$ fica abaixo de $\sqrt{12}\approx3{,}464$. Logo $\min F_e=\sqrt{12}$ em todo esse intervalo de $e$. Os lemas `nos` e `atinge` de [Custos.lean](Custos.lean) verificam as desigualdades após eliminar os denominadores. A identidade de mínimo já consta no artigo. Aqui usamos essa identidade para testar a transferência da etapa 12. A conclusão limita o que se deduz mantendo intacta a estimativa dos nós. Ela não estabelece um custo mínimo para o problema ou para outras implementações.

## 3. Quais saídas podem compartilhar uma projeção?

Denotamos por $M$ o número de colunas compatíveis no painel. Esse símbolo aqui é local. Na [seção 2 do artigo 10 da Cypher Stack](https://github.com/cypherstack/ecdlp-golf/blob/ac9166a18456ff8c512df5ce082f15e1f9fc4bdf/papers/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/main.tex#L118-L209), uma variante produz de uma vez $J_*+1$ saídas por ramo. Na v1 de Zhang a interface de cada chamada retorna um valor. A identidade da projeção vale para uma saída, mas o benefício da partilha exige um lote compatível.

- Com nós, corte e funcional comuns, aplicar os momentos à base e depois às amostras equivale a aplicar os momentos aos coeficientes reconstruídos. Basta que os pesos efetivos coincidam. Ter apenas os mesmos nós é insuficiente.
- Em $\mathbb F_7$, nos nós $1,2,3$, use $t=S$. Para $H=t^2$ e $W=1$, cortes 1 e 2 dão 0 e 1. Para $H=t$, corte 2 e pesos $1$ ou $1+S$, os valores são 1 e 2. São duas falhas de compartilhamento indevido.
- A [seção 7 da v1](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/lifting.tex#L45-L64) impõe a divisão exata dos coeficientes baixos, com normalização própria por grupo. Em $R=\mathbb Z/p^{e+1}\mathbb Z$, se $h_j\in p^e R$, então $\sum_j\tilde\mu_j h_j\in p^eR$. A divisão por $p^e$ seguida de redução módulo $p$ dá $\sum_j\mu_j(h_j/p^e)$ no corpo. Mudar o levantamento de $\mu_j$ por um múltiplo de $p$ deixa o produto inalterado no anel. A divisibilidade dos valores individuais dos nós não é necessária.

Em [grupos.py](grupos.py) usamos $p=5,7$, $e=1,2$, duas escolhas de nós e todos os trios $a,b,c\in\mathbb F_p$ em $2p^e(a+bt+ct^2)+t^3$. O corte é 2, os momentos são $(6,5,1)$ e a normalização residual divide por 2 no corpo. As rotas coincidiram em [1.872 casos](registros/grupos.txt). Nenhuma das 7.488 amostras era divisível por $p$. Reduzir a soma módulo $p$ antes de dividi-la apagou os 1.576 resultados não nulos. O controle cobre esses anéis escalares. A possibilidade de compartilhar todos os grupos da v1 não foi assumida.

## 4. Limite para a economia relativa

Sejam $L=K+1$, $N$ o número de nós e $I$ os produtos por inversão. Generalizamos a [contagem da etapa 12](../etapa12/custos.md) para $N$ variável. Uma única preparação de momentos por lote custa $\binom{K+2}{3}$ produtos na implementação densa. O restante da preparação e as bases são comuns às duas rotas. Com $A$ representando qualquer custo extra comum, medido em produtos, temos

$$
\begin{aligned}
C&=NL+\binom{K+2}{3}+N(N-1+2I+2L)+A,\\
T&=C+(N+1)LM,\qquad P=C+N(L+M),\\
T-P&=((N+1)K+1)M-N(K+1).
\end{aligned}
$$

Aqui $T$ é a tabela e $P$ a projeção. A tabela do laboratório usa uma construção de bases comum às duas rotas. Ela difere da reconstrução de cada base do zero que entra na cota $O(N^3)$ da v1. O custo cúbico comum acima pertence a esta implementação dos momentos. O argumento a seguir não afirma que toda implementação deve pagá-lo.

Para $K\ge1$ e $M=1$, $T-P=K+1-N$. A partir de duas saídas há economia de produtos. Para $M\ge1$, $|T-P|\le(N+1)(K+1)M$. Como $6C\ge K(K+1)(K+2)$,

$$
\frac{|T-P|}{T}\le\frac{6(N+1)M}{K(K+2)}.
$$

O lema `margem` verifica que $6s(N+1)M\le K(K+2)$ implica $s|T-P|\le T$. O lema `relativo` trata de sequências para as quais a hipótese se verifica eventualmente para cada inteiro $s>0$. Isso implica $P/T\to1$ quando $(N+1)M=o(K^2)$. Por outro lado, os vetores têm $5L+LM$ e $5L+M$ elementos. A diferença é $KM$ em qualquer tamanho. O ganho relativo de tempo e a economia de espaço podem seguir comportamentos distintos.

### A ligação assintótica com a v1

Usamos as [dimensões da seção 4](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L27-L46), o [corte da seção 5](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L21-L34) e o [número de nós da seção 7](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/lifting.tex#L38-L49). Para um centro, concedemos ao painel até uma saída por esfera, usando as dimensões da v1. Trata-se de uma comparação condicional. As tabelas de parâmetros próprios do artigo 10 são outra configuração.

$$
1\le M\le 1+\frac{a(B-1)^2}{4}\le D_*,
\qquad 4Y^2\le K\le D_*Y^2,
\qquad N\le D_*Y^2.
$$

Logo $(N+1)M/K^2\le D_*/Y^2\to0$, porque $\log_2Y$ cresce como $X_n/\sqrt{12}$ e $\log_2 D_*=o(X_n)$. **Mesmo permitindo todas essas saídas juntas, a fração de produtos poupada tende a zero no modelo com preparação cúbica por lote.** Também $M=K^{o(1)}$, de modo que os dois vetores têm $K^{1+o(1)}$ elementos. Sua razão ainda pode crescer. Esta análise não demonstra a estimativa numérica de memória do artigo 10 em todo tamanho finito.

### Quando o lote muda o resultado

Como controle abstrato, fixe $N=2K+3$ e $I$ constante na fórmula de contagem. Para $M\sim cK$ com $c>0$, sem cobrar a geração, $T/K^3\to1/6+2c$ e $P/K^3\to1/6$. A economia relativa tende a $12c/(1+12c)$. Cobrando $N(N-1)M$ produtos de Horner, a mesma conta dá $12c/(1+36c)$. Há percentuais altos com ordem cúbica nas duas rotas. São limites das fórmulas de contagem, sem supor um número infinito de nós distintos em um corpo fixo.

## 5. Onde vale o limite de um terço

No ensaio novo, $A=N(N-1)M$. Escreva $C_0=C-A$. Para $N=2(K+1)+u$, $u\ge0$, a diferença é

$$
3P-2T=C_0+3N(K+1)+M\big((N+1)u+N\big)>0.
$$

Assim $(T-P)/T<1/3$. Nenhum limite análogo de tempo de CPU decorre só das multiplicações. Com $K=8$, $M=4.096$, $I=20$ e $N=17$, os totais de 1.779.195 e 1.185.428 produtos dão $3P<2T$. Com 18 nós o sinal se inverte. O [painel](registros/custos.csv) e os lemas `horner` e `excecao` verificam a fronteira. O controle não usa as cargas reais dos nós de Zhang.

## 6. O que muda em tamanho finito

O [script de escala](escala.py) aplica os tetos inteiros da v1 em todos os 65.473 valores de $n$ de 64 a 65.536. Compara $Y^8$ e $n^d$ por inteiros, equivalentes à comparação das parcelas $Y^{10}$ e $Y^6 n^{d/2}$. Usamos $C_{\rm diag}(n)=\log_2(Y^{10}+Y^6 n^{d/2})/X_n$ apenas como indicador **sem os fatores ocultos**. Aqui $n$ segue a convenção do artigo, incluindo o acréscimo de três. Os dados não são tempos medidos.

| $n$ | $g=\lceil a/d\rceil$ | $10\log_2 Y/X_n$ | $(6\log_2 Y+(d/2)\log_2 n)/X_n$ | $C_{\rm diag}(n)$ |
|---:|---:|---:|---:|---:|
| 64 | 1 | 4,085 | 4,288 | 4,293 |
| 1.024 | 1 | 3,162 | 3,676 | 3,676 |
| 4.096 | 1 | 2,887 | 3,464 | 3,464 |
| 4.097 | 2 | 5,773 | 5,141 | 5,773 |
| 65.536 | 2 | 5,000 | 4,734 | 5,000 |

Na passagem de 4.096 para 4.097, $(a,d)$ muda de $(64,64)$ para $(65,62)$ e $Y=B^g$ passa de $B$ para $B^2$. A parcela maior troca cinco vezes nos [intervalos verificados](registros/intervalos.csv). Os fatores omitidos podem mudar a ordenação real. Por isso, inferir o tempo dominante a partir de poucos tamanhos ou ajustar uma reta ao [indicador](registros/escala.csv) seria inconclusivo. A conclusão assintótica vem da desigualdade da seção 2.
