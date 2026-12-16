# Onde o Bitcoin já usa uma cadeia de adição

**A biblioteca libsecp256k1 já combina blocos de bits para reconstruir o ponto de uma chave pública do BIP 340.** Na família de junções estudada, a cadeia existente atinge simultaneamente os mínimos de quadraturas e multiplicações gerais. A busca encontrou 268 sequências empatadas. Não medimos uma aceleração do Bitcoin Core.

[Ensaio independente em Python](bitcoin.py) · [Saída](registros/bitcoin.txt) · [Vetores públicos](../etapa8/bip0340.csv)

## Caminho no código

1. Ao validar um gasto Taproot pela chave, o [interpretador do Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/script/interpreter.cpp#L1983-L1988) solicita a verificação Schnorr. Na [verificação da chave de 32 bytes](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/pubkey.cpp#L236-L242), o programa primeiro converte a abscissa em ponto e depois verifica a assinatura.
2. A [conversão em libsecp256k1](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/modules/extrakeys/main_impl.h#L29-L49) valida a faixa de $x$ e pede um ponto com ordenada par. A [rotina de grupo](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/group_impl.h#L361-L384) calcula $c=x^3+7\bmod p$, pede a raiz e ajusta a paridade.
3. A [rotina de raiz no corpo](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/field_impl.h#L37-L136) calcula $c^{(p+1)/4}$ e testa o resultado. A [cópia incluída no Bitcoin Core](https://github.com/bitcoin/bitcoin/blob/4832a03363ca1b796589556ec9ffce155dcddda3/src/secp256k1/src/field_impl.h#L37-L136) tem o mesmo conteúdo no arquivo examinado.

A [especificação de `lift_x`](https://github.com/bitcoin/bips/blob/42591988324a9222a7e2cc2138132e01eabecee8/bip-0340.mediawiki#L113-L119) fixa o resultado matemático. Ela deixa a implementação escolher como calcular a potência. O expoente é uma constante pública do corpo.

## O custo da potência

Como $p=2^{256}-2^{32}-977$ é congruente a 3 módulo 4, o expoente $E=(p+1)/4$ produz uma raiz quando ela existe. A igualdade $y^2=c\bmod p$ precisa ser testada antes de aceitar o ponto.

| Método para $c^E$ | Quadraturas | Multiplicações gerais | Soma sem ponderação |
|---|---:|---:|---:|
| Binário, inicializado no primeiro bit 1 | 253 | 246 | 499 |
| Blocos da biblioteca, incluindo a formação das potências auxiliares | 253 | 13 | 266 |

A economia de 233 multiplicações gerais vale frente à referência binária. Essa contagem exclui o cálculo de $c$, a quadratura final para testar a raiz e o restante da [verificação Schnorr](https://github.com/bitcoin/bips/blob/42591988324a9222a7e2cc2138132e01eabecee8/bip-0340.mediawiki#L181-L190). As duas colunas têm custos de máquina potencialmente diferentes. O total de operações não se converte diretamente em porcentagem de tempo.

## O que a busca provou

O expoente $E$ tem 254 bits, com 247 bits iguais a 1. A leitura do bit mais significativo para o menos significativo dá blocos de 223 uns, um zero, 22 uns, quatro zeros, dois uns e dois zeros. Para $R_i=c^{2^i-1}$, a junção de dois blocos obedece a

$$
R_{i+j}=R_i^{2^j} R_j.
$$

Com $i\ge j$, são $j$ quadraturas e uma multiplicação geral. Nossa família começa em $R_1=c$, forma comprimentos estritamente crescentes e armazena os blocos que precisa reutilizar. Exigimos $R_2$, $R_{22}$ e $R_{223}$ e fixamos a montagem final

$$
c^E=\big((R_{223}^{2^{23}}R_{22})^{2^6}R_2\big)^{2^2}.
$$

Essa etapa final acrescenta 31 quadraturas e duas multiplicações gerais. A enumeração considera cada par de operandos uma vez, inclusive pares iguais. Diferentes decomposições do mesmo comprimento contam como sequências diferentes. Só a orientação com menor número de quadraturas é considerada.

**Limite de quadraturas.** Se o maior comprimento disponível é $a$, uma junção para $n=i+j>a$ exige $j=n-i\ge n-a$ quadraturas. Somando esses avanços de 1 até 223 são necessárias pelo menos 222. A cadeia usada pela biblioteca toma sempre o bloco mais recente como maior operando e atinge a igualdade.

**Limite de junções.** Em cada passo o maior comprimento pode no máximo dobrar. A busca descarta um ramo se as duplicações restantes não alcançam 223. Antes de 22, reserva ao menos quatro passos para ir de 22 a 223, pois $22\cdot2^3<223$. A ordem crescente impede ultrapassar 22 sem produzi-lo. O comprimento 2 já é o primeiro passo obrigatório.

| Junções para preparar os blocos | Sequências |
|---|---:|
| Até 10 | 0 |
| 11 | 378 |
| Das 378, com exatamente 222 quadraturas | 268 |

Portanto, nessa família o mínimo é 222 quadraturas e 11 multiplicações gerais na preparação, chegando a 253 e 13 na potência completa. A prova não cobre decomposições diferentes de $E$, escolhas de representação do corpo, reutilização entre chamadas ou custo dos registradores. Não estabelece otimalidade global.

## Checagem com dados públicos

Execute `python3 -IBS bitcoin.py` na pasta `etapa10`. O programa confere o SHA-256 da [cópia dos vetores oficiais](../etapa8/bip340.md) e seleciona apenas o índice e a coluna de chave pública. Para cada abscissa no campo, reconstrói o expoente pelas sequências de bits e compara os resultados numéricos do método binário, do método por blocos e de `pow` modular. O código C da biblioteca foi inspecionado como referência, sem ser invocado pelo ensaio.

- As 19 linhas contêm oito abscissas distintas.
- O índice 14 é rejeitado antes da exponenciação porque $x\ge p$. No índice 5, $x$ pertence ao campo, mas $x^3+7$ não tem raiz.
- As três formas de calcular a potência coincidiram nas 18 entradas no campo. Em 17 linhas foi possível obter o ponto com ordenada par.

Esse último total conta pontos válidos, inclusive em linhas com assinaturas inválidas. O ensaio é independente da validação de assinaturas da oitava rodada. Reconstruir uma ordenada pública é parte da leitura de uma chave. A contagem não indica redução na dificuldade do logaritmo discreto nem altera o consenso ou a mineração.
