# Logaritmos discretos em curvas elípticas

**Reprodução parcial dos resultados de Kaiyi Zhang · 16 de dezembro de 2026**

O primeiro artigo de Kaiyi Zhang apresenta um algoritmo clássico determinístico de tempo subexponencial para curvas elípticas sobre corpos finitos explícitos. A verificação no presente trabalho cobre os arquivos da prova, testes numéricos e uma implementação independente da identidade central em duas curvas pequenas. O ganho de velocidade em tamanhos criptográficos continua sem demonstração experimental.

## 1. O que cada trabalho estabelece

| Trabalho e revisão | Problema e alcance |
| --- | --- |
| [Curvas elípticas, prova Lean](https://github.com/kzoacn/math/releases/tag/ec-dlog-lean-v1) · `da1a0f6` | A formalização dá uma máquina fixa com tempo no pior caso $L_q[1/2,c]$, para alguma constante $c>0$. A entrada contém o corpo, a curva e dois pontos. |
| [Curvas elípticas, constante explícita](https://hexagonmath.org/2612.02490v1) · [`90fe9f2`](https://github.com/kzoacn/math/releases/tag/ec-dlog-sqrt12-v1) | Outro algoritmo usa somas sobre esferas e propõe $c=\sqrt{12}$. O texto dá o argumento matemático. A prova Lean suplementar ainda pressupõe determinadas estimativas de custo. |
| [Campos binários](https://hexagonmath.org/2612.02475v1) · [`168dc1e`](https://github.com/kzoacn/math/releases/tag/binary-dlog-v1.3) | O resultado de tempo polinomial se refere ao logaritmo discreto no grupo multiplicativo $\mathbb F_{2^n}^{\times}$. A operação das curvas elípticas é a soma de pontos. |

Os dois artigos sobre curvas têm data de capa de 16/12/2026. Os arquivos do primeiro projeto de curvas permanecem idênticos nas duas tags de curvas examinadas.

No primeiro artigo, a saída é o menor $i\geq 0$ com $[i]P=Q$, ou um sinal separado de inexistência. Existe também uma versão que determina a ordem de $P$. A [especificação](https://github.com/kzoacn/math/blob/ec-dlog-lean-v1/lean/ec-dlog-lean/certified/ECSolve/Specification.lean) fixa a máquina e o limite de tempo antes de quantificar as entradas válidas. A validade exige corpo e curva bem definidos e pontos sobre a curva. A pertinência de $Q$ ao subgrupo de $P$ é decidida pelo algoritmo.

## 2. Resultados das execuções

| Verificação | Resultado local |
| --- | --- |
| Sete [exemplos do primeiro artigo](https://github.com/kzoacn/math/tree/ec-dlog-lean-v1/experiments/ec-dlog-lean) | Texto idêntico ao esperado, incluindo os bits de saída. |
| Sete [grupos do segundo artigo](https://github.com/kzoacn/math/tree/ec-dlog-sqrt12-v1/experiments/ec-dlog-sqrt12) | Transcrição idêntica. Inclui 2.520 casos de redes, 1.758 testes de resíduos, 900 comparações de expansões e 144 avaliações em processos separados. |
| Auditoria estática do primeiro projeto | 528 arquivos no manifesto geral. 522 módulos Lean identificados. A prova principal alcança 506 módulos locais, incluindo o módulo raiz, exatamente o conjunto do manifesto de exportação. |
| Teste independente dos pesos | 8.590 pesos de alvo, 182 alvos gerais e seis casos especiais. Nenhuma divergência. |
| Reprodução adicional em campos binários | 17 certificados, 5.214 pares em campos pequenos e o exemplo de grau 21. Os arquivos JSON das duas comparações integrais foram idênticos aos publicados. |

A primeira bateria calcula múltiplos por enumeração. O caso de 47 elementos também calcula os pesos da rede. A segunda bateria examina separadamente partes da construção. Seus controles negativos funcionaram. Por exemplo, substituir a avaliação de uma série inversa truncada pela inversão do valor avaliado gerou 124 resultados incorretos em 126 casos nos quais a inversão estava definida.

## 3. Um teste independente de existência e ausência de solução

A seção 4 do [primeiro artigo](https://github.com/kzoacn/math/blob/ec-dlog-lean-v1/preprints/A-machine-checked-subexponential-algorithm-for-elliptic-curve-discrete-logarithms-December-16-2026/paper.pdf) constrói pesos $w_i$ diferentes de zero exatamente nos índices com $[i]P=Q$. Dentro de um período da base existe no máximo um desses índices. A soma $S(N)=\sum_{0\le i<N}w_i$ muda depois dele. Se o alvo estiver fora do subgrupo, todas as somas permanecem nulas.

O teste independente implementa a recorrência de Ward e calcula os quocientes com polinômios de divisão homogêneos de graus correspondentes aos multiplicadores 1, 3, 5 e 7. Assim a avaliação continua definida quando a entrada da rede é zero. O teste recebe os pontos e uma cadeia de índices que termina em um múltiplo comum das ordens. Calcula o período e as respostas antes de construir a tabela geométrica de controle. A enumeração de todos os pesos mantém o teste pequeno e auditável. A etapa rápida de avaliação de somas ficou fora da reprodução.

| Corpo | Pontos na curva | Ordem de $P$ | Alvos pela rede | Com solução | Sem solução | Casos especiais |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\mathbb F_{47}$ | 53 | 53 | 50 | 50 | 0 | 3 |
| $\mathbb F_{127}$ | 135 | 45 | 132 | 42 | 90 | 3 |

Nos dois casos $P=(0,0)$. Os alvos $O,P,-P$ seguem os casos especiais da seção 4 e foram conferidos separadamente.

**Exemplo publicado.** Na curva $y^2+(44x+28)y=x^3+33x^2$ sobre $\mathbb F_{47}$, o alvo $(26,43)$ produziu $w_{17}=9$, $S(17)=0$ e $S(18)=9$. Todos os outros pesos do período foram zero. O controle geométrico confirmou $[17]P=Q$.

**Exemplo adicional.** O segundo teste usa $y^2+(70x+1)y=x^3+3x^2$ sobre $\mathbb F_{127}$ para testar um subgrupo próprio. A rede encontrou retornos da base em 45, 90 e 135. Dos 90 pontos externos, 48 tinham a mesma ordem 45 da base. Um exemplo é $(4,19)$. Comparar ordens apenas deixaria essa questão em aberto. Os pesos se anularam em todo o período para cada um desses alvos, em concordância com a geometria. Os demais pontos externos tinham ordens 3, 9 ou 15.

## 4. Qual caminho o programa formalizado toma com 256 bits

O achado mais útil para a interpretação prática vem da função [`Algorithm.odd`](https://github.com/kzoacn/math/blob/ec-dlog-lean-v1/lean/ec-dlog-lean/certified/ECSolve/Algorithm.lean). Na etapa da componente ímpar, ela testa se `tableSize q ≤ q`. Se a lista de candidatos de interpolação exceder o tamanho do corpo, escolhe [`finiteScan`](https://github.com/kzoacn/math/blob/ec-dlog-lean-v1/lean/ec-dlog-lean/certified/ECSolve/SmallField.lean), que procura o período e testa múltiplos diretamente.

O teste recalcula essa condição com inteiros exatos, a partir das seções 2, 5 e 6 e dos arquivos Lean indicados em `tamanho_tabela.py`. Para $2^{255}<q<2^{256}$, incluindo o [campo primo da P-256](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-186.pdf), os parâmetros são

$$n=259,\qquad d=\lceil \sqrt{259/9}\rceil=6,\qquad B=2^{44}+1.$$

O valor de `tableSize` calculado tem **1.909 bits** e seu logaritmo na base dois é cerca de 1.908,127. Uma verificação curta basta. Com $H=100(d+1)^3B^2$, a fórmula do tamanho implica

$$\mathrm{tableSize}\ \geq (BH)^2\ \geq B^6\ > 2^{264}\ > q.$$

O programa faz essa comparação antes de montar a lista. Esse número expressa o tamanho previsto da lista e não mede tempo, memória efetivamente alocada ou segurança em bits. A conclusão vale para o ramo padrão dessa formalização. O teorema assintótico permite um conjunto finito de exceções arbitrariamente grande.

### A variante com constante explícita

O [segundo artigo](https://github.com/kzoacn/math/blob/ec-dlog-sqrt12-v1/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/proof-guide.md) reorganiza a execução e obtém o perfil $\max(10/\alpha,6/\alpha+\alpha/2)$. O segundo termo é no mínimo $\sqrt{12}$, com igualdade em $\alpha=\sqrt{12}$. O primeiro é menor ali. Essa minimização confere. A parte que exige revisão é a justificativa de que a implementação completa respeita as contagens de operações e movimentos da fita usadas nessa expressão.

Como ilustração, substituir $q\approx 2^{256}$ apenas no termo principal $\exp(\sqrt{12\ln q\ln\ln q})$ dá aproximadamente $2^{151,5}$. O [próprio autor](https://www.kaiyizhang.com/articles/discrete-logarithms.html) contrasta essa aproximação com a escala de $2^{128}$ operações de grupo de Pollard rho. As unidades diferem e os termos assintóticos omitidos são desconhecidos. Nenhum desses números é um tempo de execução medido aqui.

## 5. O que segue em aberto

O ambiente não tinha Lean 4.30.0-rc2 nem a versão fixada de Mathlib. A auditoria cobriu fontes, importações, enunciados e registros. A [reprodução externa documentada na issue 2](https://github.com/kzoacn/math/issues/2) relata recompilação e verificadores independentes. São evidências distintas. A confirmação dos hashes garante correspondência com os arquivos registrados e não substitui um verificador de provas.

O ponto mais importante para uma reprodução completa é executar a avaliação rápida das somas de prefixos, incluindo a reconstrução e as somas gaussianas, comparando-a com as somas diretas. Esses exemplos sustentam a identidade e a recuperação por prefixos. A velocidade em escala criptográfica permanece sem comprovação prática.

## 6. Controle adicional em campos binários

Para o grupo multiplicativo binário de grau 21, a reprodução reconstruiu dois sistemas, cada um com 1.264.716 equações e 8.360 variáveis. Os menores invertíveis forneceram 8.359 pivôs por sistema. A interpolação reproduziu 213 soluções e 43 ausências nos 256 pares. O teste de órbitas verificou 699.135 representantes, que cobrem 2.097.151 índices por simetria de Frobenius. Essa contagem não equivale a milhões de execuções completas do algoritmo. O exemplo usa parâmetros reduzidos.

[Como executar os testes](README.md) · [Registros das execuções](registros/)
