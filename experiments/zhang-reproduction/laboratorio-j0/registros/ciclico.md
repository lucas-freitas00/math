# Quando a hipótese cíclica acerta por acaso?

Na família do laboratório ($j=0$, $p$ primo e $p\equiv7\pmod{12}$), tome $s=1$ na base e $s=-1$ na torção. Escreva $\pi=A+B\phi$, $N=p+1-st$, $m=p-1$ e $d=\gcd(A-s,B)$. **A contagem cíclica é exata se e somente se $d^2\gcd(d,3)\mid m$.**

## Demonstração

Como $A\equiv s$ e $B\equiv0\pmod d$, a norma $p=A^2-AB+B^2$ dá $d\mid m$. Ponha $g=\gcd(N,m)$ e $h=\gcd(d,N/g)$. Seja $C_s$ o número de pontos afins onde os conjugados coincidem. A forma de Smith $(d,N/d)$ dá, incluindo o ponto no infinito,

$$
C_s+1=d\gcd(N/d,m)=\gcd(N,dm)=gh,
$$

pois $N/g$ e $m/g$ são coprimos. A hipótese cíclica prevê $g-1$ pontos afins. Faltam $g(h-1)$ pontos nessa previsão. O acerto ocorre exatamente quando $h=1$, ou seja, quando $v_\ell(m)\ge v_\ell(N)$ para todo primo $\ell\mid d$.

Como $d^2\mid N$, o acerto exige $d^2\mid m$. Suponha então $d^2\mid m$. Nesta família $p\equiv7\pmod{12}$, logo $4\nmid m$ e $d$ é ímpar. Escreva $u=(A-s)/d$, $b=B/d$ e $T=2u-b$. As identidades

$$
m=N+sdT,\qquad 4N/d^2=T^2+3b^2
$$

dão $d\mid T$. Para todo primo $\ell\mid d$, temos $\ell\nmid b$, pois do contrário $\ell$ dividiria também $u$, contra $\gcd(u,b)=1$. Assim $v_\ell(N/d^2)=0$ para $\ell\ne3$. Se $3\mid d$, então $9\mid T^2$ e $v_3(3b^2)=1$, logo $v_3(N/d^2)=1$. Isso explica o fator extra $\gcd(d,3)$.

## Verificação nos registros

Cada campo contribui com dois grupos. Quando $d=1$, o grupo é cíclico e o acerto é garantido. Conferimos os dois critérios de acerto com as contagens afins observadas em cada grupo.

| Faixa de $p$ | Grupos | Cíclicos | Acertos com $d>1$ | Erros com $d>1$ |
| --- | ---: | ---: | ---: | ---: |
| 131–4095 | 270 | 126 | 3 | 141 |
| 4096–8191 | 228 | 128 | 4 | 96 |
| **Total** | 498 | 254 | 7 | 237 |

Em 13 dos 237 erros, $d^2\mid m$. Nesses casos faltou um fator 3 em $m$.

### Exemplos

**Acertar a contagem não prova que o grupo é cíclico.** Para $d=3$, por exemplo, é preciso que $27\mid m$. A tabela reúne todos os acertos com $d>1$ e, quando disponível, o primeiro erro em ordem de $p$ com o mesmo par $(N,d)$. As duas últimas colunas excluem o ponto no infinito.

| $p$ | Grupo | $N$ | $d$ | $m$ | Hipótese cíclica | Observação |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 163 | torção | 189 | 3 | 162 | 26 | 26 |
| 199 | base | 189 | 3 | 198 | 8 | 26 |
| 2647 | torção | 2619 | 3 | 2646 | 26 | 26 |
| 2719 | base | 2619 | 3 | 2718 | 8 | 26 |
| 3511 | torção | 3591 | 3 | 3510 | 26 | 26 |
| 3691 | torção | 3591 | 3 | 3690 | 8 | 26 |
| 4159 | torção | 4077 | 3 | 4158 | 26 | 26 |
| 4951 | base | 4825 | 5 | 4950 | 24 | 24 |
| 4999 | base | 5047 | 7 | 4998 | 48 | 48 |
| 6763 | base | 6811 | 7 | 6762 | 48 | 48 |
