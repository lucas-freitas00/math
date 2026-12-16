# Como detectar a separação indevida dos fatores

[Redução exata](residuo.py) · [36 linhas e coeficientes de Q](registros/residuo.csv) · [Controles originais](registros/controles.csv) · [Lean](Certificado.lean)

## Por que o erro desaparece

Mantemos os símbolos da [etapa 6](../etapa6/interpolacao.md). As letras $X_i,L_i,N_i$ são polinômios em $S$. A projeção $\Phi$ primeiro reduz as ordenadas formais pelas relações $Y_i^2=N_i-L_iY_i$ e só depois troca $Y_i$ pelas ordenadas finais $y_i$. Defina

$$
\delta=X_2-X_1,\qquad \eta=X_3-X_1,\qquad
R=\eta(\eta-\delta)\prod_{i=1}^{3}(L_i^2+4N_i),\qquad
V_i=N_i-L_i y_i-y_i^2.
$$

O erro examinado é $E=\Phi(U)\Phi(DW)-\Phi(UDW)$, com $D=R\delta$. Ele vem da troca da ordem de duas operações. Abaixo estão as formas reduzidas, com $C$ e $Z$ independentes das ordenadas.

$$
U=C+L_2Y_1+L_1Y_2+2Y_1Y_2,\qquad
DW=R\,[Z+(\delta-\eta)Y_1+\eta Y_2+\delta Y_3].
$$

De fato, ao substituir $Y_1^2$ na expressão de $U$ da etapa 6, o coeficiente de $Y_1$ vira $-L_1+2L_2-\delta A_1=L_2$. A terceira ordenada só aparece no segundo fator. Todas as parcelas multilineares têm o mesmo resultado nas duas ordens. A diferença vem exclusivamente dos termos com $Y_1^2$ ou $Y_2^2$. Sua contribuição dá

$$
E=R\,Q,\qquad
Q=(\eta-\delta)(L_2+2y_2)V_1-\eta(L_1+2y_1)V_2.
$$

Isso explica três observações.

1. Como $V_1(1)=V_2(1)=0$, todo erro desse tipo se anula em $S=1$. Se apenas o valor final importa, as duas saídas concordam legitimamente nesse ponto.
2. O erro independe de $y_3$. Os 32 casos incluem pares iguais quando se troca apenas a terceira ordenada.
3. Nos caminhos lineares originais, os graus máximos de $X_i,L_i,N_i$ são 1, 2 e 3. Seguem $\deg Q\le 1+2+3=6$, $\deg R\le14$ e $\deg E\le20$. As cotas 6 e 20 foram atingidas. A extensão a outros produtos ou caminhos exige refazer a conta.

## Quatro contraexemplos dentro da família

Nos [32 controles](registros/controles.csv) todos os erros têm raiz simples em 1 e termo constante não nulo. Tanto $E'(1)$ quanto $E(0)$ detectaram os 32. O arquivo dos controles normaliza por $D(1)^{-1}$, uma constante não nula. A tabela abaixo e o arquivo de resíduos usam $E$ sem normalização.

Para testar se esse sucesso era geral, mantivemos os quatro corpos e as equações de curva já usadas. Selecionamos pontos com $Q(0)=Q'(1)=0$, descartando entradas com $D(0)D(1)=0$ ou $Q=0$. Para reproduzir a seleção, pode-se percorrer os pares de pontos em ordem lexicográfica, filtrar por $Q(0)$ e percorrer a terceira abscissa usando $Q'(1)$. Este último teste é linear em $X_3(1)$, pois os termos contendo $V_i(1)$ desaparecem. O programa publicado fixa as testemunhas e confere cada uma pelas duas rotas.

| Corpo | Abscissas | Ordenadas | $E(1)$ | $E'(1)$ | $E(0)$ | Coeficiente de $S$ em $E$ |
|---|---|---|---:|---:|---:|---:|
| 101 | 3, 75, 17 | 95, 68, 66 | 0 | 0 | 0 | 46 |
| 257 | 9, 215, 155 | 181, 91, 96 | 0 | 0 | 0 | 181 |
| 103 | 11, 77, 55 | 91, 90, 62 | 0 | 0 | 0 | 59 |
| 1303 | 1, 628, 1142 | 1102, 131, 399 | 0 | 0 | 0 | 1178 |

São exemplos construídos. A última coluna certifica que cada erro é um polinômio não nulo. Os testes também incluem máscaras artificiais $(S-1)E$ e $S(S-1)E$ para distinguir uma falha do verificador de uma falha na geração dos dados.

## Um certificado para esse fator

Com $R(0)R(1)\ne0$, os três zeros de $E$ implicam $Q(0)=Q(1)=Q'(1)=0$ pela regra do produto. Logo $Q=S(S-1)^2 H$ com $\deg H\le3$. Se **o próprio fator $Q$** também se anular em 2, 3, 4 e 5, então $H=0$ nos corpos testados. Testar apenas $E$ nesses quatro pontos exigiria antes verificar que $R$ não se anula neles.

O lema [`sete`](Certificado.lean) verifica a versão matricial sobre qualquer anel comutativo em que 1440 seja invertível. As linhas correspondem às avaliações de $Q$ de 0 a 5 e a $Q'(1)$. Combinações inteiras dessas linhas recuperam 1440 vezes cada coeficiente. O fator é invertível nos quatro corpos.

Parar em 4 não basta para polinômios gerais de grau seis. O polinômio $S(S-1)^2(S-2)(S-3)(S-4)$ passa pelos seis primeiros controles e vale 480 em 5. O exemplo mostra a necessidade de uma condição adicional na classe geral. Não demonstra minimalidade entre os resíduos realizáveis desta família.

## Escopo da prova formal

[Certificado.lean](Certificado.lean) confere a identidade com os dois segundos momentos, sua especialização no destino, a injetividade dos sete controles e a testemunha inteira. [Adjunta.lean](Adjunta.lean) trata da troca das somas, do termo constante, da divisão por um fator linear com inverso, das máscaras, de uma implicação de grau e do custo das saídas. A redução das fórmulas geométricas ao modelo, as cotas de grau e a execução numérica são apresentadas separadamente. O [registro de axiomas](registros/lean.txt) lista as dependências de cada lema verificado.
