# Oitava rodada · Quando o cancelamento realmente economiza trabalho?

**16 de dezembro de 2026** · [Modelo exato](modelo.md) · [Censo](frequencia.md) · [Análise de Zhang](escalas.md) · [BIP 340](bip340.md) · [Dados](registros/) · [Etapa anterior](../etapa7/README.md)

**O cancelamento poupou cerca de um quarto do tempo na maior expressão.** Na reconstrução de $(UW^2)^{32}$ com uma thread, a economia mediana foi de **26,0%** na primeira série e **24,6%** na segunda. A fórmula reduzida fez 29,0% menos multiplicações de campo e usou 10,6% menos memória para as séries. Se a precisão permanece fixa, essa mesma fórmula faz **10,5% mais** multiplicações.

O ganho depende da liberdade para calcular menos coeficientes. Para $r=32$, o cálculo original exige o grau 320. A versão simplificada só precisa do grau 256 e continua vantajosa em número de produtos até o grau **304**. A partir de 305, o trabalho adicional da fórmula supera a economia.

O experimento mede uma operação algébrica isolada em 28 curvas sintéticas de 12 a 30 bits. Não medimos o algoritmo de Zhang de ponta a ponta. Os resultados não reduzem a taxa assintótica publicada, não estabelecem uma vulnerabilidade da secp256k1 e não fornecem uma previsão de tempo para descobrir uma chave privada. As deduções desta rodada aguardam revisão externa.

## 1. Qual é a comparação relevante?

A [sétima rodada](../etapa7/potencias.md) demonstrou $UB^2=\delta^2P_2$ e $W=B/\delta$. Para reconstruir o polinômio projetado, comparamos quatro maneiras de avaliar a mesma expressão. A referência `delta` conserva só o denominador que aparece em $W$. A referência `D` inclui fatores adicionais de três colunas e serve para medir o custo dessa escolha. O [modelo](modelo.md) detalha a interpolação e cada multiplicação contada.

| Método para $r=32$ | Corte | Produtos por trio | Pico de séries por trio | Tempo por trio, 1 thread |
|---|---:|---:|---:|---:|
| Denominador amplo `D` | 1.216 | 58.116.054,75 | 126.744 B | 20.785,73 µs |
| Referência `delta` | 320 | 4.002.970,75 | 33.560 B | 1.618,90 µs |
| Reduzida `P2` | 256 | 2.843.075,50 | 29.988 B | 1.197,42 µs |
| Reduzida com corte fixo `P2_controle` | 320 | 4.424.099,50 | 37.412 B | 1.803,65 µs |

Os valores resumem a série principal. Para os produtos, calculamos a média por trio em cada largura e depois a mediana das sete larguras. As inversões explicam as frações nas médias. Para o tempo, usamos a mediana das sete rodadas em cada largura e depois a mediana entre larguras. Para comparar métodos, dividimos os resultados **dentro de cada largura** antes de tomar a mediana. Portanto, o percentual pode diferir do quociente entre números desta tabela.

![Economia de multiplicações e de tempo por potência com uma thread, tomando delta como referência](graficos/ganhos.svg)

A comparação de `D` com `P2` daria um fator de 17,53 no tempo em $r=32$. Ela mistura a eliminação de fatores desnecessários com o cancelamento propriamente dito. Frente a `delta`, o fator mediano foi **1,35**. Com $K=320$ fixo, o tempo aumentou 12,2%. Esses números são do mesmo ensaio local.

## 2. Escala e repetibilidade

O [painel](curvas.md) contém 224 trios em curvas de ordem prima $y^2=x^3+7$. Variamos tanto a largura de $p$ como a potência $r$ do produto. Esses dois parâmetros têm funções distintas. O primeiro muda a aritmética do campo. O segundo determina o número de coeficientes nesta família. Todos os resíduos cabem em inteiros de 32 bits.

