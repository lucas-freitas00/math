# Isogenias de grau 3, séries da seção 5 e limites de custo

**16 de dezembro de 2026** · [Geometria](geometria.md) · [Orientação](orientacao.md) · [Séries](series.md) · [Custos](custos.md) · [Registros](registros/)

**Conseguimos reproduzir e eliminar as 144 divergências do verificador de Nakamura.** Uma divisão se perdia no cálculo da ordenada local. Na frente geométrica, a orientação da duplicação distingue curvas com um ou quatro núcleos de ordem 3 definidos sobre o corpo base. As duas conclusões têm alcances diferentes. A primeira resolve um teste publicado. A segunda relaciona propriedades de uma família de curvas.

## 1. O que muda ao passar para uma curva isógena

A [extensão de Horsmalahti, §7](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/202a067d6bdbc13aba756eee9716ad10d33fd964/NOTE.md) motivou uma pergunta sobre os modelos da [rodada anterior](../bitcoin/duplo/README.md). Se um mapa preserva a soma dos pontos e é bijetivo no grupo racional, quais observações em coordenadas também se conservam?

No recorte $E:y^2=x^3+b$ sobre $\mathbb F_p$, com $p>3$ primo, $p\equiv1\pmod3$ e ordem prima $n>3$ distinta de $p$, uma isogenia de grau 2 definida sobre o corpo base exigiria um ponto racional de ordem 2. Por isso investigamos o grau 3. O núcleo pode ser estável pelo Frobenius mesmo quando seus geradores não são racionais.

* [A prova aritmética](orientacao.md) liga a orientação inversa da rotação definida por $b$ à existência de três núcleos adicionais. A condição é $(p+n)\bmod9=5$. O escalar que multiplica a abscissa após $(n-1)/3$ duplicações é $2^{-(p-1)/3}$ em $\mathbb F_p$.
* [A prova geométrica](geometria.md) separa a permutação no grupo da rotação em coordenadas. A isogenia preserva a duplicação, o sinal e os respectivos períodos. Para os três núcleos adicionais, nenhuma tripla de rotação conserva os três cubos das abscissas iguais no destino.

Definimos $C$ como o número de pontos afins $P$ com $x(f(P))^3=x(f(\rho P))^3$, onde $f$ é um mapa de grau 3 associado a um dos núcleos adicionais e $\rho$ é uma rotação cúbica da origem. Mostramos $C\le\min(16,(n-1)/3)$. O número é o mesmo para os três núcleos adicionais de cada curva.

### O que os seis modelos distinguem

Reutilizamos os [períodos e as ações publicados](../bitcoin/duplo/registros/). A previsão dos núcleos e a medição de $C$ são novas.

| $p$ | $n$ | Orientação | Núcleos de ordem 3 estáveis | $C$ por mapa adicional |
|---:|---:|---|---:|---:|
| 33.424.351 | 33.412.801 | Direta | 1 | Não há mapa adicional |
| 248.310.679 | 248.280.001 | Direta | 1 | Não há mapa adicional |
| 307.149.487 | 307.128.769 | Inversa | 4 | 2 |
| 561.370.399 | 561.354.817 | Direta | 1 | Não há mapa adicional |
| 588.521.383 | 588.520.897 | Inversa | 4 | 0 |
| 971.116.423 | 971.102.401 | Inversa | 4 | 6 |

