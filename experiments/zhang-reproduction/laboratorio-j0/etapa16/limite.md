# Quando o custo comum impede um ganho de dez vezes

**No modelo de produtos da [etapa 13](../etapa13/README.md), com pelo menos $K+1$ nós, a geração integral deixa a razão sempre abaixo de 2.** Cobrar um nono da geração de cada rota já exclui 10× para todos os tamanhos do modelo. Essa é a menor fração racional que dá essa garantia uniforme. A [prova em Lean](Limite.lean) é posterior ao teste de A5-C e fica fora do placar.

## Por que os três percentuais são diferentes

| Fração do trabalho de geração cobrada a cada rota | O que podemos afirmar |
|---|---|
| 5% | A [previsão inicial](a5/pre.md) falhou. Das 66 linhas, uma ainda daria 12,077× em produtos. |
| $7025/98304$ ou aproximadamente 7,1462% | Limiar para **essas 66 linhas**. Na igualdade uma linha ainda dá 10×. Acima dela nenhuma dá. |
| $1/9$ ou aproximadamente 11,1111% | Limiar para **todos os tamanhos** com $N\ge K+1$. Na igualdade, todas as razões ficam estritamente abaixo de 10. |

A projeção altera a forma de acumular uma tabela. Gerar os dados da tabela custa o mesmo nas duas rotas. Essa parcela comum puxa o quociente dos custos para perto de um. Os percentuais acima multiplicam **apenas a geração**. Eles não representam frações do tempo total.

## Prova para qualquer meta inteira

Ponha $\ell=K+1$, $n=N\ge\ell\ge1$, $m=M$ e $c\ge0$ para a preparação comum fora da geração. As quantidades são inteiras não negativas. Multiplicando as duas contagens por $b>0$ para reter a fração $a/b$ da geração, obtemos

$$
\begin{aligned}
T &= a n(n-1)m + b\big[c+(n+1)\ell m\big],\\
P &= a n(n-1)m + b\big[c+n(\ell+m)\big].
\end{aligned}
$$

Para uma meta inteira $G\ge2$, se $(G-1)a\ge b$ então

$$
\begin{aligned}
GP-T &= b\big[(G-1)c+Gn\ell\big]\\
&\quad +m\big[((G-1)a-b)n(n-1)+b(G-2)n+b(n+1)(n-\ell)\big] > 0 .
\end{aligned}
$$

A primeira parcela é positiva e as demais são não negativas. Em Lean, `superior` usa $g=G-2$ e `dois` e `dez` especializam a desigualdade. Com a carga integral, a etapa 13 já dava a cota mais forte de 1,5× quando $n\ge2\ell$. A cota de 2× cobre também $\ell\le n<2\ell$.

**A fronteira uniforme é exata nesse modelo.** Quando $(G-1)a<b$, faça $n=\ell=b(G-2)+2$. Para qualquer preparação $c(n)$ independente de $m$, seja $w=b[(G-1)c(n)+Gn^2]$ e tome $m=w+1$. Agora

$$
T-GP=mn\big[(b-(G-1)a)(n-1)-b(G-2)\big]-w>0.
$$

O colchete é pelo menos um. Isso prova `testemunha`. A construção mostra por que a garantia uniforme acaba nesse ponto. Não há afirmação de que esses tamanhos apareçam em uma execução real. O resultado é sobre duas fórmulas de custo. Nenhuma das duas constitui um limite inferior para outras técnicas.

[Certificado de dependências](registros/limite.txt) · [Contas finitas](a5/limites.csv) · [Revisão por busca binária](a6/revisao.md)
