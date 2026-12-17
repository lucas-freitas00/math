# Revisão independente de A6

**A fronteira vale para toda dimensão positiva nas hipóteses declaradas.** Recompilei [Fronteira.lean](../a6/Fronteira.lean) com avisos como erros. Em `limite`, `determina`, `suporte`, `separa` e `fronteira`, o Lean 4.30.0-rc2 lista apenas `propext`, `Classical.choice` e `Quot.sound`.

O índice natural $m$ no enunciado representa dimensão $m+1$. A indução de `perfil` começa no ponto único. Para última variável de grau efetivo $k$, o coeficiente dominante tem grau até $e-k$. Em dimensão $r\ge2$, a contagem por fatias dá no máximo $es^{r-1}-k(e-k)s^{r-2}$ zeros. Saturar a cota exige $k=0$ ou $k=e$. O primeiro caso desce uma dimensão. No segundo, o coeficiente dominante é constante não nulo e cada fibra contém $e$ zeros.

Dividir $\prod_{t\in S}(y-t)$ pela máscara na última variável $y$ produz um quociente de grau total até $d=s-e$. O resto de grau menor que $e$ na última variável se anula em toda fibra da grade. Assim o quociente é invisível. A necessidade vem da cobertura pelos dois conjuntos de zeros. A igualdade também obriga a disjunção na grade e justifica uma só avaliação adicional.

Conferi uma subgrade própria de $\mathbb F_5$ em dimensão quatro. Com $S=\{1,2,3,4\}$, $\Delta=x_1^2-x_3^2$ e $F=x_1^2+x_3^2$, a enumeração dos 256 nós deu 128 zeros de cada função sem interseção. Trocando 4 por 0, a máscara tem só 96 zeros e 96 nós ficam descobertos pelo par.

O código formaliza funções de grau total representadas por Horner e igualdade funcional. A tradução de uma representação polinomial externa e a aplicação geométrica permanecem fora desse certificado.
