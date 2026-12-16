# O que muda quando usamos a matemática da secp256k1?

**[Rodada seguinte com duplicação e rotação](duplo/README.md)** · Os seis modelos desta página reproduzem a dinâmica de $T$. Todos invertem o sinal no primeiro retorno em $x$ por duplicações, enquanto a secp256k1 preserva o sinal. A nova seleção acrescenta esses testes.

**16 de dezembro de 2026** · [Provas Lean](Periodo.lean) · [Resultados exatos](registros/relatorio.txt) · [109 curvas pequenas](registros/ciclos.csv) · [Rodada anterior](../resultados.md)

**Nenhuma potência do Frobenius conjugado realiza a rotação de ordem 3 da secp256k1 em um ponto racional diferente do infinito.** Mesmo identificando as duas ordenadas de cada abscissa, a rotação continua fora do ciclo. Essa restrição dá um teste para ideias que tentem substituir uma simetria pela outra.

A [rodada anterior](../classificacao.md) mostrou que, em certas curvas pequenas, o conjugado pode dar a resposta esperada em todos os pontos. No grupo racional da secp256k1, uma única aplicação já distingue qualquer ponto afim, até se a comparação guardar somente $x^3$. O interesse aqui é saber se a distinção desaparece depois de várias aplicações.

## Comparação dos três experimentos

