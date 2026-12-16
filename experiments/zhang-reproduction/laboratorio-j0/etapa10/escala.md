# O intervalo de 12% a 18% depende da cadeia

**Quando $f/r\to10$, a economia de multiplicações da rota de divisão linear sobre a referência converge a 18% com cadeias mínimas. Ao compartilhar a potência entre pares de ramos, o limite passa a 24%.** Uma construção explícita com janelas crescentes alcança os mesmos limites, inclusive com o pré-cálculo cobrado. Isso resolve a oscilação da [etapa 9](../etapa9/escala.md) na escala dominante.

Em cada comparação acima, as duas rotas usam a mesma política para calcular $U^s$. A economia absoluta da divisão permanece igual. A porcentagem cresce porque o custo comum diminui. A economia de trocar **apenas a cadeia** é outra razão, calculada ao fim desta nota.

## Separar a potência dos outros produtos

Usamos o [modelo local anterior](../etapa9/matematica.md), com campo fixo, $r=2^h$, $8r\le f\le11r$, $f=4s+2t+3e$, $t\in\{1,2\}$ e $e\in\{0,1\}$. Ponha $T(f)=(f+1)(f+2)/2$. Uma cadeia de comprimento $L$ forma $U^s$ em $L$ multiplicações de séries densas. Cada uma custa $T(f)$ produtos de corpo.

Escreva $\nu=8$ se calculamos a potência em cada ramo. Se a calculamos uma vez por par de ramos que só diferem em $Y_3$, então $\nu=4$, pois $U$ depende apenas das primeiras duas ordenadas. Depois de formar $U^s$, os fatores $M_3^t B^e$ ainda são aplicados separadamente nos oito ramos. Mantendo o resto do algoritmo, o custo comum da segunda saída após a preparação é

$$
V_{\nu,L}(f)=\big(\nu L+8(t+e)+7\big)T(f).
$$

A troca de oito para quatro avaliações poupa **exatamente $4LT(f)$** produtos em cada rota. O modelo mantém os custos de preparação e projeção da etapa 9. Não atribui a essa troca nenhuma economia adicional na formação de $U$.

Se $f/r\to c\in[8,11]$, então $s/r\to c/4$ e $T(f)/r^2\to c^2/2$. A preparação custa $O(r^2)$ e os termos de quadraturas da primeira saída dão $8hT(10r)$ em `delta` e $8hT(8r)$ em `serie`. Se $L/h\to\lambda$, os custos dos pares satisfazem

$$
\begin{aligned}
J_{\delta,\nu,L}/(hr^2)&\to400+\nu c^2\lambda/2,\\
J_{\mathrm{serie},\nu,L}/(hr^2)&\to256+\nu c^2\lambda/2,\\
E_{\nu,L}=1-J_{\mathrm{serie},\nu,L}/J_{\delta,\nu,L}
&\to\frac{144}{400+\nu c^2\lambda/2}.
\end{aligned}
$$

Assim se explica por que a mudança da cadeia altera a porcentagem apesar de preservar a diferença absoluta.

## Prova para cadeias mínimas e janelas crescentes

Seja $n=\lfloor\log_2 s\rfloor+1=h+O(1)$. Uma cadeia de adição começa em 1 e cada novo expoente soma dois já disponíveis. O maior expoente alcançável cresce no máximo por um fator dois a cada passo. Portanto o comprimento mínimo $L_*$ satisfaz $L_*\ge\lceil\log_2 s\rceil\ge n-1$.

Escolha uma largura $w=\max(1,\lfloor(\log_2 n)/2\rfloor)$, base $q=2^w$ e $k=\lceil n/w\rceil$ algarismos em base $q$. A seguinte construção fornece o outro lado da estimativa.

1. Forme $U,U^2,\ldots,U^{q-1}$ por incrementos unitários, cobrando $q-2$ produtos de séries.
2. Comece com a potência tabelada do algarismo mais significativo. Para cada um dos outros $k-1$ algarismos, faça $w$ quadraturas e multiplique pela potência tabelada do algarismo quando ele for positivo.
3. Se um expoente intermediário já pertence à tabela, use a entrada existente. Depois de sair dela, os expoentes crescem estritamente. O resultado é uma cadeia de adição crescente.

O comprimento $L_w$ obedece a

$$
n-1\le L_*\le L_w\le q-2+(k-1)(w+1)
\le n+n/w+q .
$$

Como $w\to\infty$ e $q=O(\sqrt n)$, tanto $L_*/h$ quanto $L_w/h$ convergem a 1. A mesma prova vale para qualquer largura com $w\to\infty$ e $2^w=o(n)$. Por exemplo, é possível reduzir a tabela para $O(\log n)$ entradas escolhendo $w$ próximo de $\log_2\log_2 n$, ao preço de convergência mais lenta.