**Relação com a secp256k1.** A [congruência anterior em Lean](../bitcoin/duplo/Composicao.lean#L72-L79) dá $(p+n)\bmod9=5$ para os [parâmetros públicos de SEC 2, §2.4.1](https://www.secg.org/sec2-v2.pdf#page=13). O critério prevê quatro núcleos estáveis. Os três modelos de orientação inversa mostram por que esse dado sozinho não fixa $C$. Não calculamos $C$ na curva de 256 bits. A projeção $x^3$ é um instrumento do laboratório, sem função na codificação de chaves do Bitcoin. Não usamos carteiras ou pontos de usuários.

### Como conferimos a geometria

1. [C++20 e OpenMP](isogenias.cpp) enumeraram um representante de cada classe sêxtica admissível para $7\le p\le1000$. Foram 58 campos, 74 curvas e 155 mapas. A soma de conjugados na extensão quadrática conferiu as fórmulas de Vélu. A bijeção e a aditividade passaram em todos os mapas, com **44.372.483 pares ordenados** incluindo o infinito.
2. Nos [74 mapas de núcleo estável pela rotação](registros/isogenias.csv), todos os 32.628 pontos afins preservaram a igualdade de cubos. Nos outros 81 mapas, das 11.838 triplas, 144 conservaram uma igualdade parcial e 11.694 não conservaram nenhuma. Contamos uma tripla e sua negativa separadamente.
3. [Python](criterios.py) recontou as ordens por caracteres quadráticos e previu $C$ por um máximo divisor comum de polinômios. As previsões bateram com a enumeração completa. A fórmula da ação em função de $p$ acertou as 74 medições novas e as 1.900 ações arquivadas, das quais 614 tinham orientação inversa. [Resumo](registros/criterios.txt).
4. Uma [varredura em C++](varredura.cpp) comparou diretamente as frações para todos os $t=x/a$ nos três modelos de orientação inversa e no único modelo com $C$ máximo previsto no arquivo. O quarto caso foi selecionado após a previsão. Nos **2.320.280.572 valores do parâmetro** examinados, as [contagens medidas](registros/varredura.csv) foram 2, 0, 6 e 10, respectivamente. Os polos são excluídos e cada $t$ válido tem duas ordenadas. Essa contagem de parâmetros não representa buscas de logaritmos.

## 2. O teste em aberto da seção 5

A [issue 3 de Zhang](https://github.com/kzoacn/math/issues/3) perguntava se um sinal explicava a divergência entre o determinante confluente e a série theta. Na função efetivamente usada, a [linha 35 de famdet.py](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6/famdet.py#L35) cancela o divisor $Z$ já calculado no ramo assinado. A recorrência exige dividir por ele. Uma mudança de sinal isolada manteve 144 falhas.

| Ensaio de séries truncadas | Séries | Coeficientes | Falhas com cancelamento | Falhas com divisão |
|---|---:|---:|---:|---:|
| Três famílias de Nakamura | 504 | 4.872 | 144 | 0 |
| $y^2=x^3+2$ sobre $\mathbb F_{43}$ | 976 | 7.808 | 720 | 0 |
| $y^2=x^3+7$ sobre $\mathbb F_{1303}$ | 976 | 10.736 | 720 | 0 |
| **Total** | **2.456** | **23.416** | **1.584** | **0** |

As duas últimas colunas contam séries inteiras com alguma diferença. Há índices e ramos relacionados. A tabela é uma verificação determinística de casos finitos. Na [cópia da referência](registros/origem.txt) alteramos só uma linha e confirmamos o resultado da primeira linha da tabela. A [implementação independente](series.py) usa outro método de cálculo do determinante. A [nota](series.md) explica o testemunho mínimo e uma segunda diferença em $D(S)$ que não afeta esse ensaio.

## 3. O alcance do relógio do PR 4

A [auditoria estática de 18 arquivos](custos.md) da revisão `15dee4f` do [PR 4](https://github.com/kzoacn/math/pull/4) separa a taxa do modelo aritmético e as operações primitivas de uma fita. Quando há uma parcela por frequência, o preço atribuído pela fórmula supera $2^{412+12e}$, com $e$ um parâmetro local. É uma propriedade do orçamento. Não inferimos quantidade de instruções, tempo real ou ativação dessa parcela em qualquer tamanho específico. Não compilamos o projeto externo em Lean 4.37.

A etapa não valida os limites assintóticos $\sqrt{12}$ e $\sqrt{6}$, nem demonstra redução prática do custo do logaritmo discreto na secp256k1.

## Reprodução desta etapa

Na raiz do repositório, com GNU Make, g++ com C++20 e OpenMP, Python 3.10 ou posterior e [Lean 4.30.0-rc2](../lean/lean-toolchain), execute somente a quinta rodada.

```sh
cd experiments/zhang-reproduction/laboratorio-j0
make -j2 etapa5 OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0 make etapa5-sanitizar OMP_NUM_THREADS=9
```

O alvo principal funciona offline. Compara os registros calculados com os versionados. O alvo `etapa5-dados` executa C++ e Python, e `etapa5-lean` verifica [11 lemas sobre funções e fibras](Transporte.lean), [quatro lemas modulares](Residuos.lean) e [três lemas de custo](Tarifa.lean). Os [18 relatórios de dependências](registros/lean.txt) são comparados integralmente. A prova geométrica e a passagem das definições do PR para a fórmula local permanecem em texto.

Os testes locais usaram g++ 14.2.0, Python 3.12.16 e Lean 4.30.0-rc2. As saídas C++ coincidiram com uma e nove threads e com AddressSanitizer e UndefinedBehaviorSanitizer. A detecção de vazamentos ficou desativada nesse ambiente.

Opcionalmente, para executar os seis arquivos de terceiros da [revisão exata](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/tree/1fb2743d2c4f6c2d6933e0f64cb02e21fb0507c6) já disponível localmente, use o alvo abaixo a partir do mesmo diretório. O [comparador](reproduzir.py) rejeita fontes com SHA-256 diferente. As duas execuções ocorrem em cópia temporária. A conferência do original usou Python 3.13.5 em sistema de arquivos isolado.

```sh
make etapa5-origem NAKAMURA=/caminho/para/ec-dlog-sqrt12-verifier
```
