# Rodada 17 · O que cada equipe tentou refutar

Seis agentes enviaram três previsões cada na conversa antes de seus próprios testes. Esta tabela resume as previsões e preserva as ressalvas que surgiram depois. C, E e R designam as linhas conservadora, experimental e radical. Não houve carimbo de tempo externo. As demonstrações desta rodada são em texto. Não atribuímos pontos de Lean nem de prioridade científica.

| Equipe | Previsão | Veredito e evidência |
|---|---|---|
| A1-C | Dois fatores de coordenadas diferentes impedem o erro na fronteira | Sim. Interpolação por variável |
| A1-E | Pelo menos $(s-1)s^{m-2}$ pontos detectam o erro e a cota é atingível | Sim. A igualdade usa $0\in S$. Sem zero o mínimo é maior |
| A1-R | Com um único fator obrigatório a ambiguidade pode voltar | Sim. Repartição das raízes em uma variável, com zero na grade |
| A2-C | O fator determinante genérico, sozinho, impede o erro | Sim. Prova pelos graus individuais e versão mais forte pelos cofatores |
| A2-E | Com complemento invertível, o bloco de ordem dois basta na fatia | Sim, se a máscara restrita continua não nula. A identidade de Schur dá $\det D\,\det(A-BD^{-1}C)$ para os blocos $A,B,C,D$ com os demais blocos fixos. O termo superior continua misto |
| A2-R | Especializar até restar um determinante univariado pode restaurar a ambiguidade | **Ressalva.** Fixar entradas em constantes não basta com o orçamento original e máscara não nula. Identificar entradas por relações afins dá um exemplo |
| A3-C | Os quatro cortes simétricos mantêm comprimento 24 mesmo com raízes repetidas ou nulas | Sim. Torre de extensões mônicas |
| A3-E | O traço coincide com a soma rotulada em qualquer característica | Sim. Cada ponto distinto tem comprimento igual ao produto dos fatoriais das multiplicidades |
| A3-R | Em características dois e três o traço pode zerar como funcional embora a soma distinta não zere | Sim. Com quatro raízes iguais, a soma distinta de 1 vale 1 e o traço vale 24 no corpo. Em característica três uma dupla isolada tem multiplicidade dois, não nula |
| A4-C | Quando $H=0$ só o grau estrutural máximo pode sobreviver no numerador e um valor não nulo impede regularidade | Sim, para expoente positivo e coeficientes regulares |
| A4-E | Ordens do numerador e denominador decidem o limite em um arco admissível | Sim. Divisão de séries em uma variável |
| A4-R | Um mesmo limite finito em todos os arcos reais força regularidade algébrica | **Refutada.** A função $x^3/(x^2+y^2)$ na origem dá uma contraprova |
| A5-C | Igualdade na soma dos graus pode permitir um erro para uma máscara arbitrária | Sim. Tome $\Delta=X-Y$ e $F=(g(X)-g(Y))/(X-Y)$ |
| A5-E | A hipótese do §15.1 impede aplicar esse exemplo diretamente | Sim. A v1 usa margem estrita e inclui fatores adicionais |
| A5-R | A identidade polinomial se estende ao fecho reduzido sem definir toda expressão racional | Sim. A função regular que zera num aberto denso zera no fecho reduzido. Em §15.2 o texto usa também a separação de Fourier e o lema 11.1 |
| A6-C | A divisibilidade de uma combinação das equações da grade caracteriza o erro | Sim, para grau real da máscara igual a $e$ e $d+e=s$ |
| A6-E | Um único zero singular da máscara na grade impede o erro | Sim. O gradiente da combinação não trivial não zera ali |
| A6-R | Suavidade nos zeros e divisibilidade da parte superior podem coexistir sem erro | Sim. O exemplo racional de cinco nós testa até a compatibilidade dos gradientes |

**Revisões cruzadas.** A6 conferiu a passagem da parte superior ao bloco singular de A2, inclusive para $b=s=2$. A3 revisou a prova de liberdade local na deformação e deu o contraexemplo de traço zero com polo. A coordenação confrontou o texto TeX da v1, executou os controles de grau e posto, calculou os traços por matrizes e comparou com a enumeração das permutações.

[Grade e determinantes](grade.md) · [Geometria](geometria.md) · [Pontos excluídos](pontos.md) · [Relatório](README.md)