| $r$ | `delta` em µs | `P2` em µs | Economia de tempo | Segunda série | Economia de produtos |
|---:|---:|---:|---:|---:|---:|
| 1 | 6,73 | 7,17 | −5,3% | −4,7% | 10,0% |
| 2 | 12,27 | 11,91 | 4,2% | 8,3% | 17,7% |
| 4 | 32,39 | 28,77 | 11,0% | 12,6% | 22,9% |
| 8 | 112,34 | 87,58 | 21,6% | 17,9% | 25,9% |
| 16 | 421,39 | 322,81 | 23,2% | 21,5% | 27,8% |
| 32 | 1.618,90 | 1.197,42 | 26,0% | 24,6% | 29,0% |

As duas séries usaram uma thread nesta tabela. Um valor negativo indica aumento do tempo. Em $r=1$, o custo fixo e o trabalho fora dos produtos importam o suficiente para inverter a classificação. Para $r=32$, em todas as sete larguras, `P2` foi mais rápida que `delta` nas duas séries. Na primeira, `P2` variou entre 1,184 e 1,208 ms ao passar pelas sete larguras. Variar $r$ teve um efeito muito maior do que mudar de campo dentro desta aritmética de uma palavra.

**Com nove threads**, em $r=32$, a vazão de `P2` aumentou 6,23 vezes na primeira execução e 4,82 na segunda em relação à respectiva série com uma thread. Na primeira, a razão de tempos `delta/P2` variou de 0,93 a 2,03 entre larguras. Em uma delas `P2` foi mais lenta. Adotamos a série com uma thread como referência por sua menor dispersão. Não houve controle de frequência ou afinidade de CPU.

[Comparação das duas séries](registros/comparacao.csv) · [Quartis por largura](registros/resumo.csv) · [Segunda série](registros/replica/resumo.csv) · [Operações exatas](registros/operacoes.csv)

## 3. Resultados matemáticos

- **Limiar de precisão.** A [fórmula de contagem](modelo.md) reproduziu os 168 totais de produtos e previu o último corte vantajoso nas seis potências. O C++ conferiu os dois graus vizinhos nos 224 trios. O [Lean](Limiar.lean) provou as desigualdades a partir do modelo. A prova não inclui a semântica do C++.
- **Custo local.** Uma [convolução densa](custo-lean.md) custa $(K+1)(K+2)/2$ produtos. Para $K=gr$ e $r$ potência de dois, a extensão da contagem do ensaio cresce como $4g^2 r^2\log_2 r+O(r^2)$ com $p$ fixo. Os dois métodos principais mantêm a mesma ordem de crescimento.
- **Graus exatos.** Os graus $8r$, $10r$ e $38r$ são atingidos juntos se e somente se os três declives da interpolação são distintos e não nulos. O painel satisfaz esse critério por construção. [Contamos também as exceções](lider.md) sem esse filtro nas 12 curvas menores.
- **Cancelamento adicional.** Em 87.613.059.032 projeções elegíveis, a ordem do polo caiu 1.788 vezes em $UW^3$ e 896 em $UW^4$. O [censo algébrico](frequencia.md) conta raízes, com conferência direta de 3.545.880 abscissas nas curvas menores. A frequência é $O(1/p)$ para a seleção uniforme estudada. A queda após projetar depende dos pontos escolhidos e não estende a identidade universal.
- **Cota de Zhang.** Para o índice inteiro $n$ do preprint, [simplificamos exatamente](auditoria.md) o parâmetro $g$ para $\lceil\sqrt{\log_2(n)/12}\rceil$. Aqui a letra $g$ segue a convenção do artigo. Na [análise do fator explícito](escalas.md), o resíduo de segunda ordem normalizado tem $[0,6]$ como conjunto de limites subsequenciais. A taxa dominante $\sqrt{12}$ permanece. O fator omitido $2^{O(\sqrt n)}$ e os custos das demais etapas impedem inferir segundos dessa expressão.

![Limiar medido de produtos no maior caso](graficos/limiar.svg)

## 4. Alcance para o Bitcoin

