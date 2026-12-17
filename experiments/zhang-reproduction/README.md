# Reprodução dos experimentos de Kaiyi Zhang

**[Relatório das 18 rodadas](RELATORIO_FINAL.md)** · [Etapa 18](laboratorio-j0/etapa18/README.md) · Limites de tempo e memória, prova de unicidade e um contraexemplo em grades de dois valores.

**[Etapa 17 sobre a necessidade de uma amostra extra](laboratorio-j0/etapa17/README.md)** · Dois fatores independentes impedem a ambiguidade na fronteira. Em 300 fibras sintéticas, a soma com multiplicidades coincidiu com o traço nas 7.200 verificações.

**[Etapa 16 sobre interpolação e custo total](laboratorio-j0/etapa16/README.md)** · Em Lean, provamos quando uma avaliação extra elimina a ambiguidade em qualquer dimensão positiva. Para a projeção da etapa 13, com geração integral e pelo menos $K+1$ nós, a razão de produtos fica abaixo de 2. As duas implementações do BIP 340 concordaram em 128 decisões.

**[Etapa 15 sobre a auditoria de Kiltz](laboratorio-j0/etapa15/README.md)** · Verificamos em Lean a reindexação das somas e a condição de tamanho da grade. Em 594.198 configurações, apenas a grade reduzida perdeu posto, em 164 casos. A nota separa os custos de reconstrução das hipóteses públicas da secp256k1.

**[Etapa 14 sobre as constantes de tempo](laboratorio-j0/etapa14/README.md)** · O valor $\sqrt{6}$ depende das hipóteses da variante CM. Uma cota auxiliar da simulação em fita cai de $H^5$ para $H^4+H^3$ sem alterar a constante principal. Um controle separado isolou dois erros em uma rotina experimental do verificador v2.

**[Etapa 13 sobre o custo global](laboratorio-j0/etapa13/README.md)** · A projeção preserva a cota publicada de $L_q[1/2,\sqrt{12}]$. No maior lote cronometrado, com amostras geradas por Horner, a projeção economizou de 12,8% a 14,3% do tempo total do ensaio sintético. O limite de um terço para a economia de produtos tem uma hipótese sobre o número de nós, verificada em Lean.

**[Etapa 12 sobre projeção escalar e igualdade polinomial](laboratorio-j0/etapa12/README.md)** · As 13 saídas do artigo 10 foram reproduzidas. Construímos quatro casos em que três controles ocultam um erro nos coeficientes. Para o produto da etapa 6, um fator de grau até seis permite uma verificação exata com sete condições.

**[Etapa 11 com medições na libsecp256k1](laboratorio-j0/etapa11/README.md)** · Das 268 cadeias empatadas, 202 reduzem o pico de valores simultâneos de sete para seis no modelo. Em três das quatro alternativas testadas, o GCC estimou 48 bytes a menos de pilha na função de raiz com `-O3`. Não houve aceleração consistente na verificação pública.

**[Décima rodada com cadeias de adição e projeção compartilhada](laboratorio-j0/etapa10/README.md)** · Em 87 potências, a cadeia compacta minimiza passos e produtos entre operandos distintos. Para duas saídas, a projeção antecipada reduz oito ramos a quatro. A etapa documenta também o uso de cadeias na reconstrução pública de pontos do BIP 340.

