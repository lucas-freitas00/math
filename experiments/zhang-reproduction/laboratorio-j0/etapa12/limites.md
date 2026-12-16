# Limites da interpolação e hipóteses descartadas

## Quanto dura uma relação imposta?

Testamos a especialização de três colunas da [nota sobre caminhos de interpolação de Panu Horsmalahti](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/02c6e2af0d9cec1b1d79d3f42de74481abd4fcef/JET_PATH.md). A letra $R$ nesta página designa o polinômio dessa nota, independente do fator usado no [certificado](certificado.md).

Usamos dois modelos sintéticos, $y^2=x^3+7$ sobre $\mathbb F_{1303}$ e $y^2=x^3+x$ sobre $\mathbb F_{101}$. Para os três índices $i=0,1,2$, prescrevemos $V_i=(2+bS)^{i+1}$ com $b=0$ ou $1$. A relação $V_0V_2=V_1^2$ é exata antes de impor o destino. Retemos os coeficientes da abscissa até $h$ e usamos o coeficiente seguinte para atingir o destino em $S=1$. Levantamos de volta as três unidades até $h+3$ e medimos o primeiro coeficiente não nulo de $U_0U_2-U_1^2$.

Separadamente, o [programa](caminhos.py) forma o polinômio $R$ da nota e confere $R(1)\ne0$. Para caminhos de grau no máximo $d=\max(2,h+1)$, os três valores da cúbica têm grau até $3d$, a derivada em $x$ até $2d$ e o quadrado das diferenças até $2d$. O termo intermediário $N$ tem grau até $6d$ e $R$ até $12d$. Calculamos com espaço até $24d$ para auditar o corte. Se os coeficientes até $h$ desaparecem, $h+1\le\deg R\le12d$. O lema `limite` em [Adjunta.lean](Adjunta.lean) verifica a implicação de ordem e grau sob as hipóteses de anulação e valor final não nulo.

| Grupo | Casos | Primeiro grau não nulo da relação | Primeiro grau não nulo de $R$ |
|---|---:|---:|---:|
| Destinos fixos, unidades constantes ou móveis | 56 | $h+1$ | $h+1$ |
| Destinos escolhidos para prolongar a igualdade | 3 | $h+2$ | $h+2$ |
| Destinos escolhidos para prolongar mais um grau | 3 | $h+3$ | $h+3$ |

Nos 56 primeiros casos, o grau de $R$ atingiu $12d$ em 51. O grau total e a ordem de anulação no início são grandezas diferentes. A [tabela completa](registros/caminhos.csv) registra as duas.

**Como foram obtidos os seis controles.** No segundo modelo, com $h=1,3,7$ e $b=0$, as unidades começam em 2, 4 e 8. Se o primeiro desvio possível de cada uma é $\delta_i S^{h+1}$, o coeficiente da diferença nesse grau é $8\delta_0+2\delta_2-8\delta_1$. Escolhemos abscissas finais que o anulam. Para prolongar até o grau seguinte, aplicamos a mesma condição aos próximos desvios, pois $2(h+1)>h+2$ quando $h>0$. Todos os destinos têm ordenadas não nulas no corpo. O código fixa esses exemplos e refaz os levantamentos, sem usar a igualdade desejada para calcular os coeficientes.

A nota relata a primeira falha em $h+1$ nos exemplos dela. Os seis controles impedem transformar a observação em regra geral. São compatíveis com o limite superior proposto. Não reproduzimos a argumentação geral em qualquer número de colunas.

## O que evitar nas próximas rodadas

Os itens externos abaixo resumem os limites de cada fonte. Somente os itens marcados como locais foram testados nesta etapa.

| Hipótese | Evidência e decisão |
|---|---|
| Três controles escalares bastam para o produto da etapa 6 | **Local.** Quatro contraexemplos. Usar a identidade do cofator e o certificado quando a igualdade polinomial inteira for necessária. |
| Uma relação prescrita falha sempre em $h+1$ | **Local.** Seis exemplos com atraso. Registrar o primeiro grau não nulo separadamente do grau máximo. |
| Reduzir polos basta para reduzir o custo | Na [comparação de 49 mudanças de colunas](https://github.com/panuhorsmalahti/ecdlp-research-notes/blob/4ac9ef191d6fa868891815e8884e5f2dfc5229dc/C12_CM_POLE_LEDGER_OPTION.md), o caso $j=0$ reduz a ordem máxima de 108 para 72, mas eleva uma cota de nós de 59.855.755 para 168.805.967. Contar preparação e interpolação juntas. |
| Uma recorrência curta vale genericamente em colunas deslocadas | A [nota sobre menores de Hankel](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/02c6e2af0d9cec1b1d79d3f42de74481abd4fcef/TATE_RECURRENCE.md) descreve uma obstrução genérica sob parâmetros nodais fixos. Casos especiais continuam separados. |
| Simetrias de ordem finita garantem cancelamentos úteis | A [análise de ações afins](https://github.com/panuhorsmalahti/ecdlp-research-notes/blob/4ac9ef191d6fa868891815e8884e5f2dfc5229dc/C11_FINITE_ORDER_CANCELLATION_OPTION.md) encontrou cancelamentos sintéticos e nenhum grupo adicional eliminado nas famílias principais examinadas. |
| Distribuições quase uniformes justificam arredondamento exato | A [nota sobre suavização](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/0ab2bcb591bc4656a925666810e89b377f5f423b/CARRY_SMOOTHING.md) dá casos que perdem a contribuição desejada. Exigir igualdade algébrica ou limite explícito de erro. |
| Separação dos mínimos de um reticulado é genérica | O [teste de separação](https://github.com/panuhorsmalahti/ecdlp-research-notes/blob/9b4aa36bd63afae9637dad75f195e430971665be/C12_LATTICE_GAPS_OPTION.md) registra vantagem em casos estruturados. O critério falhou nas janelas genéricas da amostra. |

Um próximo problema matemático delimitado seria classificar quais outros produtos admitem um cofator de grau baixo após a redução das ordenadas. O teste deve registrar casos favoráveis e casos em que o grau volta a crescer.
