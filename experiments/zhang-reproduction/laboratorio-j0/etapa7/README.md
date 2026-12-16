# Sétima rodada · Até onde o cancelamento reduz o grau?

**16 de dezembro de 2026** · [Prova das potências](potencias.md) · [Critério geral](divisores.md) · [Grau refinado](revisao.md) · [Complexidade](complexidade.md) · [Registros](registros/)

**O cancelamento se generaliza. A análise de tempo de Zhang continua em $L_q[1/2,\sqrt{12}]$.** O ganho demonstrado está no tamanho de polinômios intermediários. Encontramos famílias que conservam grau quadrático mesmo sem denominadores. Também identificamos um exemplo em que a mudança de colunas cria um polo de ordem quadrática e a projeção final pode ocultá-lo.

Esta é uma investigação de identidades algébricas motivada pelo [preprint v1 de Zhang](https://github.com/kzoacn/math/tree/90fe9f2b74a83b6138af0063688356711ea81b78/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) e pela [teoria das redes elípticas de Stange](https://arxiv.org/pdf/0710.1316#page=24). As deduções da equipe ainda não passaram por revisão externa. Não reivindicamos prioridade.

## 1. Uma cópia cancela duas

Retomamos $U=W_{(2,-1,0)}$ e $W=W_{(1,1,-1)}=B/\delta$, com $\delta=x_2-x_1$. A [sexta rodada](../etapa6/interpolacao.md) tratou de $UW$. Para $r,k$ inteiros não negativos, o menor expoente que garante uma expressão polinomial universal é

$$
\boxed{\min\{j\ge0:\ \delta^j U^r W^k\text{ é regular}\}=\max(0,k-2r).}
$$

Por exemplo, $UW^2$ já é polinomial. Em $UW^3$ resta um polo simples em geral. Um caso particular pode se simplificar mais. A [prova algébrica](potencias.md) cobre também fatores diferentes com o mesmo par de colunas. O [teorema em Lean](Potencias.lean) estabelece a divisibilidade universal exatamente quando $k\le2r$. Para mostrar que esse limite é necessário, uma especialização inteira dá $\delta=5$, $U=425=5^2\cdot17$ e $B=-32$.

**Verificação.** O [ensaio de potências](registros/potencias.txt) testou 18 pares em quatro famílias. As 72 reduções produziram 576 projeções. Os 21.312 coeficientes e os 576 valores em $S=1$ coincidiram. Entre as 288 projeções em casos com polo, 12 perderam uma ordem em $\mathbb F_{103}$. Em seis o polo desapareceu e em seis a ordem caiu de três para dois. Por isso distinguimos a identidade universal da avaliação em pontos escolhidos.

## 2. Quais produtos cancelam?

Na potência afim da curva genérica, o divisor de um produto é a soma dos divisores. Cada par de colunas tem sua própria condição. Um fator ordinário $W_v$ contribui $v_i v_j$ para a ordem de polo em $R_i+R_j=O$, descontando uma unidade se $v$ é um múltiplo não nulo de $e_i+e_j$. Um quociente $C_{b,v}$ contribui $(b^2-1)v_i v_j$. Tomar a parte positiva **após a soma** dá o expoente mínimo de $x_j-x_i$. A [demonstração geral](divisores.md) trata os índices zero e as mudanças de multiplicidade em característica positiva.

O [censo em C++20 e OpenMP](censo.md) classificou **70.604.077 produtos de dois fatores**, usando apenas o maior limite de norma de cada uma das dimensões de 3 a 6 para formar este total. Houve 803.941 cancelamentos completos em que existia algum polo antes do produto e 42.385.285 parciais. O conjunto de índices livres serve para testar o critério. A distribuição de consultas do artigo não é conhecida por esse censo.

O [controle independente](verificacao.md) avaliou os próprios determinantes em 27.648 arcos formais. Os 2.304 mínimos previstos foram observados. Também conferimos 192 coeficientes principais da [família de três colunas](estrutura.md), com polo de ordem $Y^2+33$. Essa família satisfaz as identidades formais usadas na análise. Fica em aberto se uma consulta do algoritmo completo reproduz o exemplo.

## 3. Quanto muda a cota da seção 5?

Na [seção 5 do artigo](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/tate.tex#L21-L42), Zhang multiplica a soma por $D(S)^{e_0}$, obtém uma cota de grau $60s^2e_0$ e escolhe um corte $K$ que também deve cobrir $4Y^2$. Aqui $s$ conta colunas. Tomamos limites por coordenada $|v_{\nu,i}|\le M_{\nu,i}$ comuns às parcelas e $H_\nu=\sum_i M_{\nu,i}$. Os pesos são $q_\nu=1$ nos $h_0$ fatores ordinários e $q_\nu=b_\nu^2-1$ nos quocientes. Escrevemos $B_*=\sum_\nu q_\nu H_\nu^2$.

Se os limites de norma usados em $e_0$ majoram esses $H_\nu$, então $B_*\le e_0$. Com outro multiplicador comum, formado apenas por diferenças de abscissas, obtemos

$$
\boxed{\deg_S G_{\rm comum}\ \le\ \left\lfloor\frac{3(B_*-h_0)}4\right\rfloor.}
$$

Os dois polinômios representam a mesma soma depois da divisão final pelos respectivos multiplicadores não nulos em $S=1$. Comparar seus limites de grau não mede a aceleração de um programa.

- A [primeira demonstração](divisores.md) dá $B_*-h_0$. O [refinamento por determinantes](revisao.md) dá o coeficiente $3/4$ e prova que ele é ótimo sob as hipóteses indicadas. A família $W_{(m,m)}+W_{(m,-m)}$ mantém grau $3m^2-2$ até com o multiplicador comum mínimo.
- Em [sete testes por interpolação independente](registros/graus.csv), para $2\le m\le8$, as previsões de grau foram exatas. Para $m=8$, os graus foram 190 e 191 com os dois multiplicadores considerados no teste. Os 54 pontos reservados nesse caso confirmaram os valores.
- A [análise das seções 5 a 10](complexidade.md) mostra por que a mudança isolada conserva o limite de tempo publicado. A estimativa é, omitindo os fatores subdominantes, $Y^{10}+Y^6 n^{d/2}$. Para o parâmetro escolhido no artigo, o segundo termo domina. Há ainda fatores sem polos cujo grau cresce como $Y^2$. Nada aqui estabelece um limite inferior para todos os algoritmos.

## 4. O que isso permite concluir sobre a secp256k1?

**Nenhuma perda de bits de segurança foi demonstrada.** O problema do logaritmo discreto é relevante para as assinaturas do Bitcoin, como explica o [BIP 340](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki#motivation). A secp256k1 tem parâmetros específicos definidos em [SEC 2, §2.4.1](https://www.secg.org/sec2-v2.pdf#page=13). Nossas identidades valem de forma geral. Elas não identificam uma fragilidade particular dessa curva.

A estimativa assintótica do teorema 1.2 não dá um custo concreto em 256 bits. Para essa conclusão faltariam uma análise integral nesse tamanho, memória, tempo e probabilidade de sucesso comparáveis. Usamos apenas identidades e curvas sintéticas pequenas. Não testamos carteiras, chaves ou pontos de usuários. O [relatório anterior](../etapa6/preprint.md) distingue os dois algoritmos de Zhang e os respectivos escopos da formalização.

## 5. Reprodução e limites da verificação formal

Em `experiments/zhang-reproduction/laboratorio-j0`, com Python 3.10 ou posterior, g++ com OpenMP, GNU Make e Lean 4.30.0-rc2, execute

```sh
make -j2 etapa7 OMP_NUM_THREADS=9
make etapa7-sanitizar OMP_NUM_THREADS=9
```

O primeiro alvo compara as saídas com os [registros](registros/). O segundo usa AddressSanitizer e UndefinedBehaviorSanitizer. Verificamos que os dois programas C++ geram os mesmos resultados com uma e nove threads.

| Artefato | Escopo |
|---|---|
| [Potencias.lean](Potencias.lean) | Identidades de anel, potências, lista de numeradores e bicondicional universal |
| [Grau.lean](Grau.lean) | Parte aritmética das duas cotas de grau, dadas as hipóteses geométricas e de pesos |
| [Registro do Lean](registros/lean.txt) | 20 teoremas públicos verificados, com os axiomas padrão do Lean |
| [potencias.py](potencias.py) e [estrutura.py](estrutura.py) | Projeção e controles de polos, com testes finitos |
| [censo.cpp](censo.cpp) e [ordens.cpp](ordens.cpp) | Contagens combinatórias e ordens locais de determinantes |
| [revisao.py](revisao.py) e [graus.py](graus.py) | Pesos, determinantes líderes inteiros e interpolação com reserva |

As provas sobre divisores, a descida integral, a confluência, a otimalidade e a complexidade estão no texto. A prova Lean desta rodada não formaliza todo esse percurso.

**Pergunta aberta.** Que restrições adicionais decorrem da dependência entre os índices de uma mesma soma? A [mudança de colunas](estrutura.md) mostra que a regularidade antes da deformação, sozinha, não responde a essa pergunta.
