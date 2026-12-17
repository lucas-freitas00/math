# Laboratório de curvas pequenas com j = 0

**[Relatório das 18 rodadas](../RELATORIO_FINAL.md)** · [Etapa 18](etapa18/README.md) · Limites de tempo e memória, prova de unicidade e um contraexemplo em grades de dois valores.

**[Etapa 17 sobre a necessidade de uma amostra extra](etapa17/README.md)** · Dois fatores independentes impedem a ambiguidade na fronteira. Em 300 fibras sintéticas, a soma com multiplicidades coincidiu com o traço nas 7.200 verificações.

**[Etapa 16 sobre interpolação e custo total](etapa16/README.md)** · Em Lean, provamos quando uma avaliação extra elimina a ambiguidade em qualquer dimensão positiva. Para a projeção da etapa 13, com geração integral e pelo menos $K+1$ nós, a razão de produtos fica abaixo de 2. As duas implementações do BIP 340 concordaram em 128 decisões.

**[Etapa 15 sobre a auditoria de Kiltz](etapa15/README.md)** · Verificamos em Lean a reindexação das somas e a condição de tamanho da grade. Em 594.198 configurações, apenas a grade reduzida perdeu posto, em 164 casos. A nota separa os custos de reconstrução das hipóteses públicas da secp256k1.

**[Etapa 14 sobre as constantes de tempo](etapa14/README.md)** · O valor $\sqrt{6}$ depende das hipóteses da variante CM. Uma cota auxiliar da simulação em fita cai de $H^5$ para $H^4+H^3$ sem alterar a constante principal. Um controle separado isolou dois erros em uma rotina experimental do verificador v2.

**[Etapa 13 sobre o custo global](etapa13/README.md)** · A projeção preserva a cota publicada de $L_q[1/2,\sqrt{12}]$. No maior lote cronometrado, com amostras geradas por Horner, a projeção economizou de 12,8% a 14,3% do tempo total do ensaio sintético. O limite de um terço para a economia de produtos tem uma hipótese sobre o número de nós, verificada em Lean.

**[Etapa 12 sobre projeção escalar e igualdade polinomial](etapa12/README.md)** · As 13 saídas do artigo 10 foram reproduzidas. Construímos quatro casos em que três controles ocultam um erro nos coeficientes. Para o produto da etapa 6, um fator de grau até seis permite uma verificação exata com sete condições.

**[Etapa 11 com medições na libsecp256k1](etapa11/README.md)** · Das 268 cadeias empatadas, 202 reduzem o pico de valores simultâneos de sete para seis no modelo. Em três das quatro alternativas testadas, o GCC estimou 48 bytes a menos de pilha na função de raiz com `-O3`. Não houve aceleração consistente na verificação pública.

**[Décima rodada com cadeias de adição e projeção compartilhada](etapa10/README.md)** · Em 87 potências, a cadeia compacta minimiza passos e produtos entre operandos distintos. Para duas saídas, a projeção antecipada reduz oito ramos a quatro. A etapa documenta também o uso de cadeias na reconstrução pública de pontos do BIP 340.

**[Nona rodada com duas saídas e precisões diferentes](etapa9/README.md)** · A divisão por uma série linear permite compartilhar a interpolação e parar cada expressão no seu próprio grau. Para $r=32$, a economia chega a um piso de 1.163.168 multiplicações por trio. A proporção depende também dos dígitos do segundo expoente.

**[Oitava rodada com tempo, memória e limiares do cancelamento](etapa8/README.md)** · Para $r=32$, a fórmula reduzida economiza produtos até o grau 304. A troca de sinal entre 304 e 305 foi conferida em 224 trios. A etapa também separa as exceções de projeção e verifica os 19 vetores do BIP 340.

**[Sétima rodada sobre cancelamento e complexidade](etapa7/README.md)** · O limite exato para $U^rW^k$ é $k\le 2r$. Uma cota de grau menor preserva a escala quadrática nas famílias formais. O limite de tempo publicado permanece o mesmo.

**[Sexta rodada com interpolação, Frobenius e revisão do preprint](etapa6/README.md)** · Um produto da seção 5 admite grau 6. A cota de 16 pontos é atingida em três dos 245.884 campos do censo e em um exemplo separado com $b=7$.

**[Quinta rodada com isogenias, séries e Lean](etapa5/README.md)** · A orientação prevê um ou quatro núcleos de grau 3. A correção do verificador de Nakamura eliminou as 144 divergências do lote publicado.

**[Quarta rodada com duplicação e orientação](bitcoin/duplo/README.md)** · Como distinguir duas rotações de ordem 3 pela soma de parâmetros módulo 9. Três curvas pequenas reproduzem os períodos e a orientação da secp256k1.

