# Cadeias com custos diferentes para quadraturas e produtos

**Para $1\le s\le87$, a cadeia compacta atinge o comprimento mínimo e também o menor custo ponderado com até quatro vetores.** Em 26 expoentes, mantém o comprimento e o pico da [cadeia mínima com desempate lexicográfico](otimas.md), mas troca produtos de potências distintas por quadraturas. O efeito em tempo depende de como a multiplicação de séries trata operandos iguais.

## O que o gerador compara

Partimos de $U$ e calculamos $U^s$. O par $(a,b)$ produz $U^{a+b}$, em ordem crescente do expoente produzido. Denote por $S$ o número de quadraturas e por $M$ o de produtos com expoentes distintos. Nesta nota, $S$ é uma contagem. O comprimento é $L=S+M$ e o peso é $W=S+2M$.

O [gerador](metodos.py) mantém o vetor de $U$ residente e aloca o destino antes de liberar os operandos. O pico conta apenas os vetores de potências. Para $s=1$, a saída é a própria entrada.

- **Binária.** Lê os bits da esquerda para a direita, após o primeiro 1. Cada bit pede uma duplicação do expoente e cada bit 1 pede ainda um incremento. É o método da [etapa 9](../etapa9/compartilhar.cpp).
- **Janela de três bits.** A partir de cada 1, toma o maior bloco ímpar que cabe em três bits. O primeiro bloco inicializa o acumulador. Nos demais, duplica o expoente uma vez por bit e soma o valor do bloco. Zeros entre blocos pedem só uma duplicação. Os termos ímpares 3, 5 e 7 vêm de somas sucessivas com 2, que custa uma quadratura. Partindo do alvo, o gerador conserva apenas os antecessores necessários e ordena as instruções por expoente. Todo pré-cálculo utilizado entra no custo e no pico. Uma janela fixa pode custar mais do que a binária nesses expoentes pequenos.
- **Compacta.** Minimiza, nessa ordem, $W$, $M$, pico e sequência lexicográfica de pares com $a\le b$, sob o teto de quatro vetores. A busca é independente do [gerador de comprimento mínimo](otimas.py).

## Por que a busca dinâmica cobre todas as soluções

Com limite $R$, um estado guarda os expoentes vivos antes da próxima multiplicação. Inclui 1 e o último resultado $x$. Uma operação cujo resultado é descartado sem uso pode ser eliminada, pois todo peso é positivo. É preciso reservar uma posição para o novo resultado. Assim, para $R=3$ o estado é $(1,x)$, e para $R=4$ também pode ser $(1,v,x)$ com $1<v<x$. O estado inicial é $(1)$.

Para cada soma legal $y=a+b>x$, consideramos tanto descartar todos os termos antigos exceto 1 quanto, para $R=4$, conservar um deles. A restrição $y\le87$ é segura pela ordem crescente. O estado resultante contém tudo de que dependem as próximas instruções. Como o maior expoente aumenta a cada passo, percorrer os estados nessa ordem e conservar o melhor prefixo por estado resolve o problema. Os custos são aditivos. Em um empate em $W$ e $M$, o comprimento também coincide, de modo que o desempate lexicográfico é preservado ao anexar a mesma continuação.

Executamos a busca com os dois limites. Comparar os dois vencedores permite desempatar pelo pico real, calculado pelos últimos usos. Os casos $s=1,2$ têm picos 1 e 2. Para $s\ge3$ qualquer cadeia exige pelo menos três vetores.

**O teto de três já explica a binária.** Só se pode duplicar ou incrementar o resultado. Um alvo ímpar acima de 1 exige incremento final. Para um alvo par, suponha que a última duplicação seja seguida por $2k$ incrementos, com $k>0$. Fazer $k$ incrementos antes dessa duplicação atinge o mesmo alvo com peso estritamente menor. Se o primeiro incremento partir de 1, ele próprio é uma quadratura. Logo a última operação ótima para um alvo par é a duplicação. A indução recupera a binária. O programa verifica a igualdade de pesos em todos os 87 casos.

## Contagens e uma consequência para as séries densas

| Método | $L$ em 87 expoentes | $M$ | $W$ | Pico máximo | $L$ em 45 pares $(r,f)$ | $W$ nos 45 pares |
|---|---:|---:|---:|---:|---:|---:|
| Binária | 583 | 181 | 764 | 3 | 245 | 319 |
| Janela | 573 | 209 | 782 | 5 | 246 | 336 |
| Mínima com desempate lexicográfico | 556 | 208 | 764 | 4 | 233 | 323 |
| Compacta | 556 | 163 | 719 | 4 | 233 | 301 |

As primeiras colunas dão peso igual a cada $s$ de 1 a 87. As duas últimas usam uma ocorrência por par $(r,f)$ no [painel anterior](../etapa9/registros/operacoes.csv), que inclui 34 expoentes distintos. As somas ignoram o grau de cada série e quantas vezes a potência é reutilizada.

Se uma quadratura custa $Q$ e um produto geral custa $T$, temos

$$
QS+TM=(2Q-T)L+(T-Q)W.
$$

Quando $Q\le T\le 2Q$, ambos os coeficientes à direita são não negativos. A comparação dos [pares compactos](registros/metodos.csv) com os [pares mínimos](registros/otimas.csv) confirma que a compacta minimiza $L$ nos 87 casos. Pela construção, ela também minimiza $W$ sob o teto de quatro vetores. **Portanto minimiza todo custo nesse intervalo sob o mesmo teto**, sem precisar escolher antecipadamente a razão entre os dois custos. A afirmação sobre minimização simultânea é limitada ao painel.

Numa série truncada até o grau $f$, a multiplicação escolar custa $T=(f+1)(f+2)/2$ produtos de coeficientes. Na quadratura, os pares com índices diferentes aparecem duas vezes. Agrupá-los por simetria deixa $Q=(T+\lfloor f/2\rfloor+1)/2$ produtos, pois $\lfloor f/2\rfloor+1$ pares têm índices iguais. Esses custos satisfazem a condição acima.

Em $f=320$ e $s=79$, as duas cadeias de nove passos têm pico quatro. A mínima com desempate lexicográfico usa duas quadraturas e sete produtos gerais. A compacta usa seis quadraturas e três produtos gerais. Com simetria, $T=51.681$ e $Q=25.921$ dão 413.609 e 310.569 produtos de coeficientes por potência, respectivamente. Se cada quadratura executar uma multiplicação genérica, o custo das duas é idêntico. A contagem exclui somas, alocações, preparação da interpolação e o tempo de escolher uma cadeia.

Execute `python3 -IBS metodos.py` nesta pasta para reproduzir os 261 registros. Cada par da coluna `pares` contém expoentes já disponíveis. O último campo fica vazio para $s=1$.
