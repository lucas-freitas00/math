# A6 · Pré-registro da fronteira de interpolação

Ponto de partida em [grade.md da etapa 15](../../etapa15/grade.md) e no [§15.1 da v1](https://hexagonmath.org/pdf/2612.03048v1#page=24). Uso uma grade cartesiana S^m de lado s, com nós distintos em um corpo, m positivo e d,e positivos menores que s. Os graus são totais. Um erro invisível F tem grau até d e vale zero em todo nó com Δ diferente de zero. A máscara Δ é não nula e tem grau até e.

- **A6-C · Conservadora.** Se houver menos de (s−d)s^(m−1) exclusões, mesmo arbitrárias, os valores restantes determinam o polinômio como função. Basta um erro não nulo suportado em menos pontos para refutar.
- **A6-E · Experimental.** Quando d+e=s, qualquer erro invisível não nulo tem suporte exatamente igual aos zeros da máscara. Os dois conjuntos de zeros são disjuntos. Uma avaliação adicional em qualquer nó excluído separa todos os erros. Um erro não nulo que se anule também em um nó excluído refuta a previsão.
- **A6-R · Radical.** Ainda com d+e=s, atingir e·s^(m−1) zeros de Δ basta para produzir um erro invisível não nulo em qualquer dimensão. Uma máscara que atinja a contagem sem admitir complemento de grau até d refuta a hipótese. Tentativa construtiva por divisão em uma coordenada que aparece em Δ.

Aprovação exige prova em Lean com Std, hipóteses algébricas declaradas e controles negativos com hipóteses relaxadas. Um critério condicionado a uma etapa pendente será classificado como parcial. Evidência finita sozinha não decide as hipóteses universais. Apenas grades sintéticas, sem atribuir às famílias geométricas da v1 as condições desta fronteira.
