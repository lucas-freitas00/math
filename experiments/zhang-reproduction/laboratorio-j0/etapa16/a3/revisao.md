# Revisão de A4

Não encontrei erro. A4-C requer a identidade complexa para cada solução inteira. A4-E distingue gerar cada fator de gerar o produto. Em A4-R, [Lean](../a4/Seletor.lean) deduz o critério de recorrências assumidas. A ligação dessas hipóteses ao traço é uma demonstração no [texto](../a4/README.md).

**Verificação independente de A4-R.** Escreva $L_j=\operatorname{Tr}(q_a(t)t^j)$. Em séries de Laurent em $X^{-1}$ vale

$$
\sum_{j\ge0}(L_j-f'(a)a^j)X^{-j-1}=-\frac{f(a)f'(X)}{(X-a)f(X)}.
$$

Para o mônico genérico sobre $\mathbb Z[c_1,\ldots,c_n,a]$, passe ao corpo de decomposição de $f$ sobre o corpo de frações. As raízes $r$ são distintas e $a$ é independente. A série de $L_j$ é $\sum_r f(a)/((a-r)(X-r))$. Multiplicando por $X-a$ resulta $f'(a)-f(a)f'(X)/f(X)$ pela derivada do produto. Cada coeficiente da identidade exibida é polinomial inteiro, pela base livre à esquerda e pelo denominador mônico à direita. A injeção inicial permite especializar em qualquer anel comutativo, inclusive com nilpotentes.

Se $f(a)f'(X)$ tem grau $d$ e é não nulo, o primeiro erro ocorre exatamente em $j=n-d$. Se é zero, todos os monômios passam. Isso confirma inclusive a fronteira do grau $n$. No [§8.3 da v1](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex), linhas 1065–1081, a seleção só é usada na especialização com $f(a)=0$. O critério vale para todos os polinômios e não certifica a raiz a partir de um único valor.
