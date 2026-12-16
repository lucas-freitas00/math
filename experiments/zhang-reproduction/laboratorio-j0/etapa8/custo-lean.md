# Quanto se economiza em uma convolução densa?

**Um corte de grau menor reduz o número de produtos de coeficientes. O crescimento continua quadrático em $r$ por convolução.** Essa conclusão vale para o modelo escolar denso, no qual cada par de índices admissível custa um produto, inclusive quando algum coeficiente é zero.

## Origem dos três cortes

A [etapa 7](../etapa7/potencias.md) obteve $W=B/\delta$ e $UB^2=\delta^2P_2$, com $U=W_{(2,-1,0)}$, $W=W_{(1,1,-1)}$ e $\delta=x_2-x_1$. Escreva $F_r=(UW^2)^r$. O [fator comum de três colunas](../etapa6/interpolacao.md) tem $D=\delta R$, com $\deg D\le15$ e $\deg R\le14$. Os pesos de $U,B,P_2$ são no máximo $4,3,8$. A redução das potências das ordenadas e a projeção linear preservam a cota de grau fornecida pelo peso. Primeiro forma-se o produto na álgebra da família, depois se projetam as ordenadas.

| Multiplicador de $F_r$ | Expressão antes da projeção | Justificativa de $g$ para o corte $K=gr$ |
|---|---|---:|
| $D^{2r}$ | $(R^2UB^2)^r$ | $2\cdot14+4+2\cdot3=38$ |
| $\delta^{2r}$ | $(UB^2)^r$ | $4+2\cdot3=10$ |
| $1$ | $P_2^r$ | $8$ |

Os cortes são suficientes para esses polinômios projetados. O grau observado pode ser menor. A primeira linha usa um fator comum específico da experiência. O artigo de Zhang usa um expoente geral e também impõe outras condições ao corte. A conta aqui não atribui o grau $38r$ ao algoritmo completo.

## O que foi provado em Lean

O arquivo [Custo.lean](Custo.lean) recebe $g,r$ como parâmetros naturais. Uma série até o grau $K$ ocupa $N=gr+1$ células. Os lemas `cobertura` e `sem_repeticao` verificam que a lista de pares contém exatamente uma vez cada $(i,j)$ de índices não negativos com $i+j<N$. Assim `contagem`, `exato` e `polinomio` dão

$$
C_g(r)=\frac{N(N+1)}2
       =\frac{g^2r^2+3gr+2}2.
$$

Para $r\ge1$, o lema `escalas` verifica $gr\le N\le(g+1)r$ e

$$
g^2r^2\le 2C_g(r)\le(g+1)(g+2)r^2.
$$

Logo, para $g>0$ fixo, o armazenamento de **uma série** é $\Theta(r)$ e o número de produtos de **uma convolução** é $\Theta(r^2)$. A lista de pares define a contagem em Lean. O custo de materializar essa lista não entra no armazenamento da série.

| $g$ | Produtos por convolução, pelo lema `perfis` | $r=1$ | $r=8$ |
|---:|---:|---:|---:|
| 38 | $722r^2+57r+1$ | 780 | 46.665 |
| 10 | $50r^2+15r+1$ | 66 | 3.321 |
| 8 | $32r^2+12r+1$ | 45 | 2.145 |

## Quando o ganho pode desaparecer

Para cortes $ar$ e $br$, $a>b>0$, a diferença exata verificada em `diferenca` é $(a-b)r((a+b)r+3)/2$. Suponha que as duas versões realizem o mesmo número $k>0$ de convoluções e paguem um custo externo comum $e\ge0$, em unidades de produto. O lema `razao` prova, por multiplicação cruzada,

$$
\frac{e+kC_a(r)}{e+kC_b(r)}<\frac{a^2}{b^2}.
$$

Para $38$ e $8$ esse teto é $22{,}5625$. Para $10$ e $8$ é $1{,}5625$. Os tetos comparam quantidades de produtos equivalentes sob as hipóteses indicadas. Uma implementação pode ter números distintos de convoluções, usar multiplicações esparsas ou pagar custos diferentes de preparação. A razão entre tempos medidos depende desses fatores.

Se também for obrigatório conservar pelo menos o grau $f$, passa-se a usar $K=\max(gr,f)$. Para $r>0$ e $a>b$, o lema `piso` prova que as duas contagens são iguais **se e somente se** $f\ge ar$. Por exemplo, com $r=8$ e $f=80$, os cortes de 10 e 8 resultam ambos em 3.321 produtos.

## Conferência

Na pasta `laboratorio-j0/lean`, execute `lean -j2 -DwarningAsError=true ../etapa8/Custo.lean`. O arquivo usa apenas Std e imprime os axiomas dos dez teoremas públicos. As hipóteses algébricas das etapas anteriores, o tempo de execução, os bytes por célula e a quantidade de multiplicações exigidas pelo método completo ficam fora dessa prova.