A coincidência da equação das curvas permite estudar identidades algébricas. O tamanho do campo, a precisão exigida por outras expressões e o custo de formar e resolver o problema completo são questões separadas. O [preprint de Zhang](https://hexagonmath.org/2612.02490v1) e a [nota da versão](https://github.com/kzoacn/math/releases) distinguem a taxa assintótica de uma previsão prática e delimitam o que foi verificado formalmente.

Em um ensaio separado na secp256k1, os **19 vetores públicos do BIP 340** deram o resultado esperado. Nove assinaturas foram aceitas e dez rejeitadas. Nos oito casos com entradas completas, a geração reproduziu a chave pública e a assinatura byte a byte. Os segredos desses exemplos já constam dos vetores oficiais. [Especificação, origem e limites do teste](bip340.md) · [Saída](registros/bip340.txt).

O próximo experimento informativo seria medir, em modelos pequenos, **a precisão exigida por expressões que compartilham a mesma interpolação**. Mesmo com o cancelamento válido, uma exigência de grau 305 em outra parcela eliminaria a economia de produtos neste exemplo de $r=32$.

## 5. Reprodução e auditoria

Na pasta `laboratorio-j0`, os alvos abaixo executam somente a oitava rodada. Usam o compilador C++20 com OpenMP, a biblioteca padrão de Python e o Lean indicado em [lean-toolchain](../lean/lean-toolchain).

~~~sh
make -j2 etapa8 OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0 make etapa8-sanitizar OMP_NUM_THREADS=9
make etapa8-medir
~~~

O primeiro alvo regenera os dados determinísticos, executa as provas e recalcula os resumos e os dois gráficos com os tempos publicados. O segundo compara os três resultados C++ sob AddressSanitizer e UndefinedBehaviorSanitizer, com detecção de vazamentos desligada neste ambiente. O terceiro cria medições novas em `.build/etapa8/medicoes/`. Evite concorrência com outros trabalhos durante a medição.

### Ambiente e protocolo

- Linux x86-64, AMD EPYC 9V45, nove CPUs lógicas disponíveis. GCC 14.2.0 com `-O3 -std=c++20 -fopenmp`, Python 3.12.16 e Lean 4.30.0-rc2. A aritmética densa acumula no máximo 1.217 produtos de dois resíduos de até 30 bits em 128 bits antes da redução.
- Cada série contém uma execução com uma thread e outra com nove, em sequência. A primeira série precedeu a inclusão da opção `--limiares`. A segunda usou o executável recompilado com essa opção disponível. A função cronometrada é a mesma.
- Por execução há um aquecimento descartado e sete rodadas de 168 combinações, com ordem embaralhada por `mt19937` e semente 827663. Cada bloco contém 32 trios com distribuição estática e $\max(1,\lfloor256/K\rfloor)$ repetições internas por trio. São 269.696 avaliações cronometradas por execução. Os lotes curtos amortizam o custo de agendamento de forma diferente conforme $K$.
- O relógio monotônico inclui a alocação das séries, instrumentação, avaliação e distribuição de trabalho. Exclui a leitura, a conferência direta e a gravação. Dividimos os nanossegundos do bloco pelo número de avaliações. Em paralelo essa grandeza mede o inverso da vazão, sem representar a latência de um trio isolado. Os quartis são inclusivos. As duas séries na mesma máquina medem repetibilidade local.
- `pico_bytes` é o máximo simultâneo de bytes solicitados ao alocador de coeficientes em uma avaliação. Não inclui a pilha, outros objetos ou o custo do alocador. O RSS máximo do processo inteiro foi de 2.072 KiB com uma thread nas duas séries e de 3.096 e 3.092 KiB com nove, respectivamente. Esse RSS agrega todos os métodos.

### Controles

O C++ verifica os valores finais diretamente e os graus de cada uma das 5.376 avaliações da grade sem repetições. O [verificador](resumir.py) confere os selos dos valores finais, dos líderes e das duas versões de `P2`, além de todas as entradas cronometradas. Para $r=1,2$, uma [redução polinomial independente](lider.py) também confere os selos de todos os coeficientes. Os selos usam acumulação em base 1.000.003 módulo $2^{64}$, sujeitos a colisões. As [14 declarações verificadas em Lean](registros/lean.txt) identificam os axiomas usados.

Dados brutos da [primeira série com uma thread](registros/tempos1.csv) e [com nove](registros/tempos9.csv), da [segunda com uma](registros/replica/tempos1.csv) e [com nove](registros/replica/tempos9.csv). Os arquivos `rss1.txt` e `rss9.txt` ficam nos respectivos diretórios.
