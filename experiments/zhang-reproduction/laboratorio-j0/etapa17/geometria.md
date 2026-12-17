# O que permanece definido quando dois pontos se juntam?

A resposta depende da expressão. Uma soma sobre pontos distintos pode mudar bruscamente. Para uma família finita e livre, o **traço de multiplicação** de um elemento regular é definido mesmo quando os pontos se juntam. A multiplicidade é parte da conta.

## Ponte com a carta inicial do §12

O [fonte de Kiltz v1](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex), linhas 1383–1449, apresenta uma carta com quatro equações. Depois da normalização, os termos iniciais são formas lineares nas 16 coordenadas de Segre, com escalas diagonais não nulas. Para parâmetros genéricos o artigo obtém 24 pontos simples na carta e usa o jacobiano invertível para levantar os pontos individualmente.

O argumento a seguir vale também para um ponto inicial múltiplo **isolado**, quando as equações normalizadas continuam sendo séries regulares ali. No toro podemos expandir em torno de coordenadas não nulas. As potências negativas das coordenadas então são unidades e a ordem quadrática em $t$ deixa apenas um número finito de termos por grau. Este argumento local não garante que todos os dados usados depois na v1 sejam regulares.

### Lema local

Trabalhe sobre um corpo algebricamente fechado $k$. Centre as quatro equações em um ponto inicial e escreva

$$
A=k[[t,u_1,u_2,u_3,u_4]]/(f_1,f_2,f_3,f_4).
$$

Suponha $0<\mu=\dim_k A/tA<\infty$. Então $A$ é livre de posto $\mu$ sobre $k[[t]]$. Para todo $h\in A$,

$$
\operatorname{Tr}_{A/k[[t]]}(M_h)\bmod t=\mu\,h(0,0),
$$

onde $M_h$ é a multiplicação por $h$.

