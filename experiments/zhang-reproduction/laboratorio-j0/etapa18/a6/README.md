# A6 · Quando um ganho local se traduz em ganho total

Para obter **10× no tempo total**, a parte intocada pode ocupar no máximo 10% do tempo original. Se já ocupa os 10%, o novo trecho e o sobrecusto precisam ser ambos nulos. Abaixo desse limite ainda é preciso verificar o orçamento do trecho substituído.

## Tempo de etapas em série

Considere a mesma tarefa nas duas versões. Meça os custos em uma única unidade natural, sem sobreposição nem dupla contagem. A parte intocada `U` custa o mesmo nas duas versões. O trecho original `L` é substituído pelo trecho `R` e pelo sobrecusto `V`. Assim, `T₀ = U + L` e `T₁ = U + R + V`.

Para qualquer fator inteiro `G ≥ 2`, a condição exata é

```text
G · T₁ ≤ T₀    ⇔    (G − 1) · U + G · (R + V) ≤ L.
```

Basta distribuir o produto e cancelar uma cópia de `U`. O resultado também vale com igualdade nos dois lados. Se `U + V > 0`, atingir a meta implica `G · R < L`. Por exemplo, reduzir um trecho de 90 para 9 com `U = 10` e `V = 0` leva o total de 100 para 19, cerca de 5,26×.

Como `G · U ≤ G · T₁`, toda meta alcançada exige `G · U ≤ T₀`. Para `G = 10` e `T₀ > 0` há três casos.

| Parte intocada | Consequência |
| --- | --- |
| `10 · U > T₀` | 10× é impossível mesmo com `R = V = 0`. |
| `10 · U = T₀` | 10× ocorre se e somente se `R = V = 0`. O fator é exato. |
| `10 · U < T₀` | A meta depende de `9 · U + 10 · (R + V) ≤ L`. |

O certificado usa desigualdades entre inteiros naturais, sem divisão ou arredondamento. Só se interpreta `T₀ / T₁` como fator quando `T₁ > 0`. Se `T₁ = 0`, todos os fatores satisfazem a desigualdade. Se `T₀ = 0`, a fração intocada é indefinida.

## Pico de memória

Agora as variáveis representam espaço. Suponha duas fases disjuntas, uma com pico `U` e outra com pico `L`, que passa a `R + V`. A soma `R + V` pressupõe que ambas as reservas coexistem nesse pico e ocupam espaços distintos. Com `P₀ = max(U, L)` e `P₁ = max(U, R + V)`, a meta `G · P₁ ≤ P₀` é atingida se e somente se **ambas** as fases obedecem ao limite.

- `G · U ≤ P₀`
- `G · (R + V) ≤ P₀`

Uma reserva constante `B` presente em todas as fases eleva os picos a `B + P₀` e `B + P₁`. O critério passa a ser `(G − 1) · B + G · P₁ ≤ P₀`. Se uma reserva sobrevive só a algumas fases, inclua-a em cada fase em que estiver viva antes de calcular o máximo.

Os mesmos números, interpretados em cada modelo separadamente, dão os seguintes contraexemplos certificados.

| `(U, L, R, V)` | Soma antes → depois | Pico antes → depois | Onde se atinge 10× |
| --- | --- | --- | --- |
| `(40, 380, 1, 1)` | 420 → 42 | 380 → 40 | Só na soma |
| `(10, 100, 8, 2)` | 110 → 20 | 100 → 10 | Só no pico |
| `(100, 100, 9, 1)` | 200 → 110 | 100 → 100 | Só no trecho substituído |

## Verificação offline

Disponibilize `lean` e a biblioteca padrão `Std` no `PATH` e na instalação local, respectivamente. Na pasta deste arquivo, execute

```sh
sh verificar.sh
```

O teste usa Lean 4.30.0-rc2, sem Mathlib, Lake ou downloads. O script trata avisos como erros e verifica a saída de `#print axioms` de cada um dos 12 teoremas públicos de `Recursos.lean`. Cada resultado deve ter zero dependências axiomáticas.

A prova cobre as identidades e desigualdades sob as hipóteses declaradas. Aplicá-la a uma implementação requer medir custos comparáveis e confirmar quais reservas coexistem. Os valores da tabela são exemplos matemáticos.
