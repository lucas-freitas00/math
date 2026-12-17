# Etapa 16 · Até onde chega uma economia local?

**A projeção da etapa 13 fica abaixo de 2× em multiplicações quando cobramos toda a geração e há pelo menos $K+1$ nós.** Provamos esse limite para qualquer tamanho nesse modelo. Em outra frente, provamos que uma única avaliação adicional desfaz uma ambiguidade de interpolação sob condições precisas. Continua em aberto se a geometria do artigo permite obter essa avaliação.

Seis agentes registraram três previsões cada e revisaram outras equipes. Das 18, **12 têm demonstração em texto, 3 têm a conclusão central em Lean, 1 se sustentou nas medições e 2 falharam**. Não obtivemos redução da complexidade global dos métodos estudados nem evidência de enfraquecimento da secp256k1 ou do Bitcoin.

[Protocolo](protocolo.md) · [18 previsões e pontos](placar.csv) · [Limite provado após a disputa](limite.md) · [Assinaturas BIP 340](bitcoin/README.md)

## O que muda no estudo

1. **Custo total.** A previsão de A5 de que 5% da geração comum bastariam para impedir um ganho de 10× falhou em 1 dos 66 casos. O limiar daquele conjunto foi 7,1462% com arredondamento. O [argumento geral](limite.md) prova que, na família inteira de contagens, cobrar $1/9$ da geração de cada rota exclui 10×. Uma fração menor perde essa garantia uniforme. O limite se aplica a produtos, sem converter operações em segundos.
2. **Informação perdida.** Imagine uma grade de medições com alguns pontos indisponíveis. Em [A6](a6/README.md), com $s$ pontos por eixo e soma dos graus igual a $s$, caracterizamos exatamente quando a máscara pode esconder um erro não nulo. Nesse caso qualquer um dos pontos retirados distingue as soluções. Conferimos por [enumeração em 27 pontos](contraste.py) as 29.524 classes não nulas de grau até dois sobre $\mathbb F_3$, identificando múltiplos escalares. Só 39 máscaras ocultaram um erro linear. Cada uma admitiu uma só classe de erro. O §15.1 de [Kiltz v1](https://hexagonmath.org/2612.03048v1) usa a desigualdade estrita. O resultado trata a fronteira adjacente.
3. **Cancelamentos.** Na trajetória regular de [A2](a2/prova.md), oito colunas dão 28 pares e ordem exata 16. Em uma trajetória ramificada, o ciclo de oito arestas exige ordem 8 embora os ramos sugiram 4. A ordem mede a potência necessária para eliminar denominadores na base escolhida. Uma queda de ordem local não quantifica tempo ou memória.
4. **Hipóteses do artigo.** [A3](a3/README.md) identifica quando uma normalização conserva uma soma formal. [A4](a4/README.md) mostra por que os testes de traço podem aceitar um ponto que não é raiz em anéis com divisores de zero. No §8.3 a raiz é uma hipótese. Nenhum desses controles contradiz a v1. Ainda faltam a identificação geométrica e a justificação global dos custos.

A parte de colisões parte da [normalização de Zhang](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L1-L48) e do [estudo de divisores com base em Stange](../etapa7/divisores.md). As frentes de interpolação e transporte continuam a [auditoria de Kiltz da etapa 15](../etapa15/README.md). Cada resultado vale no modelo que a equipe definiu.

## Competição e revisão

| Equipe e previsões | Resultado principal | Revisão recebida | Pontos |
|---|---|---|---:|
| [A1 · Identidades](a1/README.md) | A paridade determina quando a ordem pode cair parcialmente | [A2](a2/revisao.md) | 105 |
| [A2 · Colisões](a2/README.md) | Pesos negativos importaram em 4.272 dos 8.192 produtos mistos | [A1](a1/revisao.md) | 105 |
| [A3 · Transporte](a3/README.md) | Testar só a origem deixou passar 2.164 divergências | [A4](a4/revisao.md) | 105 |
| [A4 · Anéis](a4/README.md) | 1.562 não raízes passaram no teste de traço, nenhuma com derivada invertível | [A3](a3/revisao.md) | 105 |
| [A5 · Medições](a5/README.md) | Uma previsão sustentada e duas refutadas | [A6](a6/revisao.md) | 65 |
| [A6 · Interpolação](a6/README.md) | Três previsões provadas em Lean para toda dimensão positiva | [A5](a5/revisao.md) | **255** |

O [placar](placar.csv) identifica a afirmação exata que cada contraexemplo derruba. As extensões sem as hipóteses originais aparecem nessa coluna, separadas das previsões. Só contamos contraexemplos matemáticos para os 20 pontos. A5-R falhou pelo critério de tempo e recebeu os pontos de previsão e verificação. Em A4-R o Lean prova a conclusão sob recorrências justificadas no texto. Reservamos os 50 pontos para as três provas completas de A6. Não atribuímos pontos por novidade científica, nem por 10× ou 100× no ensaio completo. O placar é interno.

**Uma revisão alterou a interpretação.** A regra de A1 para constantes positivas racionais não se estende automaticamente a corpos finitos. Em um [grafo bipartido de nove arestas](a1/revisao.md), o coeficiente $-1818$ zera módulo 101. O seguinte coeficiente decisivo vale 63. A ordem cai de 8 para 7. O [segundo cálculo](cruzamentos.py) reduziu os fatores completos módulo $t^3$ e confirmou o exemplo. Os [registros](registros/cruzamentos.txt) também conferem o censo de planos em oito corpos e o primeiro grau de divergência do traço em 105.059 casos.

## Tempo e memória

O ensaio novo de A5 soma as respostas de uma **imagem sintética** sob várias funções cúbicas. É um controle para entender como uma escolha de referência muda um anúncio de ganho. Não executa o método de Zhang. Com 128 funções e duas threads, a primeira série sugeria 31,23× frente ao cálculo direto. A comparação prevista era com o mais rápido de quatro controles a cada rodada.

| Série de 150 processos | Mediana do ganho de tempo com 128 funções | Pares em 10× | Razão mediana dos picos residentes |
|---|---:|---:|---:|
| [Original, duas threads](a5/resumo.txt) | 8,7976× | 1/10 | 1,0000× |
| [Repetição, duas threads](registros/replica2.txt) | 9,0779× | 3/10 | 1,0000× |
| [Diagnóstico, nove threads](registros/resumo9.txt) | 0,9972× | 0/10 | 1,0222× |

Era preciso atingir a meta em 9 de 10 pares e na mediana. O diagnóstico com nove threads fica fora da pontuação. Os tempos são sensíveis à carga do sistema. Na [série histórica da etapa 13](a6/revisao.md), a maior razão entre os 100 pares cronometrados foi 1,22194×. Não combinamos os tempos das duas tarefas.

## Reprodução

Na pasta `laboratorio-j0`, rode `make etapa16`. Usamos Linux com procfs, Python 3.12, GCC 14.2 com OpenMP, Lean 4.30.0-rc2 com Std e ferramentas GNU. O [verificador](conferir.sh) confere os [resumos SHA-256 das previsões](registros/pre.sha256), repete os seis painéis, compara as dependências das provas, executa os controles independentes e recalcula o placar. Valida os arquivos das [três séries de tempos](registros/tempos.sha256) e as somas exatas. Uma nova cronometragem é opcional. Use [os comandos de A5](a5/README.md) ou `sh medir9.sh > nova.csv` nesta pasta.

O controle separado [`make etapa16-bitcoin`](bitcoin/README.md) gera 32 pares descartáveis por lote. A libsecp256k1 e a referência dos BIPs concordaram nas 128 decisões. O Bitcoin Core foi conferido estaticamente. Não há dados de carteiras no ensaio.

**Próxima pergunta.** Para os pontos que o artigo exclui da interpolação, em quais casos o valor da função continua definido sem escolher representantes arbitrários? A resposta decide se o teorema de uma amostra tem aplicação nesse contexto.
