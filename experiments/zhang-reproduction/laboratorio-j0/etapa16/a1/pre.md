# Previsões A1 antes dos ensaios

Trabalho com séries formais em t e a ordem mínima entre coeficientes na base multilinear. O polo de uma fração é o menor expoente de t que a torna integral. Não faço projeção escalar.

## Modelo com duas variáveis

Sobre um corpo de característica diferente de 2, ponho δ = t^q com q ≥ 1, X² = δa, Y² = δb e a, b, m, H séries escalares com a(0) ≠ b(0). Defino U = (Y+X)² − Hδ², B = Y−X+δm e F = U^r(B/δ)^(2r+k) para r ≥ 0 e k ≥ 1.

- **A1-C, conservadora.** Para k = 2n+1 o polo de F é exatamente q(n+1), independente de r, m e H. Uma única ordem diferente nas hipóteses refuta.
- **A1-E, experimental.** Para k = 2n em característica prima ímpar p, defino D₀ = 0, D₁ = 1 e Dⱼ₊₁ = 2(a+b)Dⱼ − (a−b)²Dⱼ₋₁. Prevejo polo q(n+1) − min(q, ordₜ Dₙ). Se a(0)b(0) ≠ 0 e ℓ for o primeiro índice positivo com Dℓ(0) = 0, a queda é zero fora dos múltiplos de ℓ e min(q, p^vₚ(h) ordₜ Dℓ) em n = ℓh. Uso ordem infinita para a série nula. Qualquer falha da ordem ou da regra de múltiplos refuta.

## Modelo com várias variáveis

- **A1-R, radical.** Para multigrafo finito conexo sem laços, com v ≥ 2 vértices, e arestas e orientações fixadas, tomo Xᵢ² = t aᵢ em séries sobre os racionais. Prevejo que o produto de (Xⱼ−Xᵢ+t mᵢⱼ) por aresta tem ordem exatamente ⌈(e−v)/2⌉ para toda escolha de séries escalares com aᵢ(0) > 0 e mᵢⱼ arbitrárias se e somente se o grafo é bipartido. Refutam um bipartido com ordem diferente ou um não bipartido que satisfaça a igualdade universal.

## Testes previstos

Multiplicação direta com redução quadrática em corpos pequenos, incluindo termos variáveis e quedas parciais, totais e ausentes. Para grafos, enumeração dos simples conexos até cinco vértices e casos com arestas repetidas. Tentarei remover restrições para procurar contraprovas. As provas gerais ficam separadas dos ensaios finitos.
