# Quando uma janela cobra trabalho e quanto custa percorrer a fita?

16 de dezembro de 2026 · [Etapa 5](../etapa5/custos.md) · [Experimento local](custos.py) · [Revisão analisada](https://github.com/oscardssmith/math/tree/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram)

**A multiplicidade zero da etapa 5 era uma possibilidade algébrica. Podemos excluí-la dentro de cada árvore de `executeWork`.** Em separado, provamos que duas ordens de leitura dos mesmos dados podem exigir quantidades de deslocamentos de ordens de grandeza diferentes. A segunda prova vale para trajetórias prescritas em uma fita. Não medimos o desempenho do programa externo.

## Critério exato na revisão de Oscar Smith

Em qualquer chamada bem tipada de [`sharedWindowWork`][shared], com $\ell$ primo,

$$
\mathrm{sharedWindowWork}>0
\iff (\mathrm{lo}<\mathrm{hi})\ \land\ (\forall i,\ b(i)\ne0).
$$

Se uma das condições falha, a definição devolve zero. Quando ambas valem, a soma é $(\ell-1)\,G\,E$, em que $G$ conta as frequências de `z` e $E$ é o valor de [`Window.executeWork`][work] para as dimensões e o pedido fixados. A igualdade decorre de `setupWork` ignorar os valores das três estruturas recebidas. As dimensões e o pedido independem dos dois índices da soma. Assim, mudar os coeficientes de $b$ entre valores não nulos preserva essa parcela, mantendo os demais parâmetros fixos.

**Por que os três fatores são positivos?** Temos $\ell\ge2$. [Cada eixo][axis] tem largura positiva e período $8\max(h,1)$ vezes a largura para $h$ eixos. [O produto dos períodos][frequency] é $G$, inclusive $G=1$ no produto vazio. Para $E$, sejam $d$ a dimensão da janela, $m=2d$, $e$ o expoente local e $r=2\lceil\log_2(e+1)\rceil$.

1. [`Choices`][choices] tem cardinalidade $\prod_i(1+2J_i)$, positiva. Ambos os intervalos de somatório incluem zero. As funções booleanas dão $2^d$ escolhas.
2. [`foldBranches` e `foldTrees`][fold] começam com $2^m$ [máscaras][masks]. Em cada um dos $r$ níveis, há $3^m$ pares $J\subseteq I$ por haver três estados por coordenada. Na base, [`leaves`][leaves] admite todos os vetores de $\{0,1\}^m$, pois a soma de quadrados é no máximo $m$ e o orçamento é $m(2^{e'})^2\ge m$ para o expoente terminal $e'$. Isso dá pelo menos $2^d\,4^m\,3^{mr}$ parcelas completas em $E$, mesmo descartando outros fatores positivos.
3. Nessas parcelas a multiplicidade interna $F$ difere conceitualmente de $G$. Por [`responses_eq`][responses], $F$ é a mesma em todas as árvores com os parâmetros fixados. Sua fórmula contém $(8k)^k$ com $k=\mathrm{count}(r)+1\ge1$, multiplicado apenas por naturais positivos. Logo $F\ge8$.
4. [`load`][load] inclui $2^{e+33}$, $F$ e pelo menos mais uma unidade. A [primeira parcela da tarifa][tariff] implica, para a carga $u$,

$$
 F\,\mathrm{tariff}(u)
 \ge 2^{16}F\,(2^{e+33}+F+3)^{12}
 > 2^{16}F^{13}.
$$

Isso fecha a recíproca. O piso por árvore depende de como o autor escolheu precificar a carga. Por exemplo, o fator $2^{16}$ e a potência 12 vêm da tarifa. A prova não estabelece que se precisem executar tantas instruções. Também não identifica quais entradas do programa inteiro chegam à janela. Analisamos as definições estaticamente e fizemos a dedução no papel, sem compilar o projeto externo.

## Extremos de deslocamento em fita única

Fixe $n\ge1$ palavras contíguas de $b\ge1$ bits cada, um bit por célula. Uma cabeça parte da célula 0 e volta a 0 ao fim. Cada palavra é requisitada uma vez, começando pela palavra 0. O pedido exige visitar as células originais da palavra da esquerda para a direita. Entre visitas exigidas percorremos a distância mínima. Contamos apenas os deslocamentos de uma célula, sem cobrar operações de controle. A ordem é fornecida de antemão.

Para separar a quantidade de informação do percurso, tome a paridade de todos os bits. Qualquer cálculo determinístico exato sobre bits arbitrários precisa consultar os $nb$ bits originais. Se um ficasse sem consulta, invertê-lo manteria a execução e mudaria a resposta correta. A paridade permite leitura sequencial. A restrição de ordem é uma condição adicional do experimento.

| Ordem física, exemplo com oito palavras | Pedidos | Bits consultados | Deslocamentos para $n$ palavras |
| --- | ---: | ---: | ---: |
| Crescente, `0 1 2 3 4 5 6 7` | $n$ | $nb$ | $2(nb-1)$ |
| Extremos alternados, `0 7 1 6 2 5 3 4` | $n$ | $nb$ | $b\lfloor n^2/2\rfloor+(b-1)(n+(n\bmod 2))$ |

**Esses são o mínimo e o máximo entre as ordens permitidas.** O mínimo decorre de visitar a última célula e voltar. Para o máximo, suponha $n\ge2$ e feche a permutação voltando ao bloco 0. Sejam $D$ o número de descidas de índice e $S$ a soma dos tamanhos das descidas em blocos. Como só se anda para trás nas descidas, cada descida de tamanho $s$ custa $bs+b-1$ passos para trás. No percurso fechado as distâncias totais para frente e para trás coincidem. Logo

$$
 M=2bS+2(b-1)D\le 2bD(n-D)+2(b-1)D.
$$

De fato, os $D$ pontos de partida são distintos, assim como os $D$ destinos. A diferença das somas é máxima ao subtrair os $D$ menores índices dos $D$ maiores. A quadrática à direita atinge seu máximo inteiro em $D=\lceil n/2\rceil$, pois o vértice é $n/2+(b-1)/(2b)$. A ordem alternada realiza exatamente essas descidas dos maiores índices para os menores. Para $n=1$ há um único percurso de $2(b-1)$ passos. Isso prova as fórmulas da tabela.

## Reprodução e controles

Execute `python3 -ISB custos.py` neste diretório com Python 3.10 ou posterior. O programa soma distâncias entre células, sem usar as fórmulas para gerar os deslocamentos. Conferimos 23.656 percursos por enumeração de todas as permutações iniciadas em 0 para $1\le n\le8$ e $b\in\{1,2,4,8\}$. Conferimos ainda 2.048 inversões de um bit em vetores de oito bits e os pares de máscaras para $0\le m\le6$.

| Palavras | Bits por palavra | Bits consultados | Crescente | Alternada | Alternada com dados já reordenados |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 8 | 16 | 30 | 30 | 30 |
| 3 | 1 | 3 | 4 | 4 | 4 |
| 5 | 4 | 20 | 38 | 66 | 38 |
| 8 | 8 | 64 | 126 | 312 | 126 |
| 64 | 8 | 512 | 1.022 | 16.832 | 1.022 |
| 256 | 8 | 2.048 | 4.094 | 263.936 | 4.094 |
| 1.024 | 8 | 8.192 | 16.382 | 4.201.472 | 16.382 |

As duas primeiras linhas controlam casos de empate. Na última coluna mantemos os pedidos lógicos alternados e entregamos os blocos já dispostos nessa ordem física. O excesso desaparece. O custo de preparar essa disposição ficou fora da conta.

Com a disposição fixa, a razão entre máximo e mínimo cresce como $n/4$. Uma contagem de pedidos e tamanhos sozinha não determina o custo de uma ordem específica. Para transportar uma taxa assintótica à fita seria preciso justificar o percurso ou uma reorganização equivalente, incluindo seu custo. O experimento não mostra que o programa discutido exija a ordem cara, nem que se possa baratear sua tarifa preservando a prova.

[shared]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsWorkNode.lean#L9-L41
[work]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsWork.lean#L8-L14
[axis]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperFrequency.lean#L13-L24
[frequency]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperFrequency.lean#L101-L102
[choices]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/formal/ECIdentity/HalfGrid.lean#L2205-L2211
[fold]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperWindowExecutable.lean#L52-L79
[masks]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperBranches.lean#L17-L22
[leaves]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperWindowExecutable.lean#L21-L27
[responses]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperWindowExecutableCount.lean#L10-L35
[load]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsTariff.lean#L65-L68
[tariff]: https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsTariff.lean#L23-L31
