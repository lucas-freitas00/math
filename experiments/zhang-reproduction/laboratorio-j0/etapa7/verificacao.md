# Controles independentes para as ordens de polo e os graus

Os testes desta nota usam termos locais de determinantes e interpolação em pontos da família de Zhang. Eles verificam as previsões da [prova de divisores](divisores.md), do [exemplo de três colunas](estrutura.md) e da [cota refinada](revisao.md) sem substituir essas demonstrações por contagens.

## 1. Diagonal, antidiagonal e multiplicidade

Em [ordens.cpp](ordens.cpp), as curvas são $y^2=x^3+ax+b$ em corpos primos pequenos. Escolhemos $P=(x,y)$, $y\ne0$, e fazemos a segunda abscissa variar como $x+t$. Sua ordenada é a série que começa em $\varepsilon y$ para $\varepsilon=1$ ou $-1$. A terceira coluna é fixa e tem abscissa diferente. Tomamos os 24 primeiros pontos em ordem de abscissa com $0<y<p/2$ e combinamos os 12 primeiros com os 12 últimos na mesma ordem.

Pela [fórmula confluente de Zhang](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L31-L48), o determinante para $(i,j,l)$ deve ter, genericamente em nossos quatro primeiros corpos, ordem

$$
\max(0,\varepsilon i j) + \mathbf{1}_{l=0,\ i+\varepsilon j=0}.
$$

Com efeito, quando os blocos assinados coincidem, o determinante ganha a potência $|ij|$. Quando se encontram em pontos opostos e o índice restante é nulo, há uma potência adicional se os tamanhos dos blocos são iguais. Esta segunda multiplicidade é 1 porque os índices deste teste têm módulo no máximo 4 e $p>4$. Para recuperar a ordem da função $W$, subtrai-se a ordem do denominador explícito, $\max(0,ij)$.

A rotina expande $y(x+w)$ pela equação da curva. Se uma coluna tem expansão $\sum c_j w^j$, a linha $h$ do bloco móvel usa $\sum_{j\ge h}\binom jh c_j t^{j-h}$. A eliminação retira de cada coluna a maior potência comum de $t$ ainda visível, descontando-a da precisão. Em seguida um pivô com termo constante não nulo permite eliminar as demais linhas. O termo líder do determinante inclui o sinal das trocas e o ajuste pelas multiplicações de linhas. O programa nunca divide por fatoriais.

Usamos $1\le i\le4$, $1\le |j|\le4$, $-4\le l\le4$ e as duas escolhas de $\varepsilon$. O corte fica um grau acima da previsão. Uma série nula até esse limite só é contabilizada como tendo ordem superior. Em cada um dos **2.304 grupos** de 12 amostras, a ordem mínima observada coincidiu com a previsão. Os **170 casos** em que a ordem foi maior mostram o efeito de escolher pontos especiais.

| $(p,a,b)$ | Arcos | Ordem maior que a mínima prevista |
|---|---:|---:|
| $(101,1,1)$ | 6.912 | 84 |
| $(103,0,7)$ | 6.912 | 56 |
| $(257,2,3)$ | 6.912 | 30 |
| $(1303,0,7)$ | 6.912 | 0 |

### Dois controles de natureza diferente

- Nos mesmos corpos, para $Y=5,7,9,11$, conferimos tanto a ordem quanto o coeficiente principal na antidiagonal de $W_{(Y,Y,0)} W_{(6,5,1)} W_{(2,1,0)}^2$. As 192 verificações deram ordem de polo $m=Y^2+33$ e coeficiente $Y(2y)^m/(x-x_3)^5$. A [verificação em característica 13](registros/estrutura.txt) testa também a projeção nas ordenadas finais.
- Em característica 5, a fórmula que desconta somente uma unidade para $W_{(5,5)}$ pode falhar. Em $y^2=x^3+x+1$ os quatro arcos disponíveis deram ordem 5 no determinante e polo de ordem 20. Em $y^2=x^3+1$ os dois arcos deram ordem 25 e nenhum polo ao longo deles. A diferença é coerente com a multiplicidade local da multiplicação por 5. A [nota de divisores](divisores.md) distingue o anel universal das fibras lisas.

[Registro das ordens e dos coeficientes](registros/ordens.txt)

## 2. A cota de grau é atingida?

O [ensaio em Python](graus.py) escolhe a família com $p=1303$, curva final $y^2=x^3+7$, pontos finais $(1,201)$ e $(2,620)$ e parâmetros nodais 2 e 3. Avaliamos $W_{(m,-m)}$ e a soma $W_{(m,m)}+W_{(m,-m)}$ após multiplicar **a soma** por duas potências diferentes de $\delta=x_2-x_1$.

1. Usamos os 310 valores de $S$ em que a curva é lisa, as abscissas são distintas e as duas ordenadas de cada coluna são distintas e racionais.
2. Em cada valor, reconstruímos os quatro determinantes nas duas escolhas de cada ordenada e usamos a interpolação linear da seção 5. Trocar o sinal da segunda coluna permuta os quatro determinantes. O fator $\delta^{m^2}$ do denominador ocorre apenas no índice $(m,m)$.
3. O grau é recuperado por diferenças divididas de Newton nos primeiros $4m^2$ nós. Esse número vem do limite mais folgado $B_*-h_0=4m^2-1$. A conta não usa a cota de $3/4$ para determinar quantos nós bastam. Os demais valores são reservados para testar as previsões.

| $m$ | Grau de $W_{(m,-m)}$ projetado | Soma com $\delta^{m^2-1}$ | Soma com $\delta^{m^2}$ | Nós reservados |
|---:|---:|---:|---:|---:|
| 2 | 7 | 10 | 11 | 294 |
| 3 | 17 | 25 | 26 | 274 |
| 4 | 31 | 46 | 47 | 246 |
| 5 | 49 | 73 | 74 | 210 |
| 6 | 71 | 106 | 107 | 166 |
| 7 | 97 | 145 | 146 | 114 |
| 8 | 127 | 190 | 191 | 54 |

A cota inteira $\lfloor3(4m^2-1)/4\rfloor=3m^2-1$ foi atingida na terceira coluna de graus. A potência comum mínima reduz o valor em uma unidade. Todos os valores reservados passaram. O [CSV](registros/graus.csv) registra os resultados. O exemplo sustenta a distinção entre reduzir o coeficiente de uma cota de grau e mudar a ordem de crescimento dessa cota.