Seja $E:y^2=x^3+7$ sobre $\mathbb F_p$. Usamos o primo $p$, a ordem prima $n$ e o cofator 1 publicados em [SEC 2 v2, §2.4.1](https://www.secg.org/sec2-v2.pdf#page=13). O Frobenius $\pi$ fixa cada ponto racional. A isogenia dual $T=\bar\pi$ satisfaz $\pi T=T\pi=[p]$, portanto $T(P)=[p]P$ nesses pontos. O experimento itera **a dual**. O ponto no infinito fica fora de todas as contagens de ciclos.

Ponha $K=\operatorname{ord}_n(p)$, o menor inteiro positivo para o qual $p^K\equiv1\pmod n$. O valor é conhecido como grau de imersão do subgrupo de ordem $n$ quando $p$ e $n$ são coprimos. O número da secp256k1 já consta em [Introduction to mathematical cryptography, Lecture 4](https://swc-math.github.io/aws/2026/PAWSKunzweiler/2025PAWSKunzweilerHandout4.pdf#page=14). Nossa verificação por aritmética inteira dá

$$
K=\frac{n-1}{6},\qquad
p^{K/2}\equiv-1\pmod n,\qquad
\gcd(K,6)=2.
$$

| O que precisa voltar ao valor inicial | Pontos por valor | Primeiro retorno | Quantidade de ciclos |
| --- | ---: | ---: | ---: |
| Ponto completo $(x,y)$ | 1 | $(n-1)/6$ | 6 |
| Coordenada $x$ | 2 | $(n-1)/12$ | 6 |
| Coordenada $x^3$ | 6 | $(n-1)/12$ | 2 |

**Leitura para Bitcoin.** A [BIP 340](https://bips.dev/340/) usa a coordenada $x$ e a convenção de escolher $y$ par. O par de pontos $P,-P$ compartilha a mesma abscissa. Na metade do ciclo de pontos completos, $T^{K/2}(P)=-P$. A abscissa já voltou, mas o ponto mudou de sinal. A BIP 340 não itera $T$. A terceira linha é uma projeção matemática criada para o teste. Ela não é a codificação de chave pública do protocolo.

O [código de libsecp256k1](https://github.com/bitcoin-core/secp256k1/blob/master/src/scalar_impl.h) descreve a rotação $\phi(x,y)=(\beta x,y)$ e seu multiplicador $\lambda$, raízes cúbicas primitivas da unidade nos corpos de ordens $p$ e $n$ respectivamente. As duas operações têm papéis diferentes. Tanto $\phi$ quanto o conjugado agem no mesmo grupo, mas as potências do segundo nunca reproduzem a primeira. Isso delimita uma hipótese sobre a dinâmica de pontos racionais. Não avalia a dificuldade geral do logaritmo discreto, os custos das propostas de Zhang ou a segurança de carteiras.

## Por que agrupar seis pontos não divide o período por seis

Como $n>3$ é primo, todo ponto racional não nulo tem ordem $n$. Não há pontos afins com $y=0$ ou $x=0$, que teriam ordem 2 ou 3. Assim a ação de $\{\pm1,\pm\phi,\pm\phi^2\}$ é livre. A igualdade de $x^3$ identifica exatamente esses seis pontos, pois duas abscissas não nulas com o mesmo cubo diferem por uma raiz cúbica da unidade. O sinal distingue as duas ordenadas.

No grupo cíclico de ordem prima, $\phi$ age como um escalar de ordem 3. As três comparações identificam os pontos que diferem por escalares no subgrupo de ordem $d=1,2,6$ de $\mathbb F_n^\times$. Como $T$ comuta com eles, cada comparação define uma permutação dos valores observados. Há um retorno no passo $j$ precisamente quando

$$
(p^j)^d\equiv 1\pmod n
\quad\Longleftrightarrow\quad
K\mid dj.
$$

O período é $L_d=K/\gcd(K,d)$ e o número de ciclos é $(n-1)/(dL_d)$. Em particular, para a secp256k1 vale $3\nmid K$. Se $p^j$ fosse uma rotação de ordem 3, teríamos $K\mid 3j$ e por isso $K\mid j$, o que daria a identidade. Se fosse uma rotação com sinal negativo, $K\mid 6j$ implicaria $K\mid 2j$, permitindo apenas os sinais $\pm1$. Por isso a rotação permuta os seis ciclos de abscissas em dois trios, sem encurtar o período de cada um.

O [critério anterior](../criterio.md) pode agora ser reforçado para esses parâmetros. O teste $\gcd(n,p^6-1)=1$ já exclui coincidências imediatas nas três comparações. A prova do período exato exclui todos os retornos mais curtos. Nenhum desses períodos representa uma estimativa de custo para outros algoritmos.

## O que foi provado no Lean

[Periodo.lean](Periodo.lean) usa Lean 4.30.0-rc2 com a biblioteca padrão e contém **17 teoremas públicos**. O [registro de axiomas](registros/lean.txt) foi obtido com avisos tratados como erros. O cálculo de potências usa uma função de exponenciação modular demonstrada correta e redução pelo núcleo do Lean.

1. **Primalidade.** A prova de Lucas estabelece que um elemento de ordem $q-1$ módulo $q$ certifica que $q$ é primo. Uma cadeia de 80 certificados fornece $p$, $n$ e os fatores primos necessários. O [CSV de certificados](pratt.csv) reproduz a lista do arquivo Lean, com multiplicidades compactadas. Veja também [Pomerance, Very Short Primality Proofs, introdução](https://math.dartmouth.edu/~carlp/PDF/paper62.pdf).
2. **Ordem exata.** O Lean verifica a decomposição de $K$, o retorno em $K$ e a ausência de retorno em $K/q$ para cada primo $q\mid K$. O teorema `periodo` demonstra para **todo** natural $j$ que $p^j\bmod n=1$ se e somente se $K\mid j$.
3. **Simetrias.** Os teoremas `periodo_x` e `periodo_x3` provam as equivalências aritméticas para $2j$ e $6j$. O teorema `sem_rotacao` demonstra a equivalência dos retornos em $3j$ e $j$. O teorema `sinal` verifica o resíduo $-1$ na meia-volta.
4. **Classe do coeficiente 7.** O teorema `classe_sete` verifica as identidades inteiras de norma e traço e as congruências dos caracteres quadrático e cúbico para os parâmetros publicados.

A identificação dos grupos de pontos, a interpretação geométrica dos caracteres e a passagem das congruências aos ciclos usam teoria de curvas elípticas em texto. A ordem do grupo da secp256k1 foi tomada do padrão e conferida pelas identidades abaixo. Não formalizamos em Lean a lei de grupo da curva, a implementação do Bitcoin ou um protocolo de assinatura.

## Como escolhemos curvas pequenas mais representativas

O [censo C++20 e OpenMP](ciclos.cpp) considera os 10.253 primos $131\le p<2^{20}$ com $p\equiv7\pmod{24}$. Em cada corpo, usa a equação com coeficiente 7 e conta os pontos por diferenças finitas da função $x^3+7$. O primeiro filtro pede $n$ primo, $n<p$ e $n\equiv1\pmod{24}$, como na [primeira rodada](../README.md). Passaram 109 curvas, 13 até 65.535 e outras 96 acima desse limite.

Para os **49.331.064 pontos afins** dessas 109 curvas, o programa calcula $[p]P$ por somas e duplicações. Constrói as três permutações, confere o tamanho de cada fibra e percorre todos os ciclos sem receber o período previsto. O [verificador em Python](conferir.py) usa a norma de Eisenstein e os caracteres para obter os campos e as ordens. Calcula os períodos por divisores de $n-1$ e confere todas as colunas do CSV. Houve zero divergências.

| Redução do período ao guardar $x^3$, dada por $\gcd(K,6)$ | Curvas |
| ---: | ---: |
| 1 | 1 |
| 2 | 26 |
| 3 | 9 |
| 6 | 73 |

O segundo filtro exige **seis ciclos de pontos completos e o mesmo período para $x$ e $x^3$**, com redução de fator dois. Isso reproduz as três razões da tabela da secp256k1. Nenhuma das quatro curvas estritas originais passa. Seis modelos passaram no intervalo pesquisado.

| $p$ | $n$ | Período em pontos | Período em $x$ e $x^3$ |
| ---: | ---: | ---: | ---: |
| 96.079 | 96.001 | 16.000 | 8.000 |
| 428.863 | 428.137 | 71.356 | 35.678 |
| 435.103 | 434.689 | 72.448 | 36.224 |
| 594.511 | 593.449 | 98.908 | 49.454 |
| 765.823 | 764.089 | 127.348 | 63.674 |
| 907.999 | 907.393 | 151.232 | 75.616 |

**Controle para novas hipóteses.** Usar primeiro $p=96\,079$ como exemplo positivo e $p=121\,591$ como controle. No controle, $n=121\,321$ e $K=20\,220=(n-1)/6$, mas $3\mid K$. O período em $x$ é 10.110 e em $x^3$ cai para 3.370. A rotação fica dentro do ciclo de abscissas. As curvas com $p=317\,431$ e $p=572\,023$ também mostram essa diferença. Uma hipótese que só funciona nesses controles e exige $3\mid K$ já é incompatível com a secp256k1.

As seis selecionadas imitam esta dinâmica específica. A contagem de ciclos e a dimensão do campo são propriedades diferentes. A amostra é finita e selecionada pelos critérios declarados, sem inferência estatística sobre curvas maiores.

## Por que a seleção independente funciona

Se $t=p+1-n$, as congruências e $n<p$ dão $t>1$ e $t\equiv7\pmod{24}$. Como $p\equiv1\pmod3$, escreva $\pi=A+B\phi$ como na [nota de orientação](../criterio.md). Podemos trocar a escolha de $\phi$ por sua conjugada para tomar $B>0$. Temos

$$
4p=t^2+3B^2,\qquad A=(t+B)/2,\qquad
\beta=-A/B\bmod p.
$$

O traço ímpar exige $B$ ímpar. O programa percorre todos os pares possíveis de $t,B$ nesses limites, deduz $p,n$ e aplica o crivo. A norma e a raiz $\beta$ determinada pelo diferencial fixam o candidato a Frobenius a menos de multiplicação pelas seis unidades de Eisenstein. Para fixar a unidade, comparamos duas ações sobre o fecho algébrico, como na [nota das seis classes](../extensao.md).

* Em $(0,y)$ com $y^2=7$, a rotação é a identidade e a ação é multiplicação por $A+B\bmod 3$. Como não pode haver pontos racionais de ordem 3, exige-se $7^{(p-1)/2}=-1\bmod p$ e $A+B\equiv2\bmod 3$.
* Em $(z,0)$ com $z^3=-7$, o Frobenius multiplica $z$ por $7^{(p-1)/3}$. Como $B$ é ímpar, a redução de $A+B\phi$ módulo 2 é $\phi$ se $A$ é par e $\phi^2$ se $A$ é ímpar. Portanto o caráter cúbico deve valer $\beta$ ou $\beta^2$ respectivamente.

A primeira condição distingue os sinais e a segunda distingue as rotações. Na secp256k1, $A$ é ímpar e $\beta^2=-1-\beta$, o que dá a identidade inteira $B(1+7^{(p-1)/3})\equiv A\bmod p$ usada pelo Lean. O [resumo](registros/relatorio.txt) registra os parâmetros e os resíduos que certificam o período.

## Reprodução isolada

Na raiz do repositório, com GNU Make, GCC com OpenMP, Python 3.10 ou posterior e a [versão fixada do Lean](../lean/lean-toolchain), execute

```sh
cd experiments/zhang-reproduction/laboratorio-j0
make -j2 bitcoin OMP_NUM_THREADS=9
ASAN_OPTIONS=detect_leaks=0:quarantine_size_mb=64 make bitcoin-sanitizar OMP_NUM_THREADS=9
```

Use `make bitcoin-dados` para C++ e Python ou `make bitcoin-lean` para as provas. O segundo comando completo executa AddressSanitizer e UndefinedBehaviorSanitizer, sem testar vazamentos. Os arquivos recalculados ficam em `.build/bitcoin/`. A execução não usa rede, carteiras, endereços ou chaves públicas de usuários. A única aritmética de 256 bits desta rodada trata das constantes públicas da curva.
