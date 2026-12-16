# Por que quatro coeficientes a mais podem custar menos?

**Ao passar de $f=320$ para $f=324$ em $r=32$, a divisão linear com cortes próprios economizou 1.119.714 multiplicações por trio, uma queda de 13,72%.** O grau final aumentou, mas o expoente $s$ de $U$ mudou de 79 para 80. Suas representações binárias são `1001111` e `1010000`. A segunda exige três multiplicações de séries a menos por ramo no método binário usado aqui.

Esta é uma comparação entre **dois produtos diferentes** da família $C_f$ definidos em [matematica.md](matematica.md). Aumentar apenas a precisão de uma expressão fixa não gera esse efeito.

| $f$ | $s$ | Bits iguais a 1 em $s$ | Produtos densos por ramo de $C_f$ | Produtos por trio com divisão local | Economia frente a `delta` local no mesmo $f$ |
|---:|---:|---:|---:|---:|---:|
| 320 | 79 | 5 | 12 | 8.162.944,14 | 12,47% |
| 324 | 80 | 2 | 9 | 7.043.230,14 | 14,17% |
| 328 | 81 | 3 | 10 | 7.599.628,14 | 13,27% |
| 336 | 83 | 4 | 11 | 8.325.296,14 | 12,26% |
| 352 | 87 | 5 | 12 | 9.428.848,14 | 10,98% |

Os produtos por trio são médias sobre os 224 casos. O ganho absoluto sobre a referência permanece em 1.163.168 produtos em todas as linhas. Os [contadores C++](registros/operacoes.csv) e o [modelo](modelo.py) permitem reconstruir a tabela.

## Uma família sem percentual limite único

Considere a extensão matemática da contagem, com campo fixo, $r=2^h$, $h\to\infty$ e $f/r\to10$. Para as duas saídas desta rodada e o método de exponenciação binária especificado, o conjunto de limites subsequenciais possíveis da fração de produtos poupados por `serie` frente a `delta`, ambas com cortes próprios, é **todo o intervalo $[12\%,18\%]$**.

### Contenção

Na notação do [modelo](matematica.md), $s=(f-2t-3e)/4$ e $m=\lfloor\log_2 s\rfloor+\operatorname{popcount}(s)-1+t+e$. Como $s/r\to5/2$, temos $\lfloor\log_2 s\rfloor=h+1$ para $h$ suficientemente grande. O número de bits iguais a 1 fica entre 1 e $h+2$. Portanto os limites de $m/h$ pertencem a $[1,2]$.

A preparação custa $O(r^2)$. Tanto $T(f)/r^2$ como $T(10r)/r^2$ tendem a 50 e $T(8r)/r^2$ tende a 32. Logo

$$
\frac{J_\delta}{hr^2}=400+400\,\frac{m}{h}+o(1),\qquad
\frac{J_\delta-J_{\rm serie}}{hr^2}=144+o(1).
$$

Se $m/h\to\rho$, a economia relativa tende a $144/(400+400\rho)$. Como $m/h$ é limitado, qualquer subsequência de economias convergentes admite uma subsequência com $m/h$ convergente. Os extremos possíveis são $144/1200=0{,}12$ e $144/800=0{,}18$.

### Realização de cada limite

Fixe $0\le\theta<1$ e escolha $j=\lfloor\theta h\rfloor$. Eventualmente $0\le j\le h-2$. Tome

$$
f=10r+4\cdot2^j,\qquad s=5\cdot2^{h-1}+2^j-1,\qquad t=2,\quad e=0.
$$

Temos $f/r\to10$. O inteiro $5\cdot2^{h-1}$ tem dois bits iguais a 1 nas posições $h+1$ e $h-1$. Somar $2^j-1$ acrescenta $j$ bits baixos sem transporte. Portanto $m=h+4+j$ e $\rho=1+\theta$. Isso percorre $[1,2)$. Com $f=10r$ temos $s=5\cdot2^{h-1}-1$, com $h$ bits iguais a 1, de modo que $m=2h+2$ e $\rho=2$.

Em particular, as escolhas $f=10r$ e $f=10r+4$ afastam-se por apenas quatro graus em cada etapa e atingem os dois extremos.

## Controle aritmético e alcance

O [programa](escala.py) usa aritmética inteira para conferir as identidades de bits, as margens e a concordância com o painel até $h=5$. Acima disso avalia apenas fórmulas de contagem. Em $h=4096$, as três linhas do [registro](registros/escala.csv) dão 12,001098%, 17,991770% e 14,396751% para a base, $j=0$ e $j=h/2$, respectivamente. A coluna `f_por_r` é arredondada a seis casas. O índice $j$ distingue linhas que parecem coincidir.

A prova do intervalo é matemática e ainda não foi formalizada no Lean. As três rotas locais continuam na classe $\Theta(r^2\log r)$ nesta família. Mudar as cadeias de adição para calcular potências pode mudar os limites percentuais. Nada aqui converte contagens em segundos ou em uma nova taxa para o algoritmo completo de Zhang.
