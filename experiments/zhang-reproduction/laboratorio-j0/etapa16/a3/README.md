# A3 · Onde a normalização pode mudar um zero

**As três previsões valem no modelo formal.** A média sobre o grupo de descida seleciona uma reta. Conservar a translação de uma seção inicial pode ser insuficiente para conservar a soma da reta. A isotropia do plano da v1 elimina essa discrepância quando se usa uma escolha comum de levantamento.

A [etapa 15](../../etapa15/README.md) tratou o rearranjo das somas. Aqui o objeto é a ação das translações antes de avaliar a seção. O [texto da v1](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex) fixa o desdobramento e os caracteres no §17, linhas 1947–2002, o transporte no §18, linhas 2080–2138, e a comparação das fibras no §19, linhas 2233–2259. A mudança de levantamento aparece no §23, após o lema 23.1.

## Modelo

Na notação do [pré-registro](pre.md), $G=(\mathbb Z/l^2)^4$ e $F=\mathbb F_l$. Escreva $E_y=\sum_{\bar x=y}e_x$ em $R[G]$. A translação $X_a$ soma $a$ ao índice e $Z_b e_x=\zeta^{-b\cdot\bar x}e_x$. Os $E_y$ formam uma base dos invariantes por $X_{lG}$. Nesse módulo $X_w$ só depende de $w\bmod l$. Usamos $E_0$ para representar a seção inicial e $S_W=\sum_{y\in W}E_y$ para a soma.

**Ponte condicional com o §17.** Num módulo livre sobre um anel local, suponha ações de $G$ e $F^4$ com a mesma comutação e um vetor $s_0$ não nulo na redução, fixo por $X_{lG}$ e por todos os $Z_b$. Então $E_y\mapsto X_y s_0$ identifica o módulo dos $E_y$ com o gerado pelas translações de $s_0$. De fato, a média $l^{-4}\sum_b\zeta^{b\cdot y} Z_b$ isola o termo de índice $y$. Seu vetor tem uma coordenada invertível, logo nenhum coeficiente não nulo o anula. A conclusão depende dessas hipóteses sobre operadores e vetores.

## A3-C · O projetor tem posto um

Se $L_W$ é a pré-imagem de $W$ em $G$, então $X_a$ e $Z_b$ comutam para $a\in L_W$ e $b\in W^\perp$. A média sobre $b$ apaga $e_x$ fora de $L_W$. De fato, transladar o índice da média por um $b$ com $b\cdot\bar x\ne0$ a multiplica por $\zeta^{-b\cdot\bar x}$, cuja diferença de um é unidade. Dentro de $L_W$, essa média é a identidade. A média restante sobre $a$ leva cada $e_x$ sobrevivente a $S_W/|L_W|$. Assim a média conjunta fixa $S_W$, que tem coeficientes iguais a um no suporte. A fórmula sobrevive a qualquer mudança de base para anel não nulo. Esta conta dispensa isotropia.

Para $l=5$, verificamos 2.500 colunas residuais em quatro subespaços sobre $\mathbb Z/121$, $\mathbb F_{11}$ e $\mathbb F_{16}$. Nos dois primeiros anéis usamos $\zeta=3$. No último, usamos a classe de $t$ módulo $1+t+t^2+t^3+t^4$, irredutível pois $2$ tem ordem quatro módulo cinco. Trocar $\zeta$ por um em $\mathbb F_{11}$ fez sobreviver 2.440 colunas indevidas.

## A3-E · Um zero que distingue as translações

Para $D$ diagonal, considere $A_D(w)=\zeta^{-w^tDw/2} X_w Z_{Dw}$. O inverso de dois no expoente é tomado em $F$, inclusive quando $R$ tem característica dois. A relação $Z_b X_a=\zeta^{-b\cdot\bar a} X_a Z_b$ dá $A_D(w)A_D(w')=A_D(w+w')$ com índices integrais. Logo $A_D(w)^l=X_{lw}$ e inverter os índices conjuga $A_D(w)$ ao inverso.

Para $D=sI$ com $s\ne0$ e $U=\langle u\rangle$, temos

$$
A_D(2kv)E_{ju}=\zeta^{-2s(k^2 v\cdot v+kj\,u\cdot v)} E_{ju+2kv}.
$$

Os índices são distintos quando $j$ varia. Para $k=1$, os termos $j=0,1$ forçam primeiro $v\cdot v=0$ e depois $u\cdot v=0$. Juntas, as condições bastam para todos os $j,k$. O teste só em $E_0$ omite a segunda. Nos 16.906 pares $(s,v)$ testados para duas retas em $l=5,7$, 2.164 passaram só nesse teste mais fraco.

**Controle fora da v1.** Para $l=5$, $u=(1,0,2,0)$, $v=(1,0,3,0)$ e $s=k=1$, temos $v\cdot v=0$ e $u\cdot v=2$. Subtrair o coeficiente em $2v+u$ daquele em $2v$ dá zero em $X_{2v}S_U$ e $1-\zeta=9$ em $\mathbb F_{11}$ após a mudança. É um funcional no módulo formal.

## A3-R · Quantas escolhas por coordenada são invisíveis

Se $V=\langle u,v\rangle=V^\perp$, cada soma de índice $k$ tem termos distintos $E_{ju+kv}$. Todas permanecem iguais às originais se e somente se $w^tDw=0$ em $V$. Por polarização, isso equivale a $DV\subset V^\perp=V$. Escrevendo uma matriz geradora por linhas como $[I_2\mid B]$ e separando $D$ em blocos $D_1,D_2$, a condição é $D_1B=BD_2$. Cada entrada não nula de $B$ iguala os dois parâmetros ligados por ela. Há uma escolha livre por componente do grafo, portanto $l^c$ diagonais.

| Corpo | Planos testados | Componentes | Diagonais por plano |
|---|---:|---:|---:|
| $\mathbb F_5$ | Todos os 12 | 2 | 25 |
| $\mathbb F_7$ | Todos os 16 | 1 | 7 |
| $\mathbb F_{13}$ | 1 | 1 | 13 |
| $\mathbb F_{13}$ | 1 | 2 | 169 |

As duas bases de cada plano deram os mesmos conjuntos. Os dois casos sobre $\mathbb F_{13}$ distinguem o efeito do plano do efeito do corpo. As fases independentes ampliam as escolhas do artigo, que usa uma fase comum.

## Reprodução e alcance

Rode `sh verificar.sh` nesta pasta. O [verificador](verificar.sh) confere o SHA-256 do pré-registro, executa o [teste](conferir.py) em Python 3 isolado e compara a [saída](referencia.txt) sem acesso à rede. Os argumentos tratam representações formais. A identificação com fibras geométricas, a descida do fibrado, seu divisor e os valores de redes elípticas continuam fora da prova.
