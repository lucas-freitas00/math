# Etapa 11 · O que muda ao reorganizar a raiz do BIP 340

**Três das quatro cadeias selecionadas reduziram de 280 para 232 bytes o espaço de pilha estimado pelo GCC na função de raiz com `-O3`. A verificação pública completa não mostrou ganho de tempo consistente.** A redução de 48 bytes vale para essa função e essa compilação. A contagem de operações do corpo permanece igual.

[Enumeração](registros/cadeias.csv) · [Conformidade](registros/conformidade.txt) · [Tempos do painel](registros/resumo.txt) · [Resultados integrados](registros/integracao.txt) · [Compilações](registros/binarios.csv)

## Qual pergunta testamos

A [etapa 10](../etapa10/bitcoin.md) encontrou 268 maneiras de formar os blocos de uma potência pública com o mesmo número de operações. A nova hipótese era que descartar resultados intermediários mais cedo poderia melhorar o uso de memória e reduzir a duração da verificação. Escolhemos as quatro alternativas pelo modelo antes de cronometrar.

O [Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/pubkey.cpp#L236-L242) converte uma chave pública de 32 bytes em ponto e verifica a assinatura Schnorr. A [rotina da biblioteca](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/field_impl.h#L37-L136) calcula uma raiz para reconstruir o ponto. Conferimos que esse arquivo também aparece, byte a byte, na [cópia usada pelo Core](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/secp256k1/src/field_impl.h). O termo **completa** aqui cobre somente as duas chamadas da biblioteca. Os [testes de script Taproot do nó](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/bench/verify_script.cpp) ficam fora do escopo.

## Como desempatar 268 cadeias

Para $p=2^{256}-2^{32}-977$, o expoente é $(p+1)/4$. Cada bloco $R_i=c^{2^i-1}$ pode ser estendido por $d$ posições usando $R_{i+d}=R_i^{2^d}R_d$. A igualdade no limite de 222 quadraturas da etapa 10 exige que cada passo parta do maior bloco atual. O [enumerador](cadeias.py) usa essa propriedade e testa o expoente final com inteiros exatos nas 268 cadeias. Todas exigem 253 quadraturas e 13 multiplicações gerais, incluindo a montagem final. A comprovação da raiz acrescenta uma quadratura.

Em cada junção, contamos um acumulador e cada bloco já construído que será lido nessa junção ou depois. Guardamos $R_1$ para a comparação final e $R_2,R_{22}$ para a montagem assim que ficam disponíveis. Um acumulador pode ocupar o espaço de um bloco descartado. O modelo vale para execução sequencial sem recomputação. Ele ignora os temporários internos das multiplicações e a alocação feita pelo compilador.

* **Pico** é o maior número de valores simultâneos nas 11 junções. O mínimo foi seis em 202 cadeias. As 66 restantes, incluindo a oficial, chegaram a sete.
* **Soma ponderada** é a soma da ocupação de cada junção multiplicada pelo seu número de operações, $d+1$. As quatro primeiras empataram com 1.193, contra 1.412 da oficial. A montagem final é comum a todas e fica fora dessa soma.

| Cadeia | Comprimentos dos blocos | Pico | Pilha de `fe_sqrt` na biblioteca, `-O3` |
|---|---|---:|---:|
| Oficial | 1 2 3 6 9 11 22 44 88 176 220 223 | 7 | 280 B |
| alt1 | 1 2 3 5 8 11 22 44 88 110 113 223 | 6 | 232 B |
| alt2 | 1 2 3 6 8 11 22 44 88 110 113 223 | 6 | 232 B |
| alt3 | 1 2 3 6 9 11 22 44 88 110 113 223 | 6 | 232 B |
| alt4 | 1 2 4 8 10 20 22 44 45 89 134 223 | 6 | 264 B |

A alt4 ilustra o limite do modelo. Mesmo pico e mesma soma admitem ocupações de pilha diferentes. Usamos `-fstack-usage` para a estimativa estática por função. Com `-O2` o GCC não emitiu uma entrada separada para a raiz na compilação integrada. A coluna vazia em [binarios.csv](registros/binarios.csv) registra esse caso.

## Validação e controles

1. Os [19 vetores oficiais](https://github.com/bitcoin/bips/blob/42591988324a9222a7e2cc2138132e01eabecee8/bip-0340/test-vectors.csv) coincidem, após normalizar fins de linha, com o [CSV da etapa 8](../etapa8/bip0340.csv). O gerador seleciona somente os campos públicos necessários. Os 12 executáveis integrados acertaram os 19 resultados antes de cada medição. Dezessete linhas produziram pontos, nove assinaturas foram aceitas e dez rejeitadas.
2. [Sete rotinas](campo.c) coincidiram com a potência modular do Python e o teste de existência de raiz em **277 casos** por rotina. São 18 linhas com abscissa no corpo, incluindo repetições, três fronteiras ($0,1,p-1$) e 256 resíduos determinísticos gerados por SHA-256. O painel passou também com `VERIFY`, AddressSanitizer e UndefinedBehaviorSanitizer.
3. O [painel isolado](painel.c) mede as rotinas lado a lado. Com `-O3`, a própria cadeia oficial reemitida pelo gerador já era 9,30% mais rápida que a original na primeira execução. O código gerado usa outra função, sem os mesmos qualificadores de ponteiro. O resultado não permite atribuir essa diferença à ordem das operações.
4. A [comparação integrada](integrar.py) mantém assinatura, qualificadores, verificações e montagem final. Troca só a declaração de temporários e a formação dos blocos em cópias temporárias do código. O controle reemite a cadeia oficial. Exigimos o mesmo SHA-256 da seção `.text` para controle e original em cada compilação. Isso permite observar a variação de tempo mesmo com as mesmas instruções.

## Medições na primeira execução

Usamos uma CPU lógica por ensaio no [ambiente registrado](registros/ambiente.txt). O [teste interno](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/bench_internal.c) mediu **10,4 ns** por quadratura, **11,2 ns** por multiplicação e **2,79 µs** no laço de raiz, que inclui uma cópia e uma soma. O [teste Schnorr da biblioteca](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/modules/schnorrsig/bench_impl.h) inclui a conversão da chave e mediu **26,2 µs**. São medianas de sete médias, cada uma com dez repetições. As entradas desses testes são próprias da biblioteca. [Medições originais](registros/oficiais.csv).

Nos nossos painéis, os vetores válidos de índices 0 a 4 cobrem cinco chaves distintas e mensagens de 32 bytes. Cada amostra de tempo usa 6.000 chamadas para raiz ou conversão e 2.000 para verificação com ponto pronto ou completa. A ordem dos métodos muda a cada rodada e se inverte na segunda metade. As duas séries foram executadas em ordem `O3-A, O2-A, O2-B, O3-B`.

* O [painel isolado](registros/tempos.csv) tem 40 rodadas por método e configuração. A raiz oficial consumiu 42,65% menos tempo que a referência binária com `-O3` e 48,95% menos com `-O2`. Essa comparação quantifica uma otimização que a biblioteca já utiliza.
* No [painel integrado](registros/api.csv), com 24 rodadas por método e configuração, a conversão oficial levou **2,77 µs** e a verificação completa **24,10 µs** com `-O3`. Com `-O2` foram **2,85 µs** e **24,96 µs**. A razão entre as medianas é de aproximadamente 11,5% nos dois casos. Essa razão compara medições separadas.

A tabela apresenta a mediana de $100(1-t_{\rm variante}/t_{\rm oficial})$ dentro da mesma rodada. Valores positivos indicam economia. Entre colchetes aparecem os quartis de 25% e 75% das diferenças pareadas. São medidas de dispersão, sem interpretação de intervalo de confiança.

| Método | Conversão `-O3` | Conversão `-O2` | Completa `-O3` | Completa `-O2` |
|---|---:|---:|---:|---:|
| Controle idêntico | −0,45% | +0,28% | +0,03% [−1,25, +2,77] | +0,21% [−1,26, +1,59] |
| alt1 | −2,65% | +1,55% | −0,28% [−1,33, +1,12] | +1,11% [−1,51, +2,12] |
| alt2 | −1,96% | +1,45% | −1,16% [−2,56, +1,22] | +1,24% [−0,69, +2,21] |
| alt3 | −1,98% | +1,04% | −1,26% [−3,27, +0,75] | +0,97% [−0,19, +1,93] |
| alt4 | −1,30% | +1,20% | +0,39% [−1,25, +1,78] | +1,53% [−0,03, +2,23] |

## Réplica e interpretação

Recompilamos e repetimos o ensaio na CPU lógica 5 da mesma máquina, depois da CPU 2. Os 12 hashes de instruções do painel integrado se repetiram. O [painel isolado](registros/replica/resumo.txt) agora deu **−1,87%** para o controle da raiz com `-O3`, contra +9,30% anteriormente. Esse contraste reforça a importância do controle com instruções idênticas.

| Economia na verificação completa | CPU 2 `-O3` | CPU 5 `-O3` | CPU 2 `-O2` | CPU 5 `-O2` |
|---|---:|---:|---:|---:|
| Controle idêntico | +0,03% | −0,77% | +0,21% | +0,10% |
| alt1 | −0,28% | −0,72% | +1,11% | +0,13% |
| alt2 | −1,16% | −0,57% | +1,24% | +0,50% |
| alt3 | −1,26% | −0,93% | +0,97% | −0,31% |
| alt4 | +0,39% | −0,76% | +1,53% | −6,35% |

Na [réplica integrada](registros/replica/integracao.txt), a alt4 com `-O2` também perdeu 7,05% no teste com o ponto já pronto. Esse teste omite a conversão que usa a raiz. Portanto, atribuir os 6,35% exclusivamente à cadeia seria incorreto. O ensaio não isola a origem dessa variação.

**Conclusão.** Nas duas execuções, a conversão isolada foi mais rápida nas quatro alternativas com `-O2` e mais lenta com `-O3`. Nenhuma teve economia mediana positiva nas quatro comparações de verificação completa. Manteríamos a cadeia atual. As medições se limitam a uma máquina, um compilador e cinco entradas no laço cronometrado. A redução de pilha merece uma avaliação separada em plataformas com memória restrita.

Essa potência fixa já parte de uma abscissa pública. A etapa não fornece evidência de redução da dificuldade do logaritmo discreto, de mudança no limite de complexidade de Zhang ou de risco novo para a secp256k1. A economia de produtos nas séries formais da [etapa anterior](../etapa10/README.md) se refere a outro cálculo.

## Reprodução

No diretório `laboratorio-j0`, `make etapa11` usa apenas Python 3.12 e as ferramentas usuais de compilação do projeto para reenumerar as cadeias, conferir as tabelas e recalcular ambos os resumos. Esse alvo não cronometra código novo.

Para compilar e medir em Linux x86-64, usamos Bash, GNU Make, GCC 14.2, Git, binutils, Python 3.12 e util-linux. Uma cópia dos arquivos da revisão abaixo basta. A coleta original usou os arquivos necessários, sem clonar os históricos dos três projetos. O [manifesto](fontes.tsv) verifica 69 arquivos de entrada e as duas tabelas regeneradas pelos programas oficiais. As cópias temporárias são descartadas.

```sh
make etapa11
git clone https://github.com/bitcoin-core/secp256k1.git .build/etapa11/lib
git -C .build/etapa11/lib checkout --detach 813a75ea98aa5fde3956951114bdab0000e7d66d
make etapa11-sanitizar SECP256K1=.build/etapa11/lib
make etapa11-medir SECP256K1=.build/etapa11/lib CPU=2
make etapa11-medir SECP256K1=.build/etapa11/lib CPU=5 MED11=.build/etapa11/replica
```

O parâmetro `CPU` é opcional. Escolha um processador lógico disponível ou omita o parâmetro para deixar a escolha ao sistema. As novas saídas ficam em `.build/etapa11/medicoes` e `.build/etapa11/replica`. A verificação de identidade da seção `.text` é feita dentro de cada compilação. Tempos e tamanhos de pilha dependem da plataforma.

[Script de execução](executar.sh) · [Auditoria do painel](resumo.py) · [Auditoria da integração](api.py) · [Registros da réplica](registros/replica/)
