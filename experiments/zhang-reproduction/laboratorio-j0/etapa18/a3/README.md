# A3 · O que a interpolação muda na cota de tempo

**A grade do §15.1 afeta quantos valores precisam ser obtidos. Mantidas as outras estimativas de Kiltz v1, reduzir o lado em uma unidade preserva o coeficiente 2 do limite superior.** Os fatores principais desse limite são a contagem de frequências e a de grupos de intervalos. Cada um contribui com metade do termo principal no logaritmo do majorante. A fração do tempo de execução gasta em cada fase permanece desconhecida.

## De onde vem o 2

Em [Kiltz v1, §1.3, (1.2)](https://hexagonmath.org/pdf/2612.03048v1#page=3), sejam $n=3+\lceil\log_2\ell\rceil$, $\lambda=\log_2 n$, $X_n=\sqrt{n\lambda}$ e $D_*=2^{O(\sqrt n)}$. O símbolo $D_*$ pode representar fatores distintos a cada ocorrência. Um produto de um número **fixo** desses fatores ainda tem logaritmo $o(X_n)$.

| Dependência de Kiltz v1 | Contribuição para a cota |
|---|---|
| [§2, (2.1)](https://hexagonmath.org/pdf/2612.03048v1#page=4) | $d\sim2\sqrt{n/\lambda}$, $g=O(\sqrt{\lambda})$, $\log_2Y=n/d+O(\sqrt n)$. |
| [Ap. J.1, (J.1)](https://hexagonmath.org/pdf/2612.03048v1#page=53) | As tabelas de frequências dão $N_f\le D_*Y^2$. A multiplicação por $n^{O(g)}$ custa $O((\log n)^{3/2})$ no logaritmo. |
| [Ap. C, (C.3)](https://hexagonmath.org/pdf/2612.03048v1#page=43) e [J.2](https://hexagonmath.org/pdf/2612.03048v1#page=53) | Os intervalos dão $N_G=\prod_i(1+2J_i)\le D_*n^{d/2}$. Os apêndices C–I limitam a $D_*$ o trabalho por grupo, com precisão polinomial e posto $O(\sqrt n)$. |
| [§§14.3–15.2](https://hexagonmath.org/pdf/2612.03048v1#page=23) | A interpolação em $t$ usa $D_2+1$ nós. A grade estrutural tem um número fixo de eixos. Graus, número de pontos, dimensões do sistema inteiro e tamanho de suas entradas em bits ficam em $D_*$. |
| [Teorema 3.2](https://hexagonmath.org/pdf/2612.03048v1#page=6) e [§23.5](https://hexagonmath.org/pdf/2612.03048v1#page=39) | Sob as condições de coerência e precisão, cada soma faz até $D_*$ pedidos de amostras. O custo de uma amostra inicial é limitado por $D_*$. |

**Conta.** Para os grupos, a base elevada a $d$ em (C.3) é $O(\sqrt{n\lambda})$ pois os comprimentos são limitados por $Y$. O fator extra no logaritmo é $O(d\log\log n)=O(\sqrt n)$. Os nós de cada uma das interpolações dos apêndices C e D são compartilhados pelos $d$ intervalos. Um conjunto de $m$ nós contribui com $m$ escolhas. Usar $m^d$ cobraria escolhas independentes. Essa distinção importa porque, para $m=n^a$ com $a>0$ fixo, $d\log_2 m\sim 2aX_n$.

O [Lema 2.1, (2.4)](https://hexagonmath.org/pdf/2612.03048v1#page=5) usa o majorante $T=D_*Y^2n^{d/2}$. Tomando um mesmo teto $D\ge1$ da classe $D_*$ para os pedidos e custos auxiliares, a composição do §23.5 custa até $T+D(T+D^2)$. A quantidade de repetições externas é polinomial. Assim, por [(J.2)](https://hexagonmath.org/pdf/2612.03048v1#page=54),

$$
\log_2 T_{\rm total}\le
\frac{2n}{d}+\frac d2\lambda+O(\sqrt n)
=(1+o(1))X_n+(1+o(1))X_n=(2+o(1))X_n.
$$

A conversão usa $(\ln 2)X_n\sim\sqrt{\ln\ell\,\ln\ln\ell}$. Esta auditoria confere a implicação entre as estimativas. A construção das amostras, a regularidade, as estimativas de precisão e o custo das somas numéricas continuam como premissas do artigo.

## O efeito local da grade

A [etapa 16](../../etapa16/a6/README.md) caracterizou a possível ambiguidade em $s=h+e$, para grau total da diferença até $h>0$ e grau da máscara até $e>0$. A [etapa 17](../../etapa17/grade.md) descartou essa ambiguidade sob hipóteses adicionais, incluindo dois fatores de coordenadas após eliminar as potências negativas de Laurent. O lado mínimo prescrito no [§15.1](https://hexagonmath.org/pdf/2612.03048v1#page=24) é $s+1$. Se houver unicidade já em $s$, a razão entre as cardinalidades das grades completas é $(1+1/s)^r$ em $r$ eixos. O “1” da tabela do [§1.1](https://hexagonmath.org/pdf/2612.03048v1#page=2) omite fatores $D_*$. Ele permite muitas avaliações estruturais.

**Quantos pontos passam pela máscara?** Seja $S$ um conjunto de $s$ elementos distintos de um corpo. Denote por $G_s$ a quantidade de pontos de $S^r$ onde um polinômio não nulo $\Delta$ de grau total até $e\le s$ não zera. Escreva $h=s-e$. Vale $G_s\ge h s^{r-1}$. Se $r\ge 2$ e $\Delta=x_1x_2 A$, há a cota exata

$$
G_s\ge(h+1)(s-1)s^{r-2}.
$$

**Prova.** Em eixos de tamanho mínimo $b$, a fração de zeros de um polinômio não nulo de grau total até $k$ é no máximo $k/b$. De fato, se o grau no último eixo é $j$, seu coeficiente líder zera em fração até $(k-j)/b$ por indução. Nas demais fibras há no máximo $j$ raízes. Aplicar a estimativa diretamente dá a primeira cota. Para a segunda, retire o zero dos dois primeiros eixos se estiver presente. Restam pelo menos $(s-1)^2s^{r-2}$ pontos. A fração onde $A$ não zera é pelo menos $1-(e-2)/(s-1)$. O produto dá a fórmula, inclusive para $h=0$.

A igualdade é atingida sobre os racionais em $S=\{0,\ldots,s-1\}$ por $\Delta=x_1x_2\prod_{j=1}^{e-2}(x_1-j)$. Ao acrescentar $s$ mantendo a mesma máscara, há $(h+2)s(s+1)^{r-2}$ pontos aceitos. Para $r=2$ e $h=1$, a razão é $3s/[2(s-1)]\to 3/2$, embora a razão das grades completas tenda a 1. É uma família sintética.

Em grades aninhadas com a mesma máscara, $0\le G_{s+1}-G_s\le(s+1)^r-s^r$. Com os dois fatores de coordenadas, segue que

$$
1\le\frac{G_{s+1}}{G_s}\le
1+\frac{(s+1)^r-s^r}{(h+1)(s-1)s^{r-2}}.
$$

Para $r$ fixo, essa razão fica limitada e tende a um se $h$ cresce sem limite. Nenhuma dessas contagens determina o custo de avaliar cada ponto ou de resolver o sistema.

## Comparação e alcance

- [Kiltz v1, Teorema 1.1 e Corolário 1.2](https://hexagonmath.org/pdf/2612.03048v1#page=1) enuncia $L_\ell[1/2,2]$ em operações de bits no pior caso determinístico para ordem prima conhecida, pertinência ao subgrupo e $\log q$ limitado por um polinômio fixo em $\log\ell$. Para entradas gerais, $L_q[1/2,2]$ é em esperança no caso Las Vegas. O pior caso determinístico tem essa cota com a fatoração prima da ordem do ponto ou do grupo fornecida.
- [Zhang v1, §10.5, (10.5)](https://hexagonmath.org/pdf/2612.02490v1#page=31) inclui $D_*(Y^{10}+Y^6n^{d/2})$ no modelo determinístico de fita única, com $n$ medindo $q$. Os coeficientes no logaritmo dos dois termos são $10/\sqrt{12}$ e $\sqrt{12}$ na escolha publicada. O segundo domina esse majorante. O [Teorema 1.2](https://hexagonmath.org/pdf/2612.02490v1#page=1) dá a constante explícita por análise matemática. O Teorema 1.1 formalizado trata outra construção com constante existencial.
- Os tempos registrados na [etapa 16](../../etapa16/README.md) vêm de uma tarefa sintética. A [etapa 17](../../etapa17/README.md) testou identidades finitas. Os valores 2 e $\sqrt{12}$ pertencem a expoentes de limites superiores. Sua razão não fornece um ganho medido ou uma comparação de tempos para entradas fixas.

## Verificação offline

Execute `sh verificar.sh` nesta pasta com Python 3.8 ou posterior, sem pacotes adicionais. As [previsões](pre.md) são testadas por [enumeração independente](verificar.sh). Em 252 árvores, 144 diferenciaram as contagens de nós compartilhados e independentes. Foram verificadas 15.624 combinações sobre $\mathbb F_5$ com 3.906 classes de polinômios não nulos de grau até dois, com ou sem fator $xy$, em duas grades aninhadas possíveis. Em 17 casos com o fator, houve igualdade na cota. As 84 escolhas inteiras da família explícita atingiram a igualdade. O teste conta objetos abstratos e não mede tempo.
