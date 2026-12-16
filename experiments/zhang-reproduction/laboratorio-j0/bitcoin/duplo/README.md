# Duplicação, Frobenius e o sentido da rotação na secp256k1

**16 de dezembro de 2026** · [Demonstração sobre a orientação](orientacao.md) · [Produtos e contraexemplos](produto.md) · [Resumo numérico](registros/resumo.txt) · [Provas Lean](registros/lean.txt)

**Os seis modelos da [rodada anterior](../README.md) reproduzem os ciclos do Frobenius conjugado, mas todos falham em um teste de duplicação.** Na secp256k1, a duplicação repetida jamais leva um ponto racional não nulo ao seu oposto. Nos seis modelos, a primeira volta à mesma abscissa sempre chega ao oposto. Um teste que observasse apenas a igualdade final de $x$ perderia essa diferença.

Ao incorporar a duplicação, encontramos três modelos sintéticos que reproduzem as razões dos períodos, as interseções previstas e o sentido de uma rotação definida pelo coeficiente 7. Os casos que falharam continuam úteis como controles.

## Efeito das operações sobre a curva do Bitcoin

Usamos $E:y^2=x^3+7$ com os parâmetros públicos de [SEC 2 v2, §2.4.1](https://www.secg.org/sec2-v2.pdf#page=13). O grupo racional tem ordem prima $n$ e cofator 1. Estudamos os pontos diferentes do infinito. Escrevemos $T$ para o Frobenius conjugado, que age por $[p]$ no grupo racional, e $D$ para a duplicação, que age por $[2]$. A notação $T/D$ significa $T\circ D^{-1}$, bem definida porque $n$ é ímpar.

Defina $R=(n-1)/192$. Os certificados mostram $\gcd(R,6)=1$. O período é a primeira volta ao valor observado. A coluna dos ciclos informa quantas órbitas distintas há em cada uma das três observações.

| Operação | Período no ponto | Período em $x$ | Período em $x^3$ | Ciclos em ponto, $x$, $x^3$ |
| --- | ---: | ---: | ---: | ---: |
| $T$ | $32R$ | $16R$ | $16R$ | 6, 6, 2 |
| $D$ | $3R$ | $3R$ | $R$ | 64, 32, 32 |
| $TD$ | $96R$ | $48R$ | $16R$ | 2, 2, 2 |
| $T/D$ | $96R$ | $48R$ | $16R$ | 2, 2, 2 |

**Por que o sinal importa.** A [BIP 340](https://bips.dev/340/) codifica chaves públicas por $x$ e escolhe o representante de ordenada par. Aqui a projeção $x$ identifica os dois sinais. A projeção $x^3$ é uma comparação adicional do laboratório que também identifica as rotações de ordem 3. Essas iterações não são etapas do protocolo. Se a ordem de um multiplicador é $m$, o período na projeção que identifica $d$ simetrias é $m/\gcd(m,d)$ para $d=1,2,6$, como na [dedução anterior](../README.md). O número $3R$ é ímpar. Por isso, esquecer o sinal não reduz o período de $D$.

**Alcance.** Esses períodos descrevem permutações sobre pontos racionais. Não são custos de um algoritmo de logaritmo discreto. As duas órbitas conjuntas não fornecem por si sós um critério eficiente para distinguir em qual delas está um ponto arbitrário. Os resultados não demonstram enfraquecimento da secp256k1, recuperação de chaves ou alteração da complexidade das propostas de Zhang.

## Uma previsão que distingue curvas de períodos iguais

Defina $\gamma=7^{(p-1)/3}\bmod p$ e $\rho(x,y)=(\gamma x,y)$. O coeficiente 7 fixa o que chamamos de rotação direta. Quando $n-1=192R$ e a ordem de 2 é $3R$, a aplicação $D^R$ é uma das duas rotações não triviais de ordem 3.

A [demonstração](orientacao.md) dá uma previsão sem observar as órbitas. Se $(p+n)\bmod9=5$, então $D^R=\rho^{-1}$. Se o resultado é 2, então $D^R=\rho$ nesse perfil. **Na secp256k1 os dois resíduos individuais são 7, a soma dá 5 e a rotação é a inversa.** Isso contrasta com $T$, cujas potências não realizam uma rotação não trivial de ordem 3.

Para o teste mais amplo, sem pressupor a ordem de 2, medimos $D^{(n-1)/3}$. Nesse caso existe uma terceira possibilidade. A ação é a identidade exatamente quando $n=X^2+27Y^2$ com $X,Y$ inteiros. A classificação completa, incluindo as hipóteses, está na [nota matemática](orientacao.md).

## Modelos para os próximos testes

O censo fixa $c=7$, $p,n$ primos, $p\equiv7\bmod24$, $n<p$, $n-1=192R$ e $\gcd(R,6)=1$. Exigimos então os períodos individuais $32R$ e $3R$. Os seis modelos abaixo satisfazem essas condições e também tiveram período $96R$ nas duas composições. Só três reproduzem o sentido da rotação da secp256k1.

| $p$ | $n$ | $R$ | $(p+n)\bmod9$ | $D^R$ | Uso |
| ---: | ---: | ---: | ---: | --- | --- |
| 33.424.351 | 33.412.801 | 174.025 | 2 | Direta | Primeiro contraexemplo à suficiência dos períodos |
| 248.310.679 | 248.280.001 | 1.293.125 | 2 | Direta | Controle |
| **307.149.487** | **307.128.769** | **1.599.629** | **5** | **Inversa** | **Menor modelo compatível no censo** |
| 561.370.399 | 561.354.817 | 2.923.723 | 2 | Direta | Controle |
| 588.521.383 | 588.520.897 | 3.065.213 | 5 | Inversa | Reprodução |
| 971.116.423 | 971.102.401 | 5.057.825 | 5 | Inversa | Reprodução |

Para uma hipótese que dependa da orientação, comece com $p=307\,149\,487$ e compare com $p=33\,424\,351$. Eles têm as mesmas razões de períodos em relação a $R$ e dão respostas opostas no teste de rotação. A semelhança se restringe às propriedades explicitadas na tabela.

## O que medimos

### 1. Controle dos seis modelos antigos

O [programa de projeções](projecao.cpp) compara a tangente afim com duas expressões racionais independentes em cada um dos 3.223.752 pontos afins do conjunto anterior. Para $u=x^3$,

$$
x(2P)=\frac{x(u-56)}{4(u+7)},\qquad
x(2P)^3=\frac{u(u-56)^3}{64(u+7)^3}.
$$

O programa percorreu as permutações e contou as inversões de sinal em cada ciclo. O [registro](registros/projecao.csv) mostra inversão em todos os seis modelos. Quatro deles já tinham duas órbitas conjuntas. Contar somente as componentes também seria um filtro insuficiente.

### 2. Busca por norma e auditoria geométrica

[perfis.py](perfis.py) percorre $4p=t^2+3B^2$ com $t=p+1-n\equiv7\bmod24$ e $B$ ímpar positivo. Usa resíduos de quadrados para selecionar candidatos, depois [caracteres cúbicos e quadráticos](../README.md) para identificar a curva de coeficiente 7. [reserva.py](reserva.py) aplica o mesmo método à faixa adicional e registra os modelos que acertam os dois períodos individuais. A regra de orientação foi sugerida pelo caso da primeira faixa. A segunda faixa foi examinada separadamente, sem excluir as orientações discordantes. Não houve pré-registro ou revisão externa.

[geometria.cpp](geometria.cpp) percorre os pares de norma sem os pré-filtros de caracteres. Para cada par de primos, escolhe o primeiro ponto afim por abscissa e verifica se $[n]P=O$. Se isso ocorre, a ordem desse ponto é $n$. O [limite de Hasse](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf) é menor que $2n$ em todos os pares considerados, logo a ordem da curva é exatamente $n$. Se a curva tivesse ordem $n$, o teste necessariamente passaria. Isso evita contar bilhões de pontos para cada modelo.

Em cada modelo aprovado, o código compara $[2^{(n-1)/3}\bmod n]P$ com $P,\rho(P),\rho^{-1}(P)$. Como a ordem é prima, uma igualdade desses endomorfismos no ponto escolhido determina a ação no grupo todo. O resíduo da soma módulo 9 não participa dessa medição.

| Faixa de $p$ | Pares de norma após congruências | Pares de primos | Modelos de coeficiente 7 | Identidade | Direta | Inversa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $2^{20}\le p<2^{26}$ | 26.033 | 865 | 152 | 50 | 57 | 45 |
| $2^{26}\le p<2^{30}$ | 396.371 | 10.207 | 1.748 | 537 | 642 | 569 |
| **Total** | **422.404** | **11.072** | **1.900** | **587** | **699** | **614** |

A [conferência Python](validar.py) comparou as ações com a classificação e com o cálculo por inteiros de Eisenstein. Não houve divergências. Em 41 modelos com $2^{3R}\equiv1$ e $2^R\not\equiv1\bmod n$, também repetimos a fórmula de duplicação em abscissas projetivas exatamente $R$ vezes. Foram **111.445.403 duplicações diretas**, sem reduzir o número de iterações. A abscissa distingue as três rotações. A medição afim verifica também a ordenada.

Como controle adicional, aplicamos as identidades aritméticas às 375 classes de ordem prima do [arquivo anterior](../../registros/sexticas.csv), que inclui outros coeficientes. A contagem foi de 112 identidades, 133 rotações diretas e 130 inversas. Esses testes não entram nos 1.900 modelos acima.

[Primeira faixa](registros/perfis.csv) · [Cinco aprovados pelos períodos na faixa adicional](registros/reserva.csv) · [Medições geométricas e ponto de cada modelo](registros/geometria.csv)

### 3. Interseções de ciclos

No modelo cíclico, ponha $H=\langle p\rangle$ e $J=\langle2\rangle$ em $\mathbb F_n^\times$. Como as ordens são $32R$ e $3R$, temos $\#(H\cap J)=R$ e $\#(HJ)=96R$. Os ciclos são classes laterais dos respectivos subgrupos. Duas dessas classes se encontram se e somente se pertencem à mesma classe de $HJ$. Cada interseção não vazia tem exatamente $R$ elementos.

Para a menor curva que reproduz os períodos, $p=33\,424\,351$, [incidencia.cpp](incidencia.cpp) percorreu o grupo cíclico abstrato e as duas projeções. Cada componente é um grafo bipartido completo. Em pontos há 3 ciclos de $T$ e 32 de $D$ por componente, em $x$ são 3 e 16 e em $x^3$ são 1 e 16. As duas componentes e o peso de 174.025 por aresta foram [medidos diretamente](registros/incidencia.csv). Esse teste usa resíduos do modelo abstrato, sem converter pontos de carteiras em escalares.

**As ordens individuais não garantem o período da composição.** Em [produto.md](produto.md) há uma prova e um contraexemplo. O verificador também testa $n=196\,033$, $d=2$ e dois multiplicadores abstratos, $t=23$ e $t=7\,270$. As ordens individuais coincidem, mas as ordens de $td$ são 98.016 e 96. Para a secp256k1 as duas composições foram verificadas separadamente no Lean.

## Reprodução e limites formais

Na raiz do repositório, com GNU Make, GCC com OpenMP, Python 3.10 ou posterior e Lean 4.30.0-rc2, use

```sh
cd experiments/zhang-reproduction/laboratorio-j0
make -j2 duplo OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0:quarantine_size_mb=64 make duplo-sanitizar OMP_NUM_THREADS=9
```

O primeiro alvo recompila o módulo [Periodo.lean](../Periodo.lean) como dependência e executa só a nova bateria. Os alvos `duplo-dados` e `duplo-lean` podem ser usados separadamente. Os registros recalculados em `.build/duplo/` devem bater byte a byte com os publicados. O segundo comando executa AddressSanitizer e UndefinedBehaviorSanitizer, com teste de vazamentos desativado.

[Duplo.lean](Duplo.lean) e [Composicao.lean](Composicao.lean) acrescentam **17 teoremas públicos**. O [verificador](provas.py) consulta as dependências de axiomas dos módulos compilados. Estão formalizados os períodos aritméticos, as congruências das projeções, a impossibilidade da negação por duplicações, a redução de uma identidade módulo 9 e a congruência de orientação da secp256k1. A interpretação por endomorfismos, os argumentos com somas de Jacobi e a classificação geral estão demonstrados em texto. Não há alegação de pioneirismo nem de quebra criptográfica.