**Custo de memória.** A construção usa até $q-1$ séries na tabela e até duas para a potência corrente e o próximo resultado. Isso dá no máximo $(q+1)(f+1)$ coeficientes para esse trecho durante uma avaliação. Processar os dois ramos do par consecutivamente permite manter apenas uma potência final por vez. A conta não inclui as demais séries da interpolação. Uma cadeia mínima em número de produtos pode ter outro pico de armazenamento. A prova compara o custo de **executar** cadeias disponíveis. Procurar uma cadeia mínima por enumeração não faz parte desse custo. A construção por janelas dispensa essa busca.

## O que muda com a razão entre os graus

Para a regra binária, $L_{\rm bin}=\lfloor\log_2 s\rfloor+\operatorname{popcount}(s)-1$. Todos os limites de $L_{\rm bin}/h$ pertencem a $[1,2]$. Para qualquer $c\in[8,11]$, todos os valores desse intervalo são possíveis quando $f/r\to c$. As porcentagens da tabela expressam $E_{\nu,L}$ no limite.

| $c$ | Binária, 8 avaliações | Mínima ou janelas, 8 | Binária, 4 avaliações | Mínima ou janelas, 4 |
|---:|---:|---:|---:|---:|
| 8 | 15,79% a 21,95% | 21,95% | 21,95% a 27,27% | 27,27% |
| 9 | 13,74% a 19,89% | 19,89% | 19,89% a 25,62% | 25,62% |
| 10 | 12% a 18% | 18% | 18% a 24% | 24% |
| 11 | 10,53% a 16,29% | 16,29% | 16,29% a 22,43% | 22,43% |

Para provar a realização dos limites binários, fixe $\theta\in[0,1]$, $d=\lceil\sqrt h\rceil$, $m=h-d$ e, para $d\ge2$,

$$
a=\min\{\lfloor c\,2^{d-2}\rfloor,11\cdot2^{d-2}-1\},\qquad
s=a\,2^m+2^{\lfloor\theta m\rfloor}-1,\qquad f=4s+4.
$$

O mínimo mantém $2r\le s\le 11r/4-1$ inclusive nos extremos. Temos $f/r=c+O(2^{-d})$, $t=2$ e $e=0$. O bloco superior de $s$ usa $O(d)$ bits. O inferior contém exatamente $\lfloor\theta m\rfloor$ bits iguais a 1 sem transporte. Logo $L_{\rm bin}/h\to1+\theta$. A variação decorre das sequências de expoentes escolhidas. Fixar $f=10r$ em todos os termos, por exemplo, seleciona apenas um extremo.

## Quanto se ganha trocando a cadeia?

Mantendo `serie` e o mesmo $\nu$, trocar a binária com $L_{\rm bin}/h\to\lambda$ pela mínima ou pelas janelas dá economia limite

$$
1-\frac{256+\nu c^2/2}{256+\nu c^2\lambda/2}.
$$

Em $c=10$ e $\nu=8$ essa fração vai de zero a 37,88%. Quando a cadeia binária já está perto do piso, pode haver pouca ou nenhuma economia. Se também reduzirmos as avaliações de oito para quatro, a fração passa a $1-456/(256+400\lambda)$, com extremos de 30,49% e 56,82%. Esses percentuais descrevem a extensão assintótica do modelo de séries densas, sem estimar o tempo de execução no painel.

## Verificação numérica

Execute `python3 -IBS escala.py` nesta pasta. O [script](escala.py) contabiliza cada passo da construção por janelas, confere os operandos disponíveis, verifica as duas contagens locais e emite 36 linhas. As frações usam os custos totais dos 224 trios da [base sintética](../etapa8/registros/curvas.csv). O cálculo usa inteiros e arredonda apenas as porcentagens finais. Não aloca polinômios dos tamanhos extrapolados.

| $h$ | $f$ | Passos binários | Passos com tabela incluída | $E_{8,L_w}$ | $E_{4,L_w}$ |
|---:|---|---:|---:|---:|---:|
| 64 | $10r$ | 128 | 90 | 14,91% | 20,67% |
| 64 | $10r+4$ | 66 | 69 | 17,14% | 22,71% |
| 4096 | $10r$ | 8.192 | 4.836 | 16,51% | 22,63% |
| 4096 | $10r+4$ | 4.098 | 4.154 | 17,87% | 23,88% |

As colunas `teto_otima8` e `teto_otima4` usam o piso $\lceil\log_2 s\rceil$ de passos para limitar superiormente a economia $E$ da cadeia mínima. Esse piso pode ser inatingível. O pré-cálculo já torna as janelas mais caras na segunda e quarta linhas. Escolher a mais curta entre a binária e a construção por janelas preserva a prova do limite e evita esse excesso em produtos. As conclusões valem para o modelo da família sintética com $\Theta(r^2\log r)$ multiplicações nas duas rotas.
