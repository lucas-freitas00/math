# O que o Lean garante sobre as cadeias

**Uma cadeia válida devolve exatamente a potência pedida.** O [arquivo Lean](Cadeias.lean) separa a correção da avaliação, a possibilidade de reutilizar uma potência em dois ramos e a contagem de multiplicações. A escolha da cadeia e o custo de guardar resultados intermediários são questões adicionais.

## Validade e avaliação

Cada passo $(a,b)$ lê os expoentes $a,b$ já disponíveis e acrescenta $a+b$. A tabela de expoentes começa em $\{1\}$ e a potência inicial é $U$. A função `valida` verifica a disponibilidade dos operandos **antes** de inserir cada soma e a presença do expoente desejado no final. Admite também passos repetidos ou fora da ordem crescente. Não aceita operandos futuros.

A função `executar` atualiza a posição $a+b$ com o produto dos valores nas posições $a$ e $b$. O teorema `invariante` mostra por indução que a tabela continua correta nos expoentes disponíveis. O passo usa $U^a U^b=U^{a+b}$. O teorema `resultado` especializa a prova para uma única potência inicial. A prova vale em um semianel, inclusive quando o produto representa multiplicação de séries truncadas.

Se a tabela inicial só contém expoentes até $M$, uma cadeia de comprimento $L$ atinge no máximo $2^LM$, pois cada soma no máximo dobra o maior expoente. Os teoremas `limite` e `duplicacoes` dão esse limite e o caso $M=1$.

| Expoente | Valores disponíveis após cada passo, em ordem de criação | Passos | Garantia no Lean |
|---:|---|---:|---|
| 79 | 2, 3, 4, 7, 11, 18, 36, 43, 79 | 9 | Validade e comprimento |
| 80 | 2, 4, 5, 10, 20, 40, 80 | 7 | Validade, comprimento e mínimo global |

O teorema `exemplos` verifica os pares concretos das duas cadeias. Para 80, o teorema `minimo80` exclui qualquer cadeia de até seis passos porque $2^6=64$. Para 79, o mesmo argumento só garante sete passos. A exclusão de cadeias de sete ou oito passos depende da [busca exata](otimas.md).

## Uma única potência para dois ramos

A [família da etapa 9](../etapa9/matematica.md) usa $U=(2Y_1+L_1)M+\delta A$, independente de $Y_3$. Assim, as duas escolhas de $Y_3$ com o mesmo par $(Y_1,Y_2)$ podem compartilhar $U^s$ mesmo quando os demais fatores divergem. Denote a projeção binária por $P_w(x,y)=y+w(x-y)$.

Os teoremas `fator`, `ordem` e `par` trabalham em um anel comutativo. Para pesos fixos $u,v,w$ e fator comum $z$, provam as identidades

$$
\begin{aligned}
P_w(zx,zy)&=z P_w(x,y),\\
P_u(P_v(a,b),P_v(c,d))&=P_v(P_u(a,c),P_u(b,d)).
\end{aligned}
$$

Em particular, a projeção do terceiro par de ordenadas pode ser antecipada quando os pesos de cada coluna independem dos ramos das outras. Com uma cadeia válida, seu resultado substitui $z=U^s$ na primeira identidade. Extrair um fator exigiria outra justificativa se ele variasse entre os ramos projetados. A prova não supõe que uma projeção preserve produtos em geral.

## Quantidade de produtos

Para um corte $f$, seja $T=(f+1)(f+2)/2$ a [contagem densa por convolução](../etapa8/custo-lean.md). Escreva $b$ para o restante do trabalho. Se cada passo custa $T$, o modelo `custo` soma $b+rLT$ para $r$ execuções de uma cadeia de comprimento $L$.

- `quatro_pares` mostra que passar de oito execuções para quatro poupa $4LT$.
- `conjunta` compara oito execuções de comprimento $L+k$ com quatro de comprimento $L$. A economia é $(4L+8k)T$.
- `diferenca` demonstra que, se as duas rotas recebem a mesma parcela adicional, a diferença absoluta entre elas se conserva.

Aplicando apenas os dois ajustes, com os demais produtos inalterados, obtemos as seguintes previsões por trio.

| $f$ | $s$ | $T$ | Execuções × passos antes | Depois | Produtos poupados |
|---:|---:|---:|---:|---:|---:|
| 320 | 79 | 51.681 | 8 × 10 | 4 × 9 | 2.273.964 |
| 324 | 80 | 52.975 | 8 × 7 | 4 × 7 | 1.483.300 |

A [diferença de 1.119.714 produtos](../etapa9/escala.md) entre esses dois graus passa assim a 329.050. A conta considera exclusivamente as potências. Economias adicionais ao mudar a ordem das projeções ou reutilizar outros produtos precisam de contagem própria.

## Reprodução e alcance

Dentro de `laboratorio-j0/lean`, execute

~~~sh
lean -j2 -DwarningAsError=true ../etapa10/Cadeias.lean
~~~

As 12 declarações listam seus axiomas com `#print axioms`. O arquivo usa apenas Std. A tabela formal não libera temporários e não modela as instruções do C++, a busca de cadeias mínimas, o tempo ou a memória da máquina.
