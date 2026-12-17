# A4 · Quanto precisa ficar na memória ao mesmo tempo?

**Kiltz v1 dá limites superiores para o pico em bits de trabalho.** O [§1, p. 1](https://hexagonmath.org/pdf/2612.03048v1#page=1) conta tudo que continua armazenado em qualquer prefixo da execução, inclusive chamadas suspensas e bits aleatórios retidos. No caso aleatório, o artigo limita o tempo médio em operações de bits e o espaço em cada execução.

| Hipótese da [v1](https://hexagonmath.org/2612.03048v1) | Teto do pico em bits | Fonte |
|---|---|---|
| Ordem prima $\ell$ fornecida, $Q\in\langle P\rangle$ e limite polinomial fixo para $\log q$ em $\log\ell$ | $2^{O(\sqrt{\log\ell})}$ | Teorema 1.1 |
| Fatoração prima de $\operatorname{ord}(P)$ ou de $\#E(\mathbb F_q)$ fornecida | $2^{O(\sqrt{\log q})}$ | Corolário 1.2, parte determinística |
| Entrada geral, incluindo a fatoração aleatória | $L_q[1/2,1/2]$ em toda execução | Corolário 1.2, parte Las Vegas |

## O que se soma e o que entra pelo máximo

1. **Tabelas simultâneas.** No [apêndice J.3, pp. 53–54](https://hexagonmath.org/pdf/2612.03048v1#page=53) os comprimentos das $g$ tabelas se somam. Para $m_i$ entradas com $b_i$ bits por entrada, a carga útil é $\sum_i m_i b_i$. O produto dos períodos em (J.1) conta combinações de frequências. Os contadores usam $O(X_n)$ bits e o trabalho local de uma frequência cabe em $D_*$. O acumulador também conta. O artigo limita seus bits inteiros pela magnitude das somas parciais e os fracionários pela precisão comum.
2. **Chamadas aninhadas.** O [teorema 3.2, p. 6](https://hexagonmath.org/pdf/2612.03048v1#page=6) admite até $D_*$ bits além da avaliação de uma amostra ativa. No [§15.2, p. 25](https://hexagonmath.org/pdf/2612.03048v1#page=25) a área de cada nó pode ser reutilizada depois de copiar o resultado. Séries, tabelas e sistema inteiro continuam na conta. Nos [§§23.2](https://hexagonmath.org/pdf/2612.03048v1#page=37) e [23.5](https://hexagonmath.org/pdf/2612.03048v1#page=39) podem coexistir dados auxiliares, chamada externa suspensa, uma interna e sua amostra. A expressão $T+D_*(T+D_*^2)$ limita o **tempo**.
3. **Fases sucessivas.** O [§22, pp. 34–35](https://hexagonmath.org/pdf/2612.03048v1#page=35) usa o limite de [Lenstra e Pomerance, p. 509, observação após o teorema 10.3](https://community.ams.org/journals/jams/1992-05-03/S0894-0347-1992-1137100-0/S0894-0347-1992-1137100-0.pdf#page=27) para uma tentativa de fatoração. O texto prevê reuso entre tentativas e liberação antes da fase seguinte. Portanto, com $R$ bits retidos e tetos temporários $F$ e $C$, o pico é no máximo $R+\max(F,C)$. O termo $L_q[1/2,1/2]$ vem de $F$. Os dados retidos custam $(\log q)^{O(1)}$ bits.

**Checagem da escala.** O [§1.3, p. 3](https://hexagonmath.org/pdf/2612.03048v1#page=3) fixa $n=3+\lceil\log_2\ell\rceil$, $X_n=\sqrt{n\log_2 n}$ e permite constantes distintas em $D_*=2^{O(\sqrt n)}$. Para um número fixo $k$ de blocos com tetos uniformes $2^{c_i\sqrt n}$, o logaritmo binário da soma é no máximo $\log_2 k+\sqrt n\max_i c_i$. Para o produto é $\sqrt n\sum_i c_i$. Ambos são $o(X_n)$. Assim, a classe assintótica sozinha não distingue uma soma de um produto desses tetos. A simultaneidade requer conferir o texto.

O §1 define $L_q[1/2,c]=\exp((c+o(1))\sqrt{\ln q\,\ln\ln q})$. Como $\ln(2^{C\sqrt{\ln q}})/\sqrt{\ln q\,\ln\ln q}=C\ln 2/\sqrt{\ln\ln q}\to0$, o teto determinístico tem coeficiente zero nessa escala. A fase adicional admite coeficiente $1/2$. As constantes ocultas impedem prever uma quantidade de RAM para uma entrada fixa.

## O que seria um piso

Um registro de largura fixa que deva distinguir $A^{r^2}$ matrizes arbitrárias precisa de pelo menos $\lceil r^2\log_2 A\rceil$ bits, por contagem dos códigos. Seria preciso provar que todos esses estados são possíveis e precisam ser distinguíveis ao mesmo tempo. Na [etapa 15](../../etapa15/custos.md), contar posições de um menor denso ou marcações de uma enumeração não demonstra isso. O limite $3D$ ali supõe três blocos já contabilizados com um teto comum.

A [etapa 13](../../etapa13/README.md) mediu a diferença de dois vetores, $(794\,388-7\,956)\times8=6\,291\,456$ bits. A [etapa 16](../../etapa16/README.md) mediu picos residentes de processos em outro ensaio. Cada medida vale para seu objeto. Nenhuma determina o pico de trabalho da v1.

## Controle independente em 729 trajetórias

Um bit permanece guardado. Liberamos os $F$ bits da primeira fase antes de reservar $O$ bits. Esse estado fica suspenso durante duas chamadas sucessivas, cada uma com $I_j$ bits e $U_j$ bits auxiliares simultâneos. Os blocos simultâneos ocupam posições distintas e cada chamada libera seus blocos ao terminar. Variamos os seis tamanhos em $\{0,1,2\}$. O pico exato é

$$
1+\max(F,O+I_1+U_1,O+I_2+U_2).
$$

Com $F=2$, $O=1$ e pares $(2,0),(0,2)$, o pico é 4 bits. Somar todas as reservas dá 8. Ignorar o estado suspenso nas chamadas dá 3. Somar os máximos separados de $I$ e $U$ dá um teto de 6. Se os $F$ bits permanecessem até o fim, o pico real passaria a 6.

| Desvio em relação ao pico | Previsão | Observado |
|---|---:|---:|
| Somar todas as reservas superestima | 676 | 676 |
| Ignorar o estado suspenso subestima | 472 | 472 |
| Somar máximos separados superestima | 160 | 160 |

Há uma conferência por contagem. Escreva $M=\max_j(I_j+U_j)$.

1. Somar tudo acerta se $F=0$ e pelo menos uma chamada usa zero bits locais, ou se $F>0$ e $O=M=0$. São $3(9+9-1)+2=53$ acertos. Sobram $729-53=676$ excessos.
2. Ignorar a suspensão dá um valor menor se $O,M>0$ e $O+M>F$. Há $9^2-1=80$ escolhas com $M>0$ e $9^2-3^2=72$ com $M>1$. Para $O=1$ são $2\cdot80+72$ erros e para $O=2$ são $3\cdot80$, total de 472.
3. Para superestimar com máximos separados, eles precisam vir de chamadas opostas, sem empate. Há $2\binom{3}{2}^2=18$ escolhas e nove pares $(F,O)$. Só em dois casos $F$ encobre o excesso, com $F=2$, $O=0$ e pares $(1,0),(0,1)$ em qualquer ordem. Sobram $18\cdot9-2=160$.

Execute `sh verificar.sh` nesta pasta. O [verificador](verificar.sh) compara o saldo após cada reserva e liberação com a fórmula, usando apenas o shell POSIX. O ensaio verifica a contabilidade de memória. A validade das estimativas individuais da v1 permanece como hipótese.
