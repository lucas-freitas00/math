# A6 · Quando uma amostra resolve a ambiguidade

**Na fronteira, basta recolocar qualquer nó excluído.** O critério em papel para o quadrado da [etapa 15](../../etapa15/grade.md) vale para toda dimensão positiva. [Prova Lean](Fronteira.lean) e [pré-registro](pre.md).

Seja $S^m$ uma grade com $s$ nós distintos por eixo, em um corpo. A máscara $Δ$ é uma função polinomial não nula de grau total até $e$. Um erro invisível é uma função polinomial de grau total até $d$ que se anula onde $Δ$ é não nula na grade. Nas duas últimas linhas, $d,e>0$ e $d+e=s$.

| Previsão | Classificação | Resultado formal |
|---|---|---|
| A6-C | Provada | `determina` dá unicidade para $d<s$ com menos de $(s-d)s^{m-1}$ exclusões arbitrárias. |
| A6-E | Provada | `suporte` e `separa` mostram que todo erro não nulo distingue os valores em cada exclusão. |
| A6-R | Provada | `fronteira` dá erro invisível não nulo se e somente se $Δ$ tem $es^{m-1}$ zeros na grade. |

**Por que funciona.** Escreva $k$ para o grau de $Δ$ na última variável e $A$ para o número de zeros do coeficiente dominante na grade das demais variáveis. Há no máximo $ks^{m-1}+(s-k)A$ zeros. Como $sA≤(e-k)s^{m-1}$, atingir o limite exige $k=0$ ou $k=e$. No primeiro caso retire a variável. No segundo, o coeficiente dominante é constante não nula e cada fibra tem $e$ raízes. Divida $\prod_{a∈S}(y-a)$ por $Δ$ nessa variável. O resto tem grau menor que $e$ e se anula nessas raízes. O quociente é o erro procurado, com grau total até $s-e$ por `divide`.

**Alcance.** O grau total usa expansões de Horner recursivas. A igualdade é de funções. O código usa $m+1$ para indicar dimensão positiva. O [§15.1 de Kiltz v1](https://hexagonmath.org/pdf/2612.03048v1#page=24) trabalha com $s>d+e$. O resultado caracteriza a fronteira sintética. A viabilidade da avaliação em um nó excluído, as cotas geométricas e a descida ao anel original ficam em aberto.

**Reprodução offline.** Execute `sh verificar.sh` com Lean 4.30.0-rc2 e Std. O [registro de axiomas](registros/lean.txt) cobre os 44 teoremas. Os controles racionais `controleC`, `controleE` e `controleR` testam, respectivamente, o limite exato de exclusões, $d+e>s$ e $d+e<s$.