**[Terceira rodada com foco na secp256k1 do Bitcoin](bitcoin/README.md)** · Período exato com os parâmetros públicos em Lean e seis modelos pequenos que reproduzem os ciclos em pontos, $x$ e $x^3$.

**[Segunda rodada com C++20, OpenMP e Lean](resultados.md)** · [Classificação para qualquer $j$](classificacao.md) · [Torções e previsões módulo 84](extensao.md)

## Primeira rodada em Python

**16 de dezembro de 2026** · [Demonstração](criterio.md) · [Dados por campo](curvas.csv) · [Resumo e exemplos](resumo.json)

**Testar todos os pontos de uma curva pequena pode deixar passar uma escolha errada de Frobenius.** Isso aconteceu em 6 das 135 curvas de base e em 9 das 135 torções. Nas quatro curvas que mais se aproximam do perfil escolhido da secp256k1, cada um dos 8.520 pontos afins da base distinguiu os dois conjugados.

A questão vem da [§2.1 da nota sobre a variante de multiplicação complexa](https://github.com/panuhorsmalahti/ecdlp-cm-matrix-gate-sqrt6/blob/ffd7c37c71d154d9d62f2a68c016b457229aa2a4/NOTE.md) que estuda uma etapa do [trabalho de Zhang](https://hexagonmath.org/2612.02490v1). Examinamos a escolha do endomorfismo nessa etapa. A [bateria anterior](../README.md) permaneceu separada. Nenhum teste anterior de pesos, prefixos, campos binários ou arquivos Lean foi executado nesta rodada.

## Seleção das curvas

Enumeramos todos os primos $131\le p\le4095$ com $p\equiv7\bmod12$. Para cada um usamos $E:y^2=x^3+7$ sobre $\mathbb F_p$. A condição garante uma raiz cúbica não trivial da unidade no corpo e permite usar $i^2=-1$ na extensão quadrática. As curvas são não singulares, com $j=0$. Conferimos que o traço $t=p+1-N$ é não nulo e satisfaz $t^2\le4p$, com $N=\#E(\mathbb F_p)$.

O **perfil estrito** requer ainda $N$ primo, $N<p$, $p\equiv7\bmod24$ e $N\equiv1\bmod24$. Essas duas congruências são filtros de semelhança escolhidos para este estudo a partir dos [parâmetros da secp256k1 em SEC 2 v2, §2.4.1](https://www.secg.org/sec2-v2.pdf#page=13). A ordem prima dá cofator 1 para qualquer ponto diferente de $O$. Os filtros preservam apenas essas propriedades, sem reproduzir a dimensão ou a segurança da curva de 256 bits.

| $p$ | Ordem $N$ | Traço $t$ | Órbitas de 6 na base | Coincidências afins na base | Coincidências afins na torção | Ordem medida sobre $\mathbb F_{p^2}$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.303 | 1.249 | 55 | 208 | 0 | 8 | 1.697.391 |
| 1.831 | 1.753 | 79 | 292 | 0 | 2 | 3.349.983 |
| 2.143 | 2.089 | 55 | 348 | 0 | 2 | 4.593.711 |
| 3.511 | 3.433 | 79 | 572 | 0 | 26 | 12.327.903 |

Nas curvas estritas, as 1.420 órbitas de tamanho 6 particionam os pontos afins da base. Cada órbita reúne as imagens pelas três rotações e pela troca de sinal. Uma partição em seis elementos por órbita não implica aceleração de seis vezes em um algoritmo.

## Como o teste distingue as orientações

O Frobenius é $\pi(x,y)=(x^p,y^p)$. Seja $\beta$ a menor raiz positiva de $\beta^2+\beta+1=0\bmod p$ e $\phi(x,y)=(\beta x,y)$. Os candidatos $\pi=A+B\phi$ e $\bar\pi=A+B\phi^2$ têm a mesma norma e o mesmo traço. Usamos $A+B\beta\equiv0\bmod p$ para orientar o primeiro. O segundo funciona como controle negativo.

1. Calculamos $t$ sem enumerar pontos. O coeficiente de $x^{p-1}$ em $(x^3+7)^{(p-1)/2}$ é congruente a $t$ módulo $p$ pelo critério de Euler e pela soma das potências em $\mathbb F_p$. O intervalo de Hasse determina o representante centrado, pois $p>16$.
2. Enumeramos os pontos afins das curvas $y^2=x^3+7$ e $y^2=x^3-7$ por uma tabela de quadrados. Comparamos as ordens obtidas com $p+1-t$ e $p+1+t$. Conferimos $\phi^3=1$, $1+\phi+\phi^2=0$ e a partição em órbitas.
3. Para cada ponto, comparamos a orientação escolhida com $P$ na base e com $-P$ na torção transportada para a extensão. Uma **coincidência** ocorre se o conjugado também devolver a resposta correta. Conferimos o critério $[p-1]P=O$ em cada ponto e uma [previsão pela forma normal de Smith](criterio.md) para o total. O ponto $O$ entra nas ordens e fica fora de todos os totais afins.
4. Nas quatro curvas estritas percorremos as **21.969.940 abscissas** das respectivas extensões quadráticas. Para cada $x=u+iv$, contamos as ordenadas pelo caráter quadrático da norma de $x^3+7$. As quatro ordens coincidiram com $(p+1)^2-t^2$. Essa verificação conta pontos na extensão. As comparações dos endomorfismos ocorreram só na base e na torção.
5. Em outro programa, um crivo e somas de caracteres recalculam os campos e as ordens. Com apenas $p$ e a ordem de cada grupo, o programa prediz se a coincidência é total. Ele não importa o primeiro programa nem implementa soma de pontos.

## Resultados e controles

As quatro classes abaixo são disjuntas, escolhidas pelo grupo da curva base. Cada linha inclui as torções dos mesmos campos.

| Classe | Campos | Afins na base | Coincidências na base | Afins na torção | Coincidências na torção |
| --- | ---: | ---: | ---: | ---: | ---: |
| Perfil estrito | 4 | 8.520 | 0 | 9.056 | 38 |
| Outras de ordem prima com $N\ne p$ | 17 | 37.290 | 0 | 36.292 | 4.306 |
| Anômala, $N=p$ | 1 | 546 | 0 | 548 | 8 |
| Ordem composta | 113 | 224.822 | 14.972 | 225.128 | 8.852 |
| **Total** | **135** | **271.178** | **14.972** | **271.024** | **13.204** |

A orientação pelo diferencial passou nos **542.202 pontos afins**. As 28.176 coincidências com o conjugado são casos em que o controle negativo não distingue as duas escolhas. Todas as contagens coincidiram com a previsão.

O [segundo programa](controle.py) confirmou a classificação dos 270 grupos. Em 81 deles nenhum ponto afim aceitou o conjugado, em 174 apenas parte dos pontos o aceitou e em 15 todos o aceitaram. Tratar todos os grupos como cíclicos teria dado uma contagem incorreta em **141 dos 270 grupos**.

| Coincidência total | Primos |
| --- | --- |
| Curva base | 271, 463, 1.951, 2.971, 3.307, 3.907 |
| Torção | 211, 307, 331, 631, 919, 1.123, 1.723, 2.551, 3.571 |

**Exemplo de coincidência parcial.** Sobre $\mathbb F_{199}$, os dois conjugados fixam $(21,78)$. No mesmo grupo, o conjugado envia $(1,40)$ para $(120,182)$, enquanto o Frobenius fixa $(1,40)$. Um teste apenas no primeiro ponto ocultaria o erro. O [critério](criterio.md) explica também por que em $\mathbb F_{271}$ nem mesmo a enumeração inteira da base o detecta.

## Reprodução isolada

Python 3.10 ou posterior, apenas biblioteca padrão. Executado com Python 3.12.16. A partir da raiz do repositório, use

~~~sh
python3 -IBS experiments/zhang-reproduction/laboratorio-j0/laboratorio.py
python3 -IBS experiments/zhang-reproduction/laboratorio-j0/controle.py
~~~

O primeiro comando compara byte a byte os registros recalculados. A opção `--gravar` substitui os dois registros locais. O segundo lê a tabela e falha se a cobertura dos primos, as ordens ou a classificação de coincidência total divergirem.

Na [tabela](curvas.csv), `base_` e `torcao_` identificam os dois grupos. Os sufixos `n`, `d`, `orbitas_k`, `cegos` e `previsao` indicam a ordem, o primeiro divisor de Smith, o número de órbitas de tamanho $k$, as coincidências afins observadas e as previstas. A coluna `ordem_fp2_medida` fica vazia fora do perfil estrito. O [resumo](resumo.json) guarda também exemplos com as duas coordenadas não nulas quando há tanto coincidência como distinção.

**Alcance.** Esta bateria avalia identidades algébricas e a capacidade dos testes de detectar uma troca de orientação. Não executa o algoritmo completo de Zhang, não mede sua complexidade nem atribui segurança em bits. Não usa chaves, endereços ou dados de carteiras.
