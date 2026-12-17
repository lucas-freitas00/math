# O que vale em um ponto excluído?

Em [Kiltz v1, fonte LaTeX](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex) há três objetos diferentes. O símbolo $\Delta$ reúne exclusões para a avaliação por ramos. A letra $H$ é o denominador estrutural comum de (10.4). O parâmetro $t$ organiza a série. Uma anulação de $\Delta$ não permite concluir, por si só, que $H=0$ ou que a função tem polo.

## Leitura da v1

| Passagem | Consequência que usamos |
|---|---|
| Proposição 9.1 e (10.4) | O traço $R$ é polinomial nas variáveis estruturais, substituídas por $H_i/H$. |
| §12, linhas 1363–1375 e 1406–1426 | Os parâmetros $d_a,\beta_{ac}$ são independentes. As condições de separação são condições auxiliares para os ramos iniciais. |
| §15.1, linhas 1710–1735 e 1745–1752 | Eliminam-se as potências negativas de Laurent. Entre as exclusões estão os parâmetros do toro e $\det G$. Substituem-se os valores projetados antes da eliminação. |
| §15.1, linhas 1785–1792 | O lado escolhido é estritamente maior que a soma dos limites de grau. |
| §15.2, linhas 1800–1819 | Após a separação dos coeficientes de Fourier e o lema 11.1, a identidade com denominadores eliminados vale na família complexa. A igualdade original é deduzida onde $H\ne0$, inclusive fora do aberto de avaliação. |

Essas são premissas da auditoria local. A prova do lema 11.1 e a construção dos certificados de eliminação ficam fora desta rodada. Para evitar ambiguidade na aplicação da [proposição 1](grade.md), elimine as potências negativas em cada condição auxiliar e forme o produto com os fatores explícitos $d_1d_2$ ao final. Os limites de grau devem cobrir essa máscara final e as equações já convertidas em polinômios. Cancelar fatores e manter os mesmos argumentos de divisibilidade requer nova verificação. O teste alternativo pelo determinante exige entradas livres de $G$ e o fator $\det G$ no produto.

## Separar três perguntas

1. **A diferença polinomial é determinada?** Sim, com os limites e a grade da v1. Mesmo quando o lado é igual à soma dos graus totais, os fatores acima bastam. Isso dá unicidade da diferença como função dos parâmetros livres. O sistema inteiro pode ter mais de uma solução em coeficientes.
2. **O original tem valor no ponto?** Onde $H\ne0$ e as demais expressões estão definidas, a substituição em $R$ não precisa da escolha de um ramo. Onde $H=0$, é necessária uma análise local. Se um parâmetro do toro zera, a expressão de Laurent pode sair de seu domínio mesmo que o polinômio obtido após a multiplicação tenha valor.
3. **É possível calcular por aquele ramo?** A existência de um valor não constrói uma ramificação regular. O [lema local](geometria.md) trata o traço de germes regulares quando a fibra inicial é finita. Um denominador que perde a condição de unidade precisa de análise adicional.

## Critério para o quociente

Fixe um ponto $a$ do espaço afim de parâmetros livres sobre um corpo $k$. No anel local $A=k[x_1,\ldots,x_n]_{\mathfrak m_a}$, suponha $c_\nu,H_i,H\in A$, com $H$ não nulo como germe, e $D>0$ um limite de grau estrutural. Escreva

$$
R(B)=\sum_{|\nu|\le D}c_\nu B^\nu,\qquad
P=H^DR(H_i/H)=\sum_\nu c_\nu H^{D-|\nu|}\prod_i H_i^{\nu_i}.
$$

O valor de $P$ existe em $H(a)=0$. Apenas os termos de grau $D$ podem contribuir. O quociente original tem extensão regular precisamente quando $P\in H^DA$. Em particular, $P(a)\ne0$ impede essa extensão onde $H(a)=0$. Já $P(a)=0$ sozinho nada decide.

- Com $H=x$ e $P=y$, as curvas $(x,y)=(t,\lambda t)$ dão todo valor $\lambda$ na origem. Na curva $(t^2,t)$ há polo.
- Com $H=x$, $H_1=1+x(2+y)$, $H_2=1$ e $R=B_1-B_2$, a diferença se estende como $2+y$ apesar dos polos individuais.

Em um único arco admissível, com $H(t)$ não identicamente zero, compare $\operatorname{ord}_tP$ e $D\operatorname{ord}_tH$. Ordem menor no numerador dá polo, igualdade dá o quociente dos coeficientes líderes correspondentes e ordem maior dá zero. Essa distinção também explica por que $H(0)=0$ não é sinônimo de $H(t)\equiv0$.

**Controle de realidade.** Em $\mathbb R$, $x^3/(x^2+y^2)$ tende a zero por todo arco formal admissível centrado na origem. Se $m$ é a menor das ordens de $x,y$, a ordem do denominador é $2m$ e a do numerador é pelo menos $3m$. Mesmo assim, o fator irredutível $x^2+y^2$ não divide $x^3$ no anel local real. O arco complexo $x=t$, $y=it+t^3$ dá denominador $2it^4+t^6$, portanto polo de ordem um. O [programa](conferir.cjs) verifica também 15.624 arcos reais de grau até três com coeficientes de −2 a 2.

O argumento de divisibilidade neste texto se refere ao anel local especificado. Ele não verifica individualmente os normalizadores das seções 13–14, nem permite dividir no anel truncado de entrada. O §15.2 usa outra passagem, por levantamento e redução.

[Voltar ao relatório](README.md)
