# Etapa 18 · Limites de custo e de interpolação

**Mantendo geração e preparação, nem eliminar todo o trabalho variável da projeção produz 10× em multiplicações.** O máximo hipotético nos 66 casos da etapa 13 foi de **2,084×** frente à tabela inicial. No maior lote já cronometrado, uma vez aplicada a projeção, só **0,304%** dos produtos poderiam ser economizados dessa forma. A prova vale para a contabilidade descrita em [custos.md](custos.md). Não fizemos nova medição de tempo.

**Resultado de álgebra.** Para a classe de máscaras da [proposição de A5](a5/extensao.md), três valores por coordenada bastam. Dois podem falhar em qualquer corpo. O [exemplo do pentágono](pentagono.md) explica o fenômeno e uma verificação finita de 61.094 classes o complementa. Essa fronteira não demonstra uma falha no artigo.

## Seis investigações em paralelo

| Estudo | Resultado e alcance |
|---|---|
| [A1 · Divisões](a1/README.md) | A homogeneização precede o truncamento. Zerar $H(0)$ não exige inverter $H$ nessa etapa. Nas inversões necessárias, cada componente tem de ser invertível. Um polo externo omitido troca 1 por 0 no controle negativo. |
| [A2 · Precisão e amostragem](a2/README.md) | Numa família sintética de grau 10 e ordem 1, dez nós positivos recuperam $(3,7)$. Duas somas de pesos inteiros positivos coincidem em nove nós e divergem nos graus dois e três. A construção das séries regulares nas fibras múltiplas continua em aberto. |
| [A3 · Tempo](a3/README.md) | A redução local da grade preserva o coeficiente 2 do limite superior de Kiltz sob as demais estimativas da v1. Os testes distinguem chamadas, nós e pontos aceitos. [Hipóteses registradas](a3/pre.md). |
| [A4 · Memória](a4/README.md) | Entre 729 execuções sintéticas, somar todas as alocações exagerou o pico em 676. Omitir estados suspensos o subestimou em 472. Somar máximos separados exagerou em 160. Esses números não medem RAM de uma implementação completa. |
| [A5 · Literatura e extensão](a5/README.md) | Uma prova pelo Nullstellensatz Combinatório recupera os dois casos da etapa 17. A extensão admite termos inferiores arbitrários sob hipóteses sobre a parte superior. |
| [A6 · Metas de tempo e pico](a6/README.md) | Com tempo inicial $U+L$ e novo $U+R+V$, um fator $G\ge1$ exige e basta que $(G-1)U+G(R+V)\le L$. Se o trecho intocado já custa 10% do original, 10× exige $R=V=0$. Para o pico conta o que fica vivo simultaneamente. |

Não encontramos contradição sob as hipóteses auditadas nos §§13–14 de [Kiltz v1](https://hexagonmath.org/2612.03048v1). A análise não certifica o artigo inteiro nem altera a cota publicada de [Zhang v1](https://hexagonmath.org/2612.02490v1). Os dois modelos de custo precisam ser distinguidos.

## Como reproduzir

A partir da raiz do repositório, com GNU Make, shell POSIX, Python 3.12, G++ 14 com OpenMP e Lean 4.30.0-rc2 com Std no PATH, execute

```sh
make -C experiments/zhang-reproduction/laboratorio-j0 etapa18
```

O [verificador](verificar.sh) executa as seis conferências, recompila as provas e o C++20, compara a saída com uma thread e com `OMP_NUM_THREADS` (padrão 9), valida o histórico de custos e compara os registros. Não baixa dados. O teste depende do CSV versionado na etapa 13. As discussões de literatura, as provas em texto e a interpretação dos artigos exigem leitura humana.

- [Recursos.lean](a6/Recursos.lean) e [auditoria de 12 resultados](registros/a6.txt) sem axiomas.
- [Perfil.lean](Perfil.lean) e [auditoria de 11 resultados](registros/perfil.txt) com os axiomas padrão indicados em cada linha.
- [Classes de polinômios](registros/mascaras.csv), [66 orçamentos](registros/custos.csv) e [conferência independente](registros/conferencia.txt).

## O que decidiria a próxima questão

A prova de unicidade diz que existe no máximo uma resposta compatível com os pontos aceitos. Não informa quanto custa encontrá-la. O próximo passo matemático é comparar, sob a mesma definição de custo, a dimensão do espaço de coeficientes, o posto das avaliações permitidas e o número de valores intermediários vivos. Um avanço exigiria uma cota demonstrada sobre o trabalho total ou sobre o pico, incluindo a preparação.

[Relatório das 18 etapas](../../RELATORIO_FINAL.md) · [Índice do laboratório](../README.md)
