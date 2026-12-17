# A3 · Pré-registro da etapa 16

O domínio é a representação formal das translações de §§17–19. Tomo um primo $l>3$, $F=\mathbb F_l$, $G=(\mathbb Z/l^2)^4$, redução $x\mapsto\bar x$ e um anel comutativo não nulo $R$ com $l$ invertível e $\zeta^l=1$ tal que $1-\zeta^i$ é unidade para $1\le i<l$. Na base $e_x$ de $R[G]$, $X_a$ soma $a$ ao índice e $Z_b$ multiplica por $\zeta^{-b\cdot\bar x}$ para $b\in F^4$. Escrevo $E_y=\sum_{\bar x=y}e_x$, $S_W=\sum_{y\in W}E_y$ e $L_W=\{x\mid\bar x\in W\}$. O parâmetro $1/2$ de um expoente é tomado em $F$.

## A3-C · Conservadora

Para toda reta ou plano $W\subset F^4$, a média de $X_a Z_b$ sobre $L_W\times W^\perp$ é o projetor de imagem livre de posto um gerada por $S_W$, inclusive após mudança de base não nula. Em cada $e_x$ deve dar $|L_W|^{-1} S_W$ se $\bar x\in W$ e zero fora. Refuta-se por divergência da fórmula em uma coluna ou perda do posto sob as hipóteses. Testar também uma redução de característica dois.

## A3-E · Experimental

Fixe uma reta isotrópica $U$ e $s\in F^\times$. No módulo gerado pelos $E_y$ tome $A_s(w)=\zeta^{-s(w\cdot w)/2} X_w Z_{sw}$. A igualdade $A_s(2kv)S_U=X_{2kv}S_U$ para todo $k$ equivale simultaneamente a $v\cdot v=0$ e $v\in U^\perp$. A comparação só em $E_0$ pode perder uma dessas condições. Testar todos os $v$ em exemplos pequenos, incluindo $v$ fora do plano. Uma discordância entre as duas classificações ou a impossibilidade desse contraste refuta a hipótese correspondente.

## A3-R · Radical

Substitua $s$ na translação por quatro fases independentes $D=\operatorname{diag}(s_i)$, com expoente $-w^tDw/2$ e índice de $Z$ igual a $Dw$. Seja $U=\langle u\rangle\subset V=\langle u,v\rangle=V^\perp$. A igualdade de cada soma intermediária $\sum_j A_D(ju+kv)E_0=X_{kv}S_U$ para todo $k$ deve valer exatamente para $l^{c}$ escolhas de $D$. Aqui $c$ é o número de componentes do grafo da matriz geradora sistemática $[I_2\mid B]$, ligando pivô e coluna livre em cada entrada não nula de $B$. Prevejo que as fases podem diferir apenas entre componentes, mesmo se todas as coordenadas aparecem. Refuta-se por divergência de conjuntos ou contagem. Incluir planos conectado e desconectado e mudar a base do plano.

Os testes são finitos e usam apenas módulos abstratos. A descida de fibrados, a realização geométrica e a validação global do artigo ficam fora do critério.
