# Sexta rodada · Um cancelamento na seção 5 e a cota exata de 16 pontos

**16 de dezembro de 2026** · [Análise do preprint](preprint.md) · [Interpolação](interpolacao.md) · [Geometria](limite.md) · [Frobenius](frobenius.md) · [Custos](custos.md) · [Registros](registros/)

**A novidade ligada ao preprint é um cancelamento exato em um produto de duas funções de rede elíptica.** Na família da seção 5, ele reduz de 21 para 6 o limite de grau que obtivemos para esse produto. Na frente geométrica, encontramos exemplos em que o limite de 16 pontos da [rodada anterior](../etapa5/README.md) é atingido, inclusive em uma curva pequena com coeficiente 7. São resultados distintos. Nenhum deles demonstra uma aceleração do logaritmo discreto em 256 bits.

## 1. Do determinante ao valor final

Publicamos na [issue 3](https://github.com/kzoacn/math/issues/3#issuecomment-7783928572) a correção da divisão no verificador independente e o exemplo mínimo do erro. O [registro anterior](../etapa5/registros/origem.txt) mostra a queda de 144 divergências para zero nos 504 casos. Avançamos desta vez até a avaliação em $S=1$.

Para $U=W_{(2,-1,0)}$ e $W=W_{(1,1,-1)}$, o denominador $x_2-x_1$ de $W$ se cancela em $UW$ pelas duas equações da curva. O [cálculo exato](interpolacao.md) dá um polinômio de grau no máximo 6 após a projeção nas ordenadas finais. Multiplicar antes pelo fator comum $D$ dava um limite de 21. Os graus máximos observados, 6 e 21, mostram que a diferença ocorre de fato. Os sete coeficientes de graus 0 a 6 bastaram nas 32 escolhas do ensaio.

| Verificação nova em quatro corpos | Resultado |
|---|---:|
| Séries theta e determinante até grau 36 | 128 de 128 |
| Coeficientes iguais entre a interpolação e a redução polinomial independente | 5.920 de 5.920 |
| Valores finais iguais ao determinante em $S=1$ | 160 de 160 |
| Valores errados ao truncar cedo os casos com $e>0$ | 95 de 96 |
| Produtos com coeficientes errados ao projetar os fatores separadamente | 32 de 32 |
| Erros desse último controle que ainda eram visíveis em $S=1$ | 0 de 32 |

O último controle explica por que comparamos os coeficientes. Só olhar o valor final deixaria o erro passar. [Programa](interpolacao.py) · [Saída](registros/interpolacao.txt).

## 2. Quantos pontos conservam a igualdade depois do quociente?

Usamos $E:y^2=x^3+b$ sobre $\mathbb F_p$, com $p>3$ primo, $p\equiv1\pmod3$, $b\ne0$, ordem $n>3$ prima e $n\ne p$. Para uma rotação $\rho(x,y)=(\beta x,y)$ de ordem 3 e um dos três núcleos adicionais de abscissa $a\ne0$ com $a^3=-4b$, seja $X$ a abscissa da imagem pela isogenia de Vélu. Definimos

$$
C=\#\{P\in E(\mathbb F_p)\setminus\{O\}\mid X(\rho P)^3=X(P)^3\}.
$$

A [redução geométrica](limite.md) dá dois polinômios de graus 3 e 5. Cada raiz admite no máximo duas ordenadas. Mostramos que **16 é o melhor limite uniforme** nesse recorte. Também provamos limites mais fortes para 15 das 16 combinações de quatro sinais quadráticos. Cada combinação tem uma testemunha que atinge seu próprio limite.

### Censo de 245.884 campos com $p\le70\,000\,000$

O [censo em C++20 e OpenMP](censo.cpp) enumera os traços pela fórmula $4p=t^2+27v^2$ com $t\equiv1\pmod3$. A [justificativa da seleção](bibliografia.md) explica por que basta uma classe de curvas por primo. As colunas `r3,r5` contam as raízes racionais dos dois fatores e `v3,v5` contam as que passam no teste de ordenadas. O programa usa a união das raízes para tratar a interseção em $p=19$.

| $C$ | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Campos | 90.220 | 91.461 | 43.809 | 15.594 | 3.950 | 719 | 117 | 11 | 3 |

Os três máximos foram $p=63\,707\,587$, $67\,133\,623$ e $69\,103\,747$. A enumeração direta de todas as abscissas confirmou a ordem e a contagem em 11 curvas, incluindo as três. Nos 245.883 campos regulares, 996 atingiram a cota da própria classe de sinais. [Resumo e mínimos](registros/censo.csv) · [Verificação por classe](sinais.py) · [16 certificados](registros/sinais.csv).

**O caso com $b=7$ fica fora do intervalo do censo.** Escolhemos uma curva sintética com $p=463\,294\,903$ e $n=463\,325\,689$. Oito abscissas distintas dão os 16 pontos. O coeficiente coincide com o da equação da secp256k1. O corpo tem 29 bits e a ordem é outra. A igualdade de cubos é uma observação do laboratório.

### Controle independente das quatro testemunhas de máximo

O programa [testemunhas.cpp](testemunhas.cpp) testa por divisão que $p,n$ são primos e recupera a ordem sem usar a enumeração de traços. Para $p=6s+1$, o critério de Euler dá

$$
n=p+1+\sum_{x\in\mathbb F_p}\chi(x^3+b)
\equiv 1-\binom{3s}{s} b^s \pmod p.
$$

Na expansão de $(x^3+b)^{3s}$, a potência constante soma zero módulo $p$. O único expoente positivo múltiplo de $p-1$ é $6s$ e sua soma é $-1$. O resíduo de $t=p+1-n$ determina o traço pelo intervalo de Hasse, de comprimento $4\sqrt p<p$ nesses casos.

Com $Q=(a,v)$ no núcleo, somar os termos das duas secantes de $P\pm Q$ dá $X(P)=2(y^2+v^2)/(x-a)^2-x-4a$. Conferimos diretamente os cubos usando esta expressão para os três núcleos e as duas rotações. O [registro](registros/testemunhas.txt) exibe um dos sinais de cada ponto e uma escolha de núcleo e rotação por curva.

### O que se pode prever ao variar o primo

A [demonstração por Frobenius e Chebotarev](frobenius.md) dá frequência relativa $1/184\,320$ para $C=16$ em um conjunto mais amplo, com ordem coprima com 6. A [extensão para $b=7$](bibliografia.md) preserva a frequência sob os filtros indicados. Ambas permitem ordens compostas. **A densidade condicionada a ordem prima continua em aberto.** Os [quatro primos auxiliares](registros/frobenius.txt) certificam dados finitos usados no argumento de Galois.

## 3. Quanto custa a comparação de modelos?

A [análise de custo](custos.md) identifica quando a função `sharedWindowWork` do PR 4 cobra um valor positivo. Num experimento separado, percorrer 1.024 palavras de 8 bits em duas ordens diferentes exigiu 16.382 ou 4.201.472 movimentos da cabeça na fita, sempre voltando à origem. O [controle exaustivo](registros/custos.txt) conferiu os extremos para 23.656 percursos pequenos. São trajetórias prescritas. A medição serve para distinguir operações de deslocamentos e não estima o desempenho do algoritmo de Zhang.

## 4. O que o Lean verificou aqui

- [Contagem.lean](Contagem.lean) prova as identidades polinomiais, a perda de pelo menos duas raízes fixas quando uma permutação se move e as cotas condicionais 16, 12 e 8. A interpretação geométrica, os valores dos discriminantes e a aplicação do Frobenius são argumentos externos.
- [Cancelamento.lean](Cancelamento.lean) prova a identidade sem divisão em anel comutativo, o cancelamento quando a diferença é invertível, o limite abstrato de peso 6 e a preservação de peso em uma substituição quadrática. A redução completa e a interpolação são descritas no texto e testadas em Python.
- O [registro de axiomas](registros/lean.txt) cobre 22 teoremas públicos desses dois arquivos. A [auditoria do preprint](preprint.md) separa essas provas locais das declarações compiladas por terceiros.

## Reprodução

A partir de `experiments/zhang-reproduction/laboratorio-j0` no repositório completo, use GNU Make, g++ com C++20 e OpenMP, Python 3.10 ou posterior, `sha256sum` e Lean 4.30.0-rc2. Os testes locais usam a biblioteca padrão e o arquivo [series.py](../etapa5/series.py). A conferência estática lê os arquivos do preprint e das duas árvores Lean do autor que já estão nesta revisão.

```sh
make -j2 etapa6 OMP_NUM_THREADS=9
make etapa6-sanitizar OMP_NUM_THREADS=9
```

O primeiro alvo compara os resultados com os [registros](registros/). O CSV integral é gerado em `.build/etapa6/todas.csv` e conferido por [SHA-256](registros/todas.sha256). O segundo usa AddressSanitizer e UndefinedBehaviorSanitizer. Os testes de um e nove threads produziram o mesmo CSV integral e as mesmas testemunhas.

**Questão seguinte.** Para quais pares de índices os fatores $x_j-x_i$ desaparecem no produto antes da projeção? O exemplo provado dá um ponto de partida. Uma classificação teria de tratar multiplicidades, diagonais e características pequenas.
