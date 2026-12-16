# Etapa 14 · De onde vêm as constantes de tempo?

**O valor $\sqrt{6}$ aparece em propostas para famílias especiais de curvas.** Reproduzimos em Lean a conta que leva a esse valor sob as hipóteses declaradas. A passagem da curva ao novo custo por nó ainda depende de argumentos externos. A análise original de Zhang continua dando $\sqrt{12}$.

[Comparação dos artigos](constantes.md) · [Cota ótima de varredura](fita.md) · [Controle do verificador v2](verificador.md) · [Registros](registros/)

## Resultados de 16 de dezembro de 2026

| Pergunta | Resultado | O que a evidência permite afirmar |
|---|---|---|
| A conta da v1 fecha? | $\sqrt{12}\approx3{,}464$ | Mínimo da expressão de custo assumida |
| A mudança do termo dos nós basta para obter $\sqrt{6}$? | Na escala original o máximo fica em $10/\sqrt{12}\approx2{,}887$ | A parte externa passa a dominar nessa comparação |
| E na proposta de multiplicação complexa (CM)? | $\sqrt{6}\approx2{,}449$ | Mínimo do perfil proposto quando também se usa a escala desse trabalho |
| Onde encontramos folga? | $H^5$ pode ser trocado por $H^4+H^3$ para $H\ge6$ | Melhor fator uniforme para a desigualdade abstrata de varredura, sem ganho demonstrado no tempo medido |
| Existe uma alegação ainda menor? | Kiltz anuncia a constante 2 | É outro preprint, com distinção entre pior caso e esperança e entre informação de ordem disponível ou ausente |
| Houve uma falha reproduzível? | 276 de 320 divergências em `fam_W3` na v2 de Nakamura | Dois ajustes locais eliminaram as 276. A função principal `fam_W` já concordava com os 320 valores |

A constante multiplica um termo no expoente de um limite assintótico. A queda de $\sqrt{12}$ para $\sqrt{6}$ seria de 29,29% nesse coeficiente. O expoente $1/2$ da notação $L$ permanece. Nenhuma porcentagem de aceleração em uma máquina ou redução de segurança da secp256k1 decorre desses cálculos. A rodada usou desigualdades, traços sintéticos e determinantes de ordem três sobre $\mathbb F_{11}$.

## Reproduzir

A partir de [laboratorio-j0](../), com GNU Make, GCC 14.2, C++20, OpenMP, Python 3.12 e Lean 4.30.0-rc2, execute

```sh
make -j4 etapa14 etapa14-sanitizar
```

O teste padrão é local. Ele reproduz as [13 declarações em Lean](registros/lean.txt), as contagens do [C++](auditoria.cpp), a [conferência em Python](conferir.py) e o [controle algébrico](controle_v2.py). Os testes com AddressSanitizer e UndefinedBehaviorSanitizer devem devolver as mesmas tabelas. O teste [com os dois arquivos originais da v2](verificador.md#reprodução-com-as-fontes-originais) é separado para manter o alvo padrão independente de rede. Executamos os dois.

Usamos nove threads no painel e uma na repetição de controle. A enumeração abrangeu 149.360.456 combinações de parâmetros abstratos, das quais 136.586.168 satisfaziam $H\ge6$. Uma desigualdade universal exige a prova em [Fita.lean](Fita.lean). Os testes finitos procuram erros de implementação e mostram contraexemplos para enunciados mais fortes.

**Limites da revisão.** A formalização é independente e usa somente `Std`. Ela começa nas fórmulas de custo. A construção de uma máquina completa, a prova das estimativas analíticas e a validação integral das propostas de Chai e Fan, Horsmalahti e Kiltz ficam fora do certificado.
