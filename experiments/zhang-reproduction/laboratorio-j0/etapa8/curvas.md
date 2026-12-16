# Bateria de 28 curvas sintéticas

[O gerador](curvas.py) produz **224 trios de pontos** em curvas $E:y^2=x^3+7$ sobre corpos primos. Cada faixa contém quatro corpos e cada corpo, oito trios sem repetição de abscissas. A seleção é determinística. Permite comparar fórmulas nas mesmas entradas, mas não representa a distribuição das consultas de Zhang.

| Bits de $p$ e $n$ | Menor $p$ escolhido | Maior $p$ escolhido | Trios |
|---:|---:|---:|---:|
| 12 | 3.511 | 3.931 | 32 |
| 15 | 19.231 | 26.959 | 32 |
| 18 | 170.851 | 223.063 | 32 |
| 21 | 1.060.039 | 1.556.263 | 32 |
| 24 | 8.717.263 | 13.568.179 | 32 |
| 27 | 70.770.163 | 104.765.467 | 32 |
| 30 | 552.602.563 | 592.800.763 | 32 |

## Como a ordem é certificada

Aplicamos o [critério de traço da sexta rodada](../etapa6/bibliografia.md) a $b=7$. Enumeramos $v,|t|$ ímpares positivos nessa ordem, escolhendo o sinal que dá $t\equiv1\pmod3$. Conservamos os quatro primeiros pares admissíveis em cada faixa com

$$
4p=t^2+27v^2,\qquad n=p+1-t,\qquad p\equiv7\pmod{12},
\qquad 28^{(p-1)/6}\equiv -1\pmod p.
$$

Exigimos que $p$ e $n$ sejam primos distintos da largura indicada, verificados por divisão até a raiz quadrada. A condição sobre 28 fixa o símbolo sêxtico de $4b$ em $-1$. Com $\pi=(-t+3v\sqrt{-3})/2$, temos norma $p$ e $\pi\equiv1\pmod3$. A [fórmula de Silverberg, teorema 2.5](https://www.math.uci.edu/~asilverb/bibliography/silverbergagct.pdf#page=2) fornece $\#E(\mathbb F_p)=p+1+\pi+\bar\pi=n$.

Há uma segunda verificação em todos os campos. O primeiro ponto afim $P$ do primeiro trio satisfaz $[n]P=O$. Como $n$ é primo, sua ordem é $n$. A [cota de Hasse](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/resources/mit18_783s21_notes7/) e o teste $p+1+\lfloor2\sqrt p\rfloor<2n$ excluem múltiplos maiores. Nos oito campos de 12 e 15 bits também contamos os pontos diretamente por abscissa, incluindo o infinito.

## Como os trios são escolhidos

Usamos os parâmetros nodais $u_i=2,3,4$ e $\xi_i=u_i/(1-u_i)^2$ da [família da etapa 7](../etapa7/potencias.md). As abscissas candidatas são $j\lfloor p/29\rfloor\bmod p$ para $1\le j<p$. Esse passo é não nulo e percorre os resíduos não nulos uma vez. A condição $p\equiv3\pmod4$ permite obter uma raiz por exponenciação a $(p+1)/4$. Conferimos o quadrado, excluímos zero e usamos o sinal oposto para $j$ par.

O programa evita as três abscissas nodais e exige que os declives $x_i-\xi_i$ sejam distintos no trio. Descarta trios com $U(1)B(1)=0$ para evitar produtos triviais na avaliação final. Na raiz $h$ de $x_2(S)-x_1(S)$ confere ainda $h\notin\{0,1\}$ e $\eta E\psi_3\ne0$ na notação da etapa 7. A falha desse controle interromperia o ensaio. Todos os 224 trios passaram.

## Reprodução

Na pasta desta nota, execute `python3 -IBS curvas.py > /tmp/curvas8.csv`. São necessárias apenas a biblioteca padrão do Python e as constantes do arquivo. A saída tem cabeçalho `bits,p,n,trio,x1,y1,x2,y2,x3,y3`, identificador de trio de 1 a 8, linhas em ordem crescente por largura, primo e trio, e finais de linha LF.

SHA-256 de referência `bd60670b31f6afddf875179bab480994f5a0c5a216a91ce613c7cfeebac8997e`.
