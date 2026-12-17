# Revisão independente de A1

Não encontrei erro na [prova de A1](../a1/README.md). A inversibilidade de $P$ preserva todos os ideais $t^hA$. Assim a passagem para $B^k$ não requer aditividade da ordem na base livre.

**Recorrência.** Extraindo o termo em $XY$ de $(Y-X)^{2n}$, obtive $2D_n=\sum_{j=0}^{n-1}\binom{2n}{2j+1}a^j b^{n-1-j}$. Comparei polinômios completos com a recorrência, para $a=x+t$, $b=y$, todos os pares distintos em $\mathbb F_p$, $p=3,11,13$, $1\le n\le52$. Houve 14.144 igualdades. Com $xy\ne0$, desde o primeiro zero na origem inclusive, conferi 10.724 ordens pela regra dos múltiplos, com 104 aumentos em relação à primeira ordem positiva.

**Grafos.** Para $a_i=1$ e $m_{ij}=0$, substituí $X_i=u\epsilon_i$, $t=u^2$. Tomei $I$ com os primeiros $v$ ou $v-1$ vértices, escolhendo $|I|\equiv e\pmod2$. Por ortogonalidade dos sinais, o coeficiente de $t^{(e-|I|)/2}X_I$ vale

$$
2^{-v}\sum_{\epsilon\in\{\pm1\}^v}\prod_{i\in I}\epsilon_i\prod_{ij\in E}(\epsilon_j-\epsilon_i).
$$

Nos grafos simples conexos rotulados de 2 a 6 vértices, a soma normalizada teve módulo $2^{e-v+1}$ nos 3.249 bipartidos e zero nos 24.226 restantes. Conferi a bipartição por busca em largura. Só colorações próprias contribuem. No caso conexo bipartido há duas, com o mesmo sinal pela escolha de $I$.

Esse controle cobre a especialização uniforme. Para constantes positivas distintas, o argumento de A1 mantém o sinal comum em cada monômio de paridade fixada. Escolher deslocamentos preservando essa paridade requer pelo menos dois e eleva a ordem. A quantificação universal do critério é essencial.