**16 de dezembro de 2026** · [Análise detalhada](analise.md) · [Registros](registros/) · [Revisão de base](https://github.com/kzoacn/math/commit/2497f9b3a12b89fcedf0568245486fd770fc0ed3)

**[Nona rodada com duas saídas e precisões diferentes](laboratorio-j0/etapa9/README.md)** · A divisão por uma série linear permite compartilhar a interpolação e parar cada expressão no seu próprio grau. Para $r=32$, a economia chega a um piso de 1.163.168 multiplicações por trio. A proporção depende também dos dígitos do segundo expoente.

**[Oitava rodada com tempo, memória e limiares do cancelamento](laboratorio-j0/etapa8/README.md)** · Para $r=32$, a fórmula reduzida economiza produtos até o grau 304. A troca de sinal entre 304 e 305 foi conferida em 224 trios. A etapa também separa as exceções de projeção e verifica os 19 vetores do BIP 340.

**[Sétima rodada sobre cancelamento e complexidade](laboratorio-j0/etapa7/README.md)** · O limite exato para $U^rW^k$ é $k\le 2r$. Uma cota de grau menor preserva a escala quadrática nas famílias formais. O limite de tempo publicado permanece o mesmo.

**[Sexta rodada com interpolação, Frobenius e revisão do preprint](laboratorio-j0/etapa6/README.md)** · Um produto da seção 5 admite grau 6. A cota de 16 pontos é atingida em três dos 245.884 campos do censo e em um exemplo separado com $b=7$.

**[Quinta rodada com isogenias, séries e Lean](laboratorio-j0/etapa5/README.md)** · A orientação prevê um ou quatro núcleos de grau 3. A correção do verificador de Nakamura eliminou as 144 divergências do lote publicado.

**[Duplicação e rotação na secp256k1](laboratorio-j0/bitcoin/duplo/README.md)** · Acompanhamento dos ciclos de duas operações, critério módulo 9 e três modelos sintéticos para testar novas hipóteses.

**[Aplicação à matemática da secp256k1](laboratorio-j0/bitcoin/README.md)** · Períodos do Frobenius conjugado, efeito de identificar os sinais de $y$ e seleção de exemplos pequenos para a próxima etapa.

**[Laboratório de curvas pequenas com j = 0](laboratorio-j0/README.md)** · Uma bateria independente compara os conjugados de Frobenius em 135 curvas e suas torções. Inclui [critério de coincidência](laboratorio-j0/criterio.md), [dados](laboratorio-j0/curvas.csv) e comandos próprios para executar somente os testes novos.

A identidade dos pesos coincidiu com a soma geométrica de pontos para todos os alvos das duas curvas pequenas. Em uma delas, 48 pontos tinham a mesma ordem da base e pertenciam a outros subgrupos. O teste identificou os 48 corretamente.

| Corpo | Ordem da base | Alvos gerais | Com solução | Sem solução | Pesos calculados |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\mathbb F_{47}$ | 53 | 50 | 50 | 0 | 2.650 |
| $\mathbb F_{127}$ | 45 | 132 | 42 | 90 | 5.940 |
| **Total** | | **182** | **92** | **90** | **8.590** |

Também foram verificados seis casos especiais. O teste calcula os prefixos por soma direta. A avaliação subexponencial completa e a recompilação da prova Lean ficaram fora desta reprodução. Para um corpo primo de 256 bits, a fórmula de tamanho do primeiro algoritmo leva ao ramo de busca direta `finiteScan`. Esse cálculo não mede o tempo de execução.

## Como executar

A partir da raiz do repositório, use Python 3.10 ou posterior. Os testes essenciais usam apenas a biblioteca padrão.

```sh
python3 experiments/zhang-reproduction/verificar.py --essencial
```

O comando verifica os quatro arquivos de referência por SHA-256, recalcula os pesos e os parâmetros, confere os manifestos e as importações Lean e executa os sete exemplos de [ec-dlog-lean](../ec-dlog-lean/). Os hashes dos arquivos Lean pressupõem os finais de linha LF do repositório.

Para incluir os sete grupos de [ec-dlog-sqrt12](../ec-dlog-sqrt12/), instale a dependência em um ambiente virtual ativo e execute sem opções.

```sh
python3 -m pip install -r experiments/ec-dlog-sqrt12/requirements.txt
python3 experiments/zhang-reproduction/verificar.py
```

O modo mais completo acrescenta os testes de [campos binários](../binary-dlog/). Requer NumPy e g++ com suporte a C++17. A reprodução usou Linux x86-64, Python 3.12.16, mpmath 1.3.0, NumPy 2.3.5 e g++ 14.2.0.

```sh
python3 -m pip install numpy==2.3.5
python3 experiments/zhang-reproduction/verificar.py --com-binarios
```

Os resultados intermediários são gravados em diretórios temporários. A rotina de matrizes compara os dados com os JSON do projeto e ignora as diferenças nos tempos de execução. Os demais programas de campos binários conferem 17 certificados, 5.214 pares pequenos e 699.135 representantes de órbitas de Frobenius no exemplo de grau 21.

## Arquivos e procedência

- [teste_pesos.py](teste_pesos.py) calcula a rede e os prefixos nas duas curvas fixas. Depois compara cada resposta e cada conjunto de pesos não nulos com a órbita geométrica. [Resultados](registros/pesos.json).
- [tamanho_tabela.py](tamanho_tabela.py) avalia a desigualdade que determina o ramo de execução usando inteiros exatos. [Resultados](registros/tamanho.json).
- [conferir_fontes.py](conferir_fontes.py) confere os hashes e reconstrói o grafo local de importações por leitura dos arquivos. [Resultados](registros/fontes.json).
- [verificar.py](verificar.py) compara os dados recalculados e as saídas dos exemplos originais. Os [quatro hashes](registros/referencias.sha256) identificam os arquivos que coincidiram byte a byte com as saídas da reprodução em Linux.
- Os registros [check1](registros/check1.txt) e [check2](registros/check2.txt) documentam as verificações originais de arquivos e exemplos. O comando acima não refaz as verificações de todos os documentos dos preprints.

As revisões estudadas foram [ec-dlog-lean-v1](https://github.com/kzoacn/math/tree/da1a0f64cfafdffb6dc58934c458d2684a0ea0b2), [ec-dlog-sqrt12-v1](https://github.com/kzoacn/math/tree/90fe9f2b74a83b6138af0063688356711ea81b78) e [binary-dlog-v1.3](https://github.com/kzoacn/math/tree/168dc1e3b353c9ebf66f97795c73689e6b26868b). Os arquivos usados nos testes foram conferidos com a revisão de base. Os scripts do autor são executados em suas pastas originais, sem alterações.
