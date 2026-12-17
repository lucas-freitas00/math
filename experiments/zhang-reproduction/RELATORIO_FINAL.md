# Relatório das 18 rodadas sobre curvas elípticas e interpolação

**16 de dezembro de 2026 · Brasília** · [Laboratório](laboratorio-j0/README.md) · [Reprodução da etapa 18](laboratorio-j0/etapa18/README.md)

**O estudo obteve economias locais e identificou condições em que a interpolação é única. Não demonstrou uma redução da complexidade global de Zhang ou Kiltz nem produziu evidência de enfraquecimento prático da secp256k1 ou do Bitcoin.** O alcance de cada conclusão depende de qual operação foi medida e de quais hipóteses foram verificadas.

## Três resultados que mudam a leitura dos experimentos

1. **O custo comum domina o maior lote.** Na etapa 13, a projeção escalar reduziu o tempo mediano de um ensaio sintético em 12,83% e 14,31% em duas CPUs. Na etapa 18, recontamos as multiplicações. Depois da projeção, somente 470.979 de 155.025.226 produtos desse lote pertencem à parte variável. Eliminá-los por completo pouparia mais 0,304% dos produtos, mantendo a mesma geração e preparação. Entre 66 casos, o melhor teto hipotético frente à tabela original foi de 2,084×. O [limite geral](laboratorio-j0/etapa18/custos.md) nesse modelo é de 4×.
2. **O formato dos pontos excluídos importa.** Introduzimos uma condição suficiente para recuperar um polinômio de grau até $s-1$ em grades de lado $s\ge3$. A parte de maior grau da máscara que seleciona os pontos precisa ser irredutível, multiafim e de grau pelo menos dois. Um [exemplo de cinco variáveis](laboratorio-j0/etapa18/pentagono.md) mostra por que dois nós por eixo podem falhar em qualquer corpo. Há uma [prova escrita](laboratorio-j0/etapa18/a5/extensao.md) e uma enumeração de 61.094 classes sobre dois corpos. Não reivindicamos prioridade científica.
3. **Um limite superior preservado não prova que o tempo real seja o mesmo.** A contabilidade de expoentes em [Lean](laboratorio-j0/etapa18/Perfil.lean) mostra quando termos de ordem inferior deixam inalterados os coeficientes de uma cota. Para memória importa o maior conjunto de dados vivos simultaneamente. A [auditoria em 729 exemplos](laboratorio-j0/etapa18/a4/README.md) mostra como a soma dos volumes pode errar o pico.

## Mapa das evidências

