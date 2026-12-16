# Nona rodada · Duas expressões podem compartilhar a interpolação sem pagar pelo maior grau?

**16 de dezembro de 2026** · [Derivação](matematica.md) · [Escala relativa](escala.md) · [Código](compartilhar.cpp) · [Lean](Compartilhar.lean) · [Dados](registros/) · [Rodada anterior](../etapa8/README.md)

**Sim, nesta família.** As colunas da interpolação podem ser preparadas até o maior grau e cada saída pode usar só os coeficientes de que precisa. No caso $r=32$, a primeira saída para no grau 256 mesmo quando a segunda exige grau 352. Conferimos a igualdade dos polinômios inteiros.

O melhor resultado em número de multiplicações combinou cortes próprios e a divisão por uma série linear. Em $r=32$ e $f=320$, essa combinação economizou **12,47% dos produtos** frente à referência com cortes próprios. O tempo por trio caiu **13,4% e 9,5%** em duas séries com uma thread. Comparada à execução separada da mesma fórmula, a versão compartilhada ganhou tempo, mas precisou de **23,3% mais memória** para as séries nesse caso.

Este laboratório estuda polinômios sobre 28 curvas sintéticas de 12 a 30 bits. Os resultados delimitam um custo local. Não modificam a taxa assintótica do [preprint de Zhang](https://hexagonmath.org/pdf/2612.02490v1#page=1) e não demonstram vulnerabilidade da secp256k1. Esta etapa não empregou chaves nem carteiras.

## 1. O que mudou em relação à rodada anterior

A [etapa 8](../etapa8/modelo.md) avaliou uma saída isolada. Para $r=32$, a fórmula sem denominador tinha vantagem em produtos até o grau 304. Um requisito externo de grau 305 parecia suficiente para anular o ganho se todo o cálculo seguisse o mesmo corte. Agora acrescentamos uma segunda expressão cujo grau $f$ é exato. Ela precisa dos mesmos pontos e de parte dos mesmos produtos.

- **Com um corte único**, o último grau vantajoso para a fórmula fechada passou a **305**. Ela economizou em média 45.005 produtos por trio nesse ponto e perdeu cerca de 83.279 no grau 306. Parte do trabalho adicional da segunda saída também muda entre planos.
- **Com cortes próprios**, até a fórmula fechada continuou vantajosa em todo o intervalo de 256 a 352. A primeira saída usa suas séries até 256 e a segunda até $f$.
- **Com divisão linear e cortes próprios**, a economia absoluta frente à referência é exatamente **1.163.168 produtos por trio** quando $f\ge320$. Uma saída mais cara pode diluir a economia percentual, preservando a diferença absoluta sob as hipóteses do modelo.

![Economia de produtos por trio em quatro combinações de método e corte](cortes.svg)

Os círculos marcam medições de operações. Os segmentos unem previsões em graus inteiros. As oscilações do corte único refletem as mudanças do expoente e da quantidade de multiplicações para a segunda saída. Cada linha é comparada a `delta` sob a mesma política de cortes.

## 2. As nove combinações

As duas saídas são $F_r=\Phi_y(P_2^r)$ e $C_f=\Phi_y(U^s M_3^t B^e)$, com $f=4s+2t+3e$. A [nota matemática](matematica.md) define os fatores e mostra por que os graus são exatos. O painel exige que $\delta=x_2-x_1$ tenha termo constante invertível.

| Rota | Como calcula a primeira saída | Grau próprio |
|---|---|---:|
| `delta` | Reconstrói o numerador $\delta^{2r}F_r$ e corrige o valor final em $S=1$ | $10r$ |
| `P2` | Usa a identidade polinomial da etapa 7 | $8r$ |
| `serie` | Divide $B$ por $\delta$ coeficiente a coeficiente e forma $U(B/\delta)^2$ antes da potência | $8r$ |

No plano **uniforme**, todas as operações vão até o maior grau. No **local**, apenas a preparação é comum e cada saída usa seu corte. No **separado**, cada cálculo prepara suas próprias colunas. Nos dois primeiros, os oito ramos são processados aos pares de saídas.

### Mesma potência e segunda saída de grau 320

| Rota | Plano | Produtos por trio | Pico por trio | Série A, ms | Série B, ms |
|---|---|---:|---:|---:|---:|
| δ | Uniforme | 9.326.112 | 41.256 B | 3,697 | 3,701 |
| δ | Local | 9.326.112 | 41.256 B | 3,771 | 3,690 |
| δ | Separado | 10.062.883 | 32.268 B | 4,057 | 4,031 |
| P₂ | Uniforme | 10.168.387 | 47.684 B | 4,141 | 4,078 |
| P₂ | Local | 8.701.603 | 43.588 B | 3,498 | 3,551 |
| P₂ | Separado | 8.902.990 | 32.012 B | 3,603 | 3,625 |
| Divisão linear | Uniforme | 9.331.232 | 41.256 B | 3,785 | 3,813 |
| **Divisão linear** | **Local** | **8.162.944** | **39.464 B** | **3,266** | **3,341** |
| Divisão linear | Separado | 8.635.715 | 32.012 B | 3,533 | 3,507 |

Os tempos são medianas por trio com uma thread. As contagens são médias arredondadas sobre os 224 trios. O pico registra a soma máxima de bytes vivos nas alocações de coeficientes para um trio. O valor não inclui outras estruturas nem a sobrecarga do alocador. O RSS máximo do processo em cada uma das quatro execuções cronometradas foi de 1.952 KiB.

Para medir o efeito de **compartilhar**, compare as duas últimas linhas. O tempo caiu 7,6% e 4,7% e o pico passou de 32.012 a 39.464 bytes. Para medir o efeito da **divisão linear** compare os planos locais. Frente a `P2` local, ela reduziu o tempo em 6,6% e 5,9%. Já as duas primeiras linhas executam a mesma aritmética porque os dois graus coincidem. A diferença de tempos entre elas dá uma indicação da variabilidade.

### Variação com o grau da segunda saída

| Grau $f$ | Economia de produtos | Tempo poupado em A, 1 thread | Tempo poupado em B, 1 thread |
|---:|---:|---:|---:|
| 256 | 19,24% | 17,2% | 18,6% |
| 305 | 14,53% | 12,5% | 12,4% |
| 320 | 12,47% | 13,4% | 9,5% |
| 352 | 10,98% | 11,4% | 10,4% |

A referência é sempre `delta` local e a alternativa é `serie` local. Em cada uma dessas oito comparações a divisão local teve a menor mediana das nove combinações. Com **nove threads** a ordem variou. Em $f=305$, a divisão local levou 14,6% mais tempo na série A e 27,8% menos na B. Em $f=320$, a vazão da divisão local cresceu 7,53 e 7,47 vezes em relação a uma thread. Os [quartis completos](registros/tempos.csv) preservam também os resultados desfavoráveis.

## 3. O grau sozinho não determina o custo

Ao aumentar $f$ de 320 para 324, o número de multiplicações da divisão local caiu **13,72%**. A segunda expressão trocou a potência 79 por 80 e precisou de três multiplicações densas a menos por ramo. Não se trata de aumentar a precisão da mesma expressão.

Demonstramos ainda que, com $f/r\to10$, a economia relativa de produtos da divisão local frente a `delta` local pode convergir para **qualquer valor de 12% a 18%**. O resultado depende da exponenciação binária escolhida. É um limite da contagem matemática, sem interpretação direta em segundos. A [prova e os controles](escala.md) distinguem os dados do C++ das extrapolações por fórmula.

## 4. O que foi conferido

- O [código C++20/OpenMP](compartilhar.cpp) usou os [224 trios da etapa 8](../etapa8/registros/curvas.csv), seis potências e 45 pares $(r,f)$. As nove combinações somam 90.720 avaliações. O programa verifica os graus, os valores em $S=1$ e todos os coeficientes, multiplicando $F_r$ por $\delta^{2r}$ para compará-lo ao numerador. As comparações completas ficam fora do relógio.
- Uma [implementação independente](conferir.py) avaliou os 10.080 pares de polinômios em um segundo valor de $S$ por trio. Na base $Z_i=2Y_i+L_i$, vale $Z_i^2=E_i$. Assim, o produto de dois monômios usa a diferença simétrica dos conjuntos de índices e um fator $E_i$ por índice repetido. Essa via dispensa séries e raízes quadradas. Conferimos os [selos dos lotes](registros/conferencia.csv) módulo $2^{64}$, sujeitos a colisões. A comparação coeficiente por coeficiente no C++ é direta.
- O [modelo independente](modelo.py) reconstruiu os 405 totais de [multiplicações](registros/operacoes.csv). Também percorreu todos os 195 pares inteiros de graus e potências do intervalo, nos dois extremos de custo de inversão. Os [últimos graus vantajosos](registros/modelo.csv) usam 0 para indicar um intervalo de vantagem vazio. A divisão local minimizou os produtos nesse painel, com empate com a divisão uniforme em $f=8r$.
- O [Lean](Compartilhar.lean) verificou [11 declarações](registros/lean.txt), incluindo a recorrência, a unicidade, os prefixos, a vantagem das três fórmulas locais sob o modelo e a margem exata. A prova não certifica o compilador, o programa C++ ou a análise de limites percentuais.
- Uma e nove threads produziram arquivos determinísticos idênticos. O teste com AddressSanitizer e UndefinedBehaviorSanitizer também coincidiu, com a detecção de vazamentos desativada neste ambiente.

## 5. Reprodução

Na pasta `laboratorio-j0`, execute os alvos a seguir separadamente. O primeiro reprocessa as medições já publicadas. O último grava novas medições em `.build/etapa9/medicoes/` sem substituir os dados de referência.

~~~sh
make -j2 etapa9 OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0 make etapa9-sanitizar OMP_NUM_THREADS=8
make etapa9-medir
~~~

A aritmética comum foi movida sem mudanças para [series_truncadas.hpp](../cpp/series_truncadas.hpp). O ambiente foi Linux x86-64, AMD EPYC 9V45 com nove CPUs lógicas disponíveis, GCC 14.2.0 com `-O3 -std=c++20 -fopenmp`, Python 3.12 e Lean 4.30.0-rc2. O painel e os tamanhos estão limitados no programa. Não houve controle de afinidade ou frequência da CPU.

### Protocolo do relógio

A série A e a repetição B usaram uma e depois nove threads na mesma máquina. Cada execução percorreu 36 combinações em $r=32$, com dois trios de cada um dos 28 campos. Foram descartados os lotes de aquecimento. Em seguida, sete rodadas foram embaralhadas com `mt19937` e semente 900416. O [verificador](tempos.py) confere os 1.008 lotes de 56 trios, calcula quartis inclusivos e compara as medianas. As seis combinações adicionais de $(r,f)$ para o [efeito dos bits](escala.md) foram acrescentadas ao censo depois da medição, sem mudar a rotina cronometrada.

O relógio monotônico inclui alocações, aritmética, instrumentação e a região OpenMP. A validação e a gravação ficam fora. Com nove threads, a duração do lote dividida por 56 é o inverso da vazão e não mede a latência de uma avaliação isolada.

[Dados A com uma thread](registros/tempo-a-1.csv) · [A com nove](registros/tempo-a-9.csv) · [B com uma](registros/tempo-b-1.csv) · [B com nove](registros/tempo-b-9.csv)

## Próxima pergunta

O intervalo de 12% a 18% depende da forma de calcular potências. Uma comparação útil seria manter os mesmos pares de polinômios e trocar só a exponenciação binária por cadeias de adição, cobrando também a memória dos produtos retidos. Assim poderíamos medir quanto da oscilação é próprio da escolha do algoritmo.
