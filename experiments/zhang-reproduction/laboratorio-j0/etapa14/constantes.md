# Auditoria das constantes publicadas

**O $\sqrt6$ é uma alegação publicada para certas famílias com multiplicação complexa. A conta de minimização confere sob as hipóteses propostas.** A análise abaixo distingue a avaliação dessa expressão da verificação de que o procedimento de cada autor respeita a expressão.

[Prova algébrica em Lean](Taxa.lean) · [Perfis exatos](registros/perfis.csv) · [Exemplos de fatores](registros/fatores.csv) · [Análise da fita](fita.md)

## 1. Mapa das evidências

| Trabalho consultado em 16/12/2026 | Escopo | O que está documentado |
|---|---|---|
| [Zhang, v1, teoremas 1.1 e 1.2](https://hexagonmath.org/2612.02490v1) | Curvas gerais sobre corpos finitos, pior caso determinístico, uma fita | O teorema formal de existência deixa a constante livre. A segunda demonstração propõe $\sqrt{12}$. O [suplemento](../../../../lean/ec-dlog-sqrt12/README.md#L5-L13) verifica implicações condicionais. |
| [Chai e Fan, apêndice A.1](https://github.com/raullenchai/open-research/blob/ef6b9a3fb03d7ec797dee79c47ac712228a87524/secp256k1-lhalf/README.md#L117-L125) | Famílias ordinárias sobre corpos primos, discriminante CM limitado e gerador separável racional de grau ímpar limitado | Os autores enunciam $\sqrt6$. O escopo excede os dois casos especiais examinados em detalhe na proposta abaixo. |
| [Horsmalahti, nota §4–5](https://github.com/panuhorsmalahti/ecdlp-cm-lhalf-improvements/blob/ee16f787c941e21e4d1ee84e00d6400a0ab3a903/NOTE.md#L325-L394) e [PR 6](https://github.com/kzoacn/math/pull/6) | Famílias ordinárias $j=0,1728$ sobre corpos primos, com condições de admissibilidade | O autor propõe $\sqrt6$ em uma fita. O [argumento de custo](https://github.com/panuhorsmalahti/math/blob/d73166f1eeca7b13b54098f88052457e3f6c3430/experiments/ec-dlog-sqrt12/CM_RANK4.md#L101-L128) reaproveita resultados da v1. O PR estava em rascunho. |
| [Kiltz, v1, teorema 1.1, corolário 1.2 e observação 1.3](https://hexagonmath.org/pdf/2612.03048v1#page=1) | Tempo em bits, com distinção entre informação de ordem disponível e entradas gerais | Anuncia $L_q[1/2,2]$ em pior caso determinístico com a fatoração prima da ordem da base ou da curva. Sem ela, anuncia tempo esperado Las Vegas. No caso de ordem prima conhecida $\ell$, com pertinência ao subgrupo e relação polinomial entre os comprimentos, o parâmetro é $\ell$. |

A [ficha de Kiltz](https://hexagonmath.org/2612.03048v1) declara texto majoritariamente gerado por IA sem validação humana no depósito. A leitura aqui cobre a alegação, as hipóteses do enunciado e partes da análise de custo. O valor 2 não foi reproduzido por nossa formalização. O modelo de tempo em bits desse enunciado não foi identificado automaticamente com o modelo de fita única de Zhang. Uma comparação direta exigiria demonstrar a tradução de custos, controlar a parametrização por $q$ ou $\ell$ e manter as mesmas promessas de entrada.

A [reprodução independente de Lean no Linux](https://github.com/kzoacn/math/issues/2#issuecomment-7788441971) confirma as declarações existentes e ressalva as hipóteses do teorema 1.2. O [PR 4](https://github.com/kzoacn/math/pull/4) descreve outro resultado com [custos atribuídos a operações aritméticas](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/PAPER.md#L1-L20). O vínculo desses preços com instruções primitivas ou transições de uma cabeça ainda precisaria ser justificado.

## 2. Reconstrução da conta

Escreva $n=3+\lceil\log_2 q\rceil$, $X_n=\sqrt{n\log_2 n}$ e $D_*=2^{O(\sqrt n)}$. Usamos $x=\lim\log_2 Y/X_n>0$. Assim $d\sim x^{-1}\sqrt{n/\log_2 n}$ segundo a [parametrização da v1](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/search.tex#L25-L37). A letra usada para a constante de escala varia entre os artigos. Nesta nota $x$ corresponde ao inverso do parâmetro de Zhang.

- A [contagem externa](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L17-L33) dá $D_*Y^8$ operações com varredura $D_*Y^2$. O produto tem potência 10.
- As chamadas são no máximo $D_*Y^2$. A [cota de frequências](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/arithmetic.tex#L85-L95) por chamada é $D_*Y^4$. As potências somam 6. O uso de dados locais permite separar a varredura longa dessa parcela, sob a hipótese de confinamento.
- O [teorema das janelas](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/windows.tex#L1-L14) usa como dimensão o **número efetivo de intervalos**. Chamamos esse número de $u$. As funções afins podem ser dependentes. O [fim da seção 6](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/shells.tex#L128-L135) deixa um indicador por quociente na construção original.
- Para $u=O(d)$ e $\log_2 L=O(X_n)$, a parcela por frequência é limitada por $D_* n^{u/2}$. Com efeito, elevar $O(X_n)$ à potência $u$ acrescenta, além de $n^{u/2}$, um fator cujo logaritmo é $O(u\log\log n)=O(\sqrt n)$. A cota usa também a dimensão $O(\sqrt n)$ e a precisão polinomial indicadas no teorema e na [análise local](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L68-L102).

A v1 usa $u\le d$. A proposta CM usa $u\le d/2+O(1)$, preservando as demais cotas. No segundo caso, o adicional constante custa no máximo um fator polinomial. A própria [issue 5](https://github.com/kzoacn/math/issues/5) identifica a passagem à nova representação e a compatibilidade com os lemas anteriores como pontos para revisão. Confirmamos a dependência do teorema das janelas em $u$. Não estabelecemos a redução algébrica completa, sua validade em toda especialização, nem o controle uniforme de todas as entradas, precisões e endereços visitados.

## 3. Um teste para evitar a troca indevida de constantes

Use $r=2$ para a v1 e $r=1$ para o custo proposto em CM. O símbolo $r$ é apenas um rótulo de perfil. As expressões são

$$
T\le D_*(Y^{10}+Y^6n^{rd/4}),\qquad
F_r(x)=\max\left(10x,6x+\frac r{4x}\right).
$$

O logaritmo da soma difere do maior logaritmo por no máximo um bit. Tome $z>0$ tal que $24z^2=r$. A identidade

$$
4x\left(6x+\frac r{4x}-12z\right)=24(x-z)^2
$$

mostra que a segunda parcela vale pelo menos $12z$, com igualdade só em $x=z$. Ali $10z<12z$. Assim o mínimo do perfil é $12z=\sqrt{6r}$. Os lemas `minimo`, `unico` e `atinge` verificam essas afirmações após remover denominadores.

| Custo assumido | Escala $x^2$ | Quadrado da parte externa | Quadrado da parte dos nós | Constante da expressão |
|---|---:|---:|---:|---:|
| v1 | $1/12$ | $25/3$ | $12$ | $\sqrt{12}$ |
| v1 | $1/24$ | $25/6$ | $27/2$ | $\sqrt{27/2}$ |
| Proposta CM | $1/12$ | $25/3$ | $27/4$ | $10/\sqrt{12}$ |
| Proposta CM | $1/24$ | $25/6$ | $6$ | $\sqrt6$ |

Os dois casos cruzados são controles. Na terceira linha a parcela externa domina. Na segunda, alterar a escala sem mudar a hipótese sobre os nós até piora a expressão. [Taxa.lean](Taxa.lean) e [frações exatas](registros/perfis.csv) verificam essas comparações. Nada nessa minimização estabelece uma cota inferior para o problema.

## 4. Um fator pode preservar a constante sem caber em $D_*$

Um número fixo de produtos de fatores $2^{O(\sqrt n)}$ volta a caber em $D_*$. Isso requer constantes uniformes. Também é preciso distinguir a soma de chamadas da multiplicação de limites em laços aninhados. A [conta da fita](fita.md) trata dessa distinção no caso das varreduras.

Como controle, suponha $k$ intervalos adicionais na expressão de custo. O multiplicador seria $F=n^{k/2}$. Para $\log_2 F=O(\sqrt n)$ precisamos de $k=O(\sqrt n/\log_2 n)$. Para preservar apenas a constante de $L$, basta $k=o(\sqrt{n/\log_2 n})$.

A diferença pode ser exibida sem arredondamento. Para $m=2^j$, $j\ge1$, tome $n=2^{m^4}$, $d_0=\sqrt n/m^2$ e $k=\sqrt n/m^3$. Temos $k/d_0=1/m\to0$, mas

$$
\frac{\log_2 F}{\sqrt n}=\frac m2\to\infty,
\qquad
\frac{\log_2 F}{X_n}=\frac1{2m}\to0.
$$

O exemplo é um teste de uma inferência mais ampla. A hipótese aditiva $O(1)$ explicitada na proposta CM passa nos dois critérios. O [registro simbólico](registros/fatores.csv) usa apenas razões inteiras ou racionais. Nenhuma entrada desse tamanho foi processada.
