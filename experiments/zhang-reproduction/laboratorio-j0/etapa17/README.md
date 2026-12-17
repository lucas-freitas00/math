# Etapa 17 · Precisamos mesmo do ponto excluído?

**Para a interpolação do §15.1 de Kiltz v1, não.** A etapa 16 mostrou que uma amostra resolve a ambiguidade em certas grades. Agora encontramos duas condições que impedem essa ambiguidade já na origem. A máscara de exclusão pode conservar dois fatores de coordenadas independentes ou o determinante de uma matriz de entradas livres. Cada condição basta no caso limite, com os graus totais definidos abaixo.

Isso não determina automaticamente o valor de uma fração onde seu denominador zera. Nem demonstra um ganho global de tempo ou memória. A rodada não produziu evidência de enfraquecimento da secp256k1 ou do Bitcoin.

[18 previsões de seis agentes](hipoteses.md) · [Provas sobre a grade](grade.md) · [Leitura da v1](pontos.md) · [Geometria e traços](geometria.md) · [Resultados](registros/ensaio.txt)

## A diferença para a rodada anterior

Seja $F$ uma diferença de grau total até $d$, e $\Delta$ o polinômio de grau total até $e$ que zera nas exclusões. A grade tem $s$ valores distintos em cada eixo. Usamos $s$ para o lado da grade, e não para o número de marcas da v1.

- A [etapa 16](../etapa16/a6/README.md) caracterizou a perda de informação em $s=d+e$ para máscaras arbitrárias. Quando ela ocorre, uma avaliação excluída basta para restaurar a unicidade.
- O [artigo de Kiltz](https://hexagonmath.org/2612.03048v1) pede $s>d+e$. O [fonte](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex), linhas 1363–1367 e 1724–1731, também fornece fatores adicionais. Ao formar a máscara final com $d_1d_2$ explícito, cada monômio de $F\Delta$ contém duas variáveis diferentes. Mesmo em $s=d+e$ nenhuma delas pode chegar sozinha ao expoente $s$. Assim, os valores restantes já determinam $F$.
- A prova independente pelo determinante dá um resultado mais geral. Um polinômio de grau total até $s-1$ que zera em todas as matrizes invertíveis de ordem $b\ge2$ com entradas em $S$ é o polinômio zero. É essencial testar as entradas livres. A [nota](grade.md) inclui a demonstração e um contraexemplo quando elas são vinculadas.

A conclusão vale com os graus da máscara **efetivamente usada** após eliminar as potências negativas de Laurent. É uma afirmação sobre unicidade. O trabalho para obter os valores, a disponibilidade das séries e o custo global continuam em aberto.

## E se dois pontos se juntarem?

Para uma solução inicial isolada das quatro equações regulares de uma carta, demonstramos que o traço de um germe regular preserva a multiplicidade local. Na [família de teste](geometria.md), quando duas raízes se juntam aparecem 12 pontos distintos de multiplicidade dois. A soma sem repetição vale 45, enquanto o traço correto vale 90.

Em 300 fibras sintéticas, as 7.200 comparações entre matrizes e permutações com repetição concordaram. Ignorar multiplicidades mudou pelo menos uma resposta em 237 fibras. A amostra inclui corpos de características dois e três e não estima frequências no artigo. A identificação com o §12 é local, nas hipóteses do [lema](geometria.md). A regularidade de todos os fatores do §13 não foi provada.

## Reprodução

Na pasta `laboratorio-j0`, com Node.js e GNU Make disponíveis, use `make etapa17`. O alvo executa [conferir.cjs](conferir.cjs) sem pacotes externos e compara a saída completa com [ensaio.txt](registros/ensaio.txt). Para ver as contagens diretamente, use `node etapa17/conferir.cjs`.

| Painel | Cobertura |
|---|---|
| Dois fatores | 4.887.126 classes somadas em seis configurações, incluindo controles além da fronteira |
| Determinante | 1.683 classes afins em três grades e dez testes de posto completo de ordens 2 a 4 |
| Geometria | 300 quárticas cindidas e 101 especializações de uma família deformada |
| Regularidade | 15.624 arcos reais de grau até três e um arco complexo que revela um polo |

A execução desta rodada usou JavaScript no V8 com aritmética inteira exata nos intervalos do ensaio. O servidor do laboratório estava indisponível. O corpo do programa e a comparação integral foram executados no V8. A invocação pelo Make e pelo Node.js não foi executada nesse servidor. As provas novas são demonstrações em texto, sem certificado Lean. Não reivindicamos prioridade científica.

**Próxima questão.** Separar os fatores das seções 13 e 14 que permanecem regulares quando os pontos se juntam daqueles que precisam de uma hipótese adicional de invertibilidade. Um traço regular pode esconder polos individuais.