**Demonstração.** No anel regular local de dimensão cinco, as quatro equações seguidas de $t$ formam um sistema de parâmetros, pois o quociente final tem dimensão zero. É uma sequência regular pelos resultados do Stacks Project [00NQ](https://stacks.math.columbia.edu/tag/00NQ) e [02JN](https://stacks.math.columbia.edu/tag/02JN). Portanto $t$ não anula nenhum elemento não nulo de $A$.

A maximal $\mathfrak m$ de $A$ satisfaz $\mathfrak m^N\subset tA\subset\mathfrak m$ para algum $N$, já que a maximal de $A/tA$ é nilpotente. A completude vale também para as potências de $t$. Levante uma base de $A/tA$. Aproxime qualquer elemento primeiro módulo $t$, depois subtraia a aproximação, divida a diferença por $t$ e repita. A série convergente obtida prova geração. Uma relação não trivial entre os levantamentos permitiria cancelar a menor potência comum de $t$ e daria uma relação não trivial na base residual. Isso prova independência.

O traço da matriz de multiplicação comuta com a redução de seus coeficientes. Em $A/tA$ o elemento $h-h(0,0)$ é nilpotente, portanto sua multiplicação tem traço zero. A parte escalar contribui $\mu h(0,0)$. Ver também [Stacks Project, 0BVH](https://stacks.math.columbia.edu/tag/0BVH). Somando as contribuições de todos os pontos isolados, recupera-se a soma com os comprimentos locais. Se quatro cortes de Segre continuam próprios, sem perder pontos na fronteira da carta, o comprimento total é 24, pelo coeficiente de $x_1x_2x_3x_4$ em $(x_1+x_2+x_3+x_4)^4$ com $x_i^2=0$.

**A recíproca falha.** Em $A=k[[u]]$, com $t=u^2$, a base é $(1,u)$. Depois de inverter $t$, a multiplicação por $u/t$ tem matriz $\left(\begin{smallmatrix}0&1\\1/t&0\end{smallmatrix}\right)$. O traço é zero embora $u/t=1/u$ tenha um polo. O exemplo cabe nas quatro equações tomando $u_1^2=t$ e $u_2=u_3=u_4=0$.

## Um modelo com quatro cortes e 24 posições

Imponha $e_j(x_1,x_2,x_3,x_4)=c_j$ para as quatro funções simétricas elementares. São equações multiafins, logo são cortes de Segre. Para uma única carta e um único valor projetado fixo, a liberdade das formas permite escolher esses cortes iniciais após reverter a escala diagonal. Esta observação não realiza simultaneamente todas as cartas, marcas ou condições da v1.

Com $x_i=u_i/v_i$ e $f(T)=T^4-c_1T^3+c_2T^2-c_3T+c_4$, as equações homogêneas equivalem a

$$
\prod_{i=1}^4(v_iT-u_i)=\left(\prod_{i=1}^4 v_i\right)f(T).
$$

Nenhum $v_i$ pode zerar, pois o lado esquerdo é produto de polinômios não nulos. Uma raiz nula ainda sai do toro. Conservamos esses casos no controle afim e os distinguimos do lema da carta.

Na álgebra quociente escolhemos a primeira raiz da quártica mônica, dividimos por $T-x_1$ e repetimos. As relações sucessivas são mônicas de graus 4, 3, 2, 1. A fatoração resultante dá as quatro relações simétricas, e a identidade do produto dá a construção inversa. Assim a base consiste nos 24 monômios de expoentes menores que 4, 3, 2 e 1, respectivamente. Ver [álgebras de decomposição, proposição 3](https://web.math.ku.dk/~thorup/art/galois.pdf#page=3).

Se as multiplicidades das raízes geométricas são $r_a$, escreva $\mu=\prod_a r_a!$. Há $24/\mu$ pontos distintos, permutados transitivamente pelo grupo simétrico. Seus comprimentos locais são iguais e somam 24, portanto cada um vale $\mu$. O raciocínio com nilpotentes dá, em qualquer característica,

$$
\operatorname{Tr}(M_h)
 =\sum_{\sigma\in S_4}h(\alpha_{\sigma(1)},\ldots,\alpha_{\sigma(4)})
 =\mu\sum_{P\ {\rm distinto}}h(P).
$$

A soma sobre os pontos distintos pode ser não nula quando o traço se anula. Por exemplo, em característica 3 com raízes $0,0,0,1$, tome $h=x_4$. A soma distinta é 1, mas $\mu=6$ é zero no corpo. Em característica 3 com duas duplas ocorre outro fenômeno, pois $\mu=4$ é igual a 1 no corpo.

## Teste com um parâmetro que atravessa uma colisão

Escolha $f_t=((T-1)^2-t)(T-2)(T-3)$ e $h=x_1^2$. Na primeira posição, cada raiz rotulada aparece seis vezes. Assim o traço é $6(2+2t+4+9)=90+12t$. Em $t=0$ os 12 pontos distintos dão soma 45. Cada um tem comprimento dois e o traço dá **90**. As duas raízes $1\pm\sqrt t$ não têm expansão em potências inteiras de $t$ sobre $\mathbb C[[t]]$, enquanto o traço continua polinomial.

O [programa](conferir.cjs) constrói matrizes de ordem 24 por extensões mônicas, verifica os restos das divisões e testa a comutação. A outra conta enumera as 24 permutações das raízes, retendo as repetições. Nas 300 quárticas mônicas que se decompõem nos quatro corpos testados, as duas contas coincidiram para cada um dos 24 monômios. Os 237 desacordos da soma distinta contam uma fibra sempre que ao menos um monômio diverge.

| Corpo | Fibras | Com repetição | Soma distinta diverge | Traço nulo em toda a base |
|---|---:|---:|---:|---:|
| $\mathbb F_2$ | 5 | 5 | 5 | 5 |
| $\mathbb F_3$ | 15 | 15 | 12 | 9 |
| $\mathbb F_5$ | 70 | 65 | 45 | 0 |
| $\mathbb F_7$ | 210 | 175 | 175 | 0 |

Em $\mathbb F_{101}$ conferimos separadamente os 101 valores de $t$. Houve 50 quárticas que não se decompõem no corpo e três com raízes repetidas. O traço da matriz deu $90+12t$ em todos os casos. São exemplos da álgebra dos cortes iniciais. Os testes não reconstroem a família de funções teta da publicação nem a complexidade de avaliar seus coeficientes.

[Saída integral](registros/ensaio.txt) · [Voltar ao relatório](README.md)