| Rodada | Resultado verificável | Alcance |
|---|---|---|
| [1](laboratorio-j0/criterio.md) | Em 6 de 135 curvas de base e 9 de 135 torções, nem todos os pontos juntos distinguem os conjugados de Frobenius. | Critério e censo finito |
| [2](laboratorio-j0/resultados.md) | 1.978.322 modelos agrupados em 19.218 classes. A classificação descartou as 212 candidatas indevidas. | Prova e censo |
| [3](laboratorio-j0/bitcoin/README.md) | Seis modelos pequenos reproduziram os ciclos públicos selecionados. | Períodos e teste finito |
| [4](laboratorio-j0/bitcoin/duplo/README.md) | A duplicação distinguiu os seis modelos da curva de referência. | Limitação da analogia |
| [5](laboratorio-j0/etapa5/README.md) | A correção do verificador reduziu de 144 para zero as diferenças em 504 casos de três famílias. | Reprodução independente |
| [6](laboratorio-j0/etapa6/README.md) | Num produto da seção 5, o cancelamento reduziu a cota de grau de 21 para 6. A cota de 16 pontos foi atingida em outro ensaio. | Identidade local e censo |
| [7](laboratorio-j0/etapa7/README.md) | Para a família $U^rW^k$, vale o limiar $k\le 2r$. Persiste a escala quadrática analisada. | Família formal |
| [8](laboratorio-j0/etapa8/README.md) | Para $r=32$, a vantagem em produtos muda entre os graus 304 e 305. Conferidos 19 vetores BIP 340. | Contagem e conformidade |
| [9](laboratorio-j0/etapa9/README.md) | Em um caso houve 12,47% menos produtos frente aos cortes próprios. A memória de séries cresceu 23,3% frente à execução separada da mesma fórmula. | Referências distintas |
| [10](laboratorio-j0/etapa10/README.md) | Estudo de 87 potências. Para duas saídas, a projeção compartilhada reduziu oito ramos a quatro. | Otimização local |
| [11](laboratorio-j0/etapa11/README.md) | Entre 268 cadeias, quatro foram medidas. Em três, a estimativa de pilha caiu de 280 para 232 bytes, sem aceleração consistente na verificação pública completa. | GCC e libsecp256k1 |
| [12](laboratorio-j0/etapa12/README.md) | Reprodução de 13 saídas e quatro exemplos em que os controles de igualdade eram insuficientes. | Testes negativos |
| [13](laboratorio-j0/etapa13/README.md) | A projeção reduziu o trabalho no ensaio. A cota publicada de Zhang permaneceu a mesma quando a geração foi incluída. | Medição e extrapolação condicionada |
| [14](laboratorio-j0/etapa14/README.md) | A constante $\sqrt6$ depende da variante CM e das suas hipóteses. Uma conta auxiliar menor preservou a cota principal. | Análise condicional |
| [15](laboratorio-j0/etapa15/README.md) | Reindexação e tamanho da grade em Lean. Nenhuma perda de posto em 594.198 configurações na condição estrita. | Lemas e testes sintéticos |
| [16](laboratorio-j0/etapa16/README.md) | A projeção especificada fica abaixo de 2× em produtos sob as hipóteses da etapa 13. Com 32 pares descartáveis, houve concordância nas 128 decisões públicas. | Prova e conformidade |
| [17](laboratorio-j0/etapa17/README.md) | Duas condições impedem a ambiguidade na fronteira. Houve 7.200 concordâncias com multiplicidade. Ignorá-la mudou respostas em 237 de 300 fibras. | Provas e controles |
| [18](laboratorio-j0/etapa18/README.md) | Limites para toda substituição que preserve o custo comum, extensão da condição de unicidade e contraexemplo universal para dois nós. | 23 resultados em Lean, provas escritas e testes finitos |

## Leitura das fontes

- [Zhang sobre corpos binários](https://hexagonmath.org/2612.02475v1) e [Zhang sobre curvas elípticas](https://hexagonmath.org/2612.02490v1) tratam de problemas distintos. O estudo da seção 5 e do custo global usa o segundo trabalho.
- [Kiltz v1](https://hexagonmath.org/2612.03048v1) foi auditado por partes. Mantidas as estimativas restantes, reduzir a grade estudada preserva o coeficiente 2 do majorante de tempo. Compará-lo diretamente com $\sqrt{12}$ da análise de Zhang, em outro modelo, não fornece uma razão de tempos. Ver [derivação e referências por seção](laboratorio-j0/etapa18/a3/README.md).
- [BIP 340](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki), [libsecp256k1](https://github.com/bitcoin-core/secp256k1) e [Bitcoin Core](https://github.com/bitcoin/bitcoin) serviram de referência para parâmetros públicos e controles de compatibilidade. As [medições específicas](laboratorio-j0/etapa16/bitcoin/README.md) têm escopo limitado.

## Conferência e continuação

Da raiz do repositório, com os [pré-requisitos da etapa 18](laboratorio-j0/etapa18/README.md#como-reproduzir), rode

```sh
make -C experiments/zhang-reproduction/laboratorio-j0 etapa18
```

O comando recompila os 23 resultados de Lean, compara as enumerações em C++ com uma e nove threads por padrão e confere o CSV da etapa 13. As medições anteriores foram preservadas. Para reproduzir as demais rodadas individualmente, consulte os links da tabela.

**A questão matemática mais útil agora é saber quando a unicidade pode ser demonstrada nas próprias fibras do artigo.** Primeiro é preciso justificar a regularidade das séries e as inversões componente a componente nas fibras múltiplas. Depois, verificar se a parte superior da máscara satisfaz a proposição de unicidade. Finalmente, contabilizar o trabalho para obter os valores admissíveis e o pico de dados vivos. Até essas verificações, uma melhoria de grau ou de amostragem continua sendo um resultado local.
