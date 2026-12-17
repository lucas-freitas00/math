# Revisão independente de A5

Recalculei por busca binária os custos comuns admissíveis nas [66 linhas](../../etapa13/registros/custos.csv), usando razões racionais e comparando as 264 decisões de [limites.csv](../a5/limites.csv). Todos os limites viáveis e sinais de inviabilidade coincidem.

- A5-C tem uma exceção a 5%. Na linha (32,33,1024), os custos locais são 1.160.555 e 46.508. Adicionar 77.275 a ambos dá exatamente 10×. Com 77.276 já falha. A fração 77.275/1.081.344 é 7025/98304. Arredondar os 5% para qualquer dos dois inteiros vizinhos mantém a exceção.
- Em (192,387,1024) confirmei 79.425 bytes e 6.409.746 produtos comuns de margem. Nos cem pares o maior ganho medido foi 1,22194×. As contas por produto não predizem o tempo.
- Reagrupei os [150 processos](../a5/medicao.csv) com frações exatas. O temporário de A5-E caiu 256×. Consulta venceu os demais controles de A5-R nos 30 pares. Com 128 leis a mediana foi 8,79756× e só 1/10 pares chegou a 10×. Nenhum ganho conjunto passa.
- A medição dos sensores pertence ao contrato de somas sintéticas. Os custos de Horner da etapa 13 usam outro gerador. Não há extrapolação quantitativa de um ensaio ao outro.

Ressalva de reprodução no instante da revisão. O verificador valida a estrutura e os resultados das linhas de tempo, mas não fixa o hash de medicao.csv nem compara seu resumo a um registro. Uma troca de tempos positivos poderia mudar o veredito sem interromper a execução.

**Correção após a revisão.** Fixamos o SHA-256 das três séries no [registro comum](../registros/tempos.sha256) e os verificadores comparam os resumos gerados aos que foram arquivados. O [verificador de A5](../a5/verificar.sh) também confere separadamente o hash e o resumo da série original.
