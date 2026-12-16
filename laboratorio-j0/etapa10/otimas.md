# Cadeias mínimas com limite de memória

**A exponenciação binária é ótima com até três vetores de potências residentes neste modelo.** Entre os expoentes de 1 a 87, um quarto vetor permite encurtar a cadeia em 26 casos. Em todos eles, quatro vetores já bastam para atingir o menor comprimento possível.

## O que um passo custa

Partimos do vetor de coeficientes de $U$. O par $(a,b)$ produz $U^{a+b}$ multiplicando os vetores de $U^a$ e $U^b$. Um quadrado e um produto custam um passo cada. Usamos apenas adições de expoentes positivos e exigimos que as somas sejam estritamente crescentes. O pico aqui é o número de vetores de potências de $U$ simultaneamente residentes nessa ordem. O vetor original de $U$ permanece disponível até o fim. O destino, inclusive o último, é alocado antes de liberar os operandos. Não contamos os demais dados da interpolação.

O [gerador](otimas.py) minimiza primeiro o comprimento, depois esse pico, e por fim a sequência de pares em ordem lexicográfica, com $a\le b$. O problema de escalonar operações fora da ordem crescente, sobrescrever operandos ou recomputar valores tem regras diferentes.

## Busca exaustiva

Seja $s$ o objetivo. Partindo de 1 e dobrando no máximo a cada passo, uma cadeia exige pelo menos $\lceil\log_2 s\rceil$ passos. A cadeia binária da esquerda para a direita dá a cota superior

$$
L(s)=\lfloor\log_2 s\rfloor+\operatorname{popcount}(s)-1.
$$

O programa percorre os comprimentos inteiros nesse intervalo em ordem crescente. Para cada prefixo cujo maior termo é $v$, com $j$ passos restantes **depois** da próxima soma $w$, examina todos os pares que satisfazem

$$
\max\left(v+1,\left\lceil s/2^j\right\rceil\right)\le w\le s-j.
$$

O limite inferior decorre do crescimento estrito e do máximo de $j$ duplicações. O superior decorre de que restam $j$ aumentos de pelo menos uma unidade. A enumeração é descendente nos dois operandos. Interromper o laço quando nem o maior par restante alcança o limite inferior não elimina uma solução válida.

São permitidas somas entre quaisquer termos anteriores, inclusive dois iguais. Decomposições diferentes de uma mesma soma são preservadas porque podem mudar o último uso dos vetores. Para $s=79$ há 621 sequências mínimas de expoentes e 660 sequências mínimas de pares. Entre as 660, os picos de 4, 5 e 6 vetores ocorrem, respectivamente, 262, 390 e 8 vezes.

O primeiro comprimento viável é mínimo. Para o comprimento, exigir ordem crescente não perde soluções mesmo que imaginemos um programa de produtos sem restrição de ordem. Basta descartar operações inúteis, fundir resultados de expoente igual e ordenar os demais pelo expoente, pois os operandos de cada soma são estritamente menores que o resultado. Essa reordenação pode afetar o pico, motivo pelo qual a conclusão sobre memória fixa a ordem crescente.

**Dois testes de memória.** O gerador percorre cada cadeia candidata de trás para frente. Ao atravessar uma soma remove o expoente produzido do conjunto de valores necessários e inclui os dois operandos. O tamanho desse conjunto mais um destino é o pico naquele passo. Na cadeia escolhida, uma segunda passagem parte de $U$, valida as dependências, aloca o destino e libera cada vetor após seu último uso. As contagens devem coincidir.

## Prova do limite de três vetores

Para qualquer $s\ge3$, considere um passo após o primeiro. Pouco antes de alocar o destino, com um teto de três vetores, só podem estar presentes $U$ e o resultado mais recente $U^v$. Como a próxima soma deve exceder $v\ge2$, só pode dar $2v$ ou $v+1$.

A função $L$ acima começa em $L(1)=0$ e satisfaz $L(2v)=L(v)+1$. Ao incrementar $v$, seja $t$ o número de bits 1 consecutivos no extremo direito de sua representação binária. O número de bits 1 muda em $1-t$. A parte inteira do logaritmo só cresce se $v+1$ for potência de dois, situação em que $t\ge1$. Portanto $L(v+1)-L(v)\le1$ em todos os casos. Alcançar $s$ exige pelo menos $L(s)$ passos. A cadeia binária realiza exatamente esse número com o teto de três vetores.

Logo qualquer melhoria estrita sobre a binária exige pelo menos quatro vetores. Na faixa estudada, a enumeração encontra uma cadeia mínima com quatro vetores para cada melhoria. Isso determina toda a fronteira entre comprimento e pico no modelo. Para $s=1$ basta a entrada e para $s=2$ basta uma alocação adicional.

## Resultados

| Expoentes contados | Casos | Empates | Um passo poupado | Dois passos poupados | Soma binária | Soma mínima |
|---|---:|---:|---:|---:|---:|---:|
| Todos de 1 a 87 | 87 | 61 | 25 | 1 | 583 | 556 |
| Distintos da [etapa 9](../etapa9/registros/operacoes.csv) | 34 | 24 | 9 | 1 | 209 | 198 |
| Por par $(r,f)$ da etapa 9 | 45 | 34 | 10 | 1 | 245 | 233 |

| $s$ | Passos binários | Mínimo | Pico escolhido | Expoentes produzidos em ordem |
|---:|---:|---:|---:|---|
| 63 | 10 | 8 | 4 | 2, 3, 4, 7, 14, 21, 42, 63 |
| 79 | 10 | 9 | 4 | 2, 3, 4, 7, 11, 18, 36, 43, 79 |
| 80 | 7 | 7 | 3 | 2, 4, 5, 10, 20, 40, 80 |
| 87 | 10 | 9 | 4 | 2, 3, 4, 7, 10, 20, 40, 47, 87 |

O salto de 79 para 80 cai de três passos para dois. Os totais contam apenas as multiplicações de séries necessárias à potência $U^s$ por cadeia. Uma multiplicação em grau alto custa mais produtos de coeficientes do que uma em grau baixo. A economia em passos não é um percentual de tempo do cálculo completo.

## Reprodução

Na pasta desta nota, execute `python3 -IBS otimas.py`. A saída CSV contém o expoente, o comprimento, o pico e os pares de operandos expressos pelos expoentes. Em $s=1$ a última coluna é vazia. A verificação é exaustiva no intervalo anunciado e não define um método prático de busca de cadeias mínimas para expoentes grandes.

SHA-256 da saída com quebras LF, `595713913e9423d9ff64c13408c1ab2a1499e1b352be9c9b54caaf5a2f4b9306`.
