# A4 · Quando a interpolação volta ao anel de entrada

**Resultado.** A passagem algébrica dos §§15.2 e 23.4 é válida sob as hipóteses abaixo. Na seleção por traço do §8.3, identificamos quando um ponto que não é raiz passa até pelos testes de todos os graus. Se a derivada for invertível no ponto, o teste completo distingue as raízes. Os controles negativos retiram hipóteses ou mudam a ordem das operações. Nenhum refuta a v1.

[Fonte de Kiltz v1, fourfold.tex](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex) · [Registro prévio](pre.md) · [Etapa 15](../../etapa15/grade.md)

## A4-C · Conservadora · Teorema algébrico e aplicação condicional

Se $Ac=b$ admite solução inteira, suas diferenças percorrem $\ker_{\mathbb Z} A$. Uma linha de avaliação $y$ sobre qualquer anel comutativo dá o mesmo valor para todas as soluções se e só se pertence ao módulo gerado por
$\operatorname{row}_{\mathbb Q}(A)\cap\mathbb Z^n$.
De fato, na forma de Smith $UAV$ de posto $r$, as diferenças nas novas coordenadas são livres nas últimas $n-r$ posições e nulas nas demais. Portanto $yV$ deve ter as últimas posições nulas. As primeiras $r$ linhas da identidade geram exatamente a saturação nessas coordenadas. As mudanças unimodulares continuam invertíveis em todo anel.

No §15.2, suponha que a identidade complexa valha para cada solução inteira e que a tupla estrutural tenha o levantamento integral declarado com $H\ne0$. Em cada componente do §23.4 a injeção do corpo de definição em $\mathbb C$ traz a igualdade de volta ao levantamento. Avaliar polinômios inteiros com os mesmos representantes externos comuta com reduzir módulo $p^a$. A extensão não ramificada preserva a valoração, logo $\mathcal O\cap p^a\mathcal O'=p^a\mathcal O$. A igualdade desce e vale no produto. Isso garante a independência sem inverter os pivôs. O corte de Fourier e a existência geométrica desses levantamentos permanecem hipóteses.

Reduzir o sistema cedo perdeu a independência em **96 de 7.728** pares de linha e avaliação. Por exemplo, $2x+2y=0$ implica $x+y=0$ nos inteiros. Módulo 4 admite também $(2,0)$.

## A4-E · Experimental · Contagem demonstrada e conferida

Em $(\mathbb F_{p^d})^r$ uma tupla gera o produto sobre $\mathbb F_p$ se e só se seus polinômios mínimos têm grau $d$ e são distintos. O núcleo da avaliação conjunta é gerado pelo mínimo múltiplo comum deles. A dimensão da imagem é seu grau, igual a $rd$ exatamente nessas condições.

Para $I$ irredutíveis mônicos de grau $d$, há $d^r I(I-1)\cdots(I-r+1)$ geradores, pois cada polinômio escolhido tem $d$ raízes. A contagem zera para $r>I$. Em qualquer levantamento livre módulo $p^2$, o determinante da base de potências é unidade exatamente quando sua redução é não nula. Cada gerador residual fornece $p^{rd}$ levantamentos geradores.

Em **2.666 de 14.558** tuplas, cada componente gerou seu fator e a tupla falhou no produto. Por exemplo, em $\mathbb F_4^2$ os geradores locais têm o mesmo polinômio mínimo. O §23.4 exige a base conjunta ou restringe a álgebra antes de fixar os representantes.

## A4-R · Radical · Critério exato de seleção por traço

Sobre qualquer anel comutativo, escreva $f(T)=\sum_{i=0}^n c_iT^{n-i}$, $c_0=1$, $n>0$, e $t=T\bmod f$. Seja $q_a(T)=(f(T)-f(a))/(T-a)$ a diferença dividida polinomial. Então

$$
\operatorname{Tr}(q_a(t)g(t))=f'(a)g(a)\quad\text{para todo }g
\quad\Longleftrightarrow\quad
f(a)(n-k)c_k=0\quad(0\le k<n).
$$

**Prova.** Para a matriz companheira $C$, $(XI-C)q_X(C)=f(X)I$ implica $q_X(C)=\operatorname{adj}(XI-C)$ por cancelamento do mônico $f(X)$. Derivar o determinante dá $\operatorname{Tr}(q_X(t))=f'(X)$. Comparando coeficientes de $X^{n-1-k}$ e escrevendo $s_j=\operatorname{Tr}(t^j)$ obtemos

$$
(n-k)c_k=s_k+\sum_{i<k}c_{k-i}s_i .
$$

Essa transformação triangular conserva o anulador comum. Para $L_j=\operatorname{Tr}(q_a(t)t^j)$ temos $L_0=f'(a)$ e $L_{j+1}=aL_j-f(a)s_j$. Logo a igualdade até grau $n$ equivale a $f(a)s_j=0$ para $j<n$. A relação $f(t)=0$ estende o anulamento a todos os graus. A linearidade conclui a prova. [Lean](Seletor.lean) verifica a equivalência finita e a extensão sob essas relações.

Se $f'(a)$ é unidade, o critério força $f(a)=0$. Entre **105.059** pares de polinômio e ponto, passaram 1.562 não raízes, nenhuma com derivada invertível. Em 1.538 delas a derivada era um polinômio não nulo. Módulo 4, $f=T^2+1$ e $a=1$ dão $f(a)=f'(a)=2$ e passam.

Com derivada invertível, **1.996** casos precisaram do último monômio. Módulo 4, $f=T^2+T+2$ e $a=0$ dão traços $1,0,2$ contra $1,0,0$. Em geral, para $n\ge2$ e um primo $p\mid n$, tome $T^n+T+1$ em $\mathbb F_p$ com $a=0$. O primeiro coeficiente não nulo de $f'$ na ordem acima é o último. Portanto o teste até grau $n-1$ pode falhar mesmo com derivada unitária.

## Reprodução

Execute `sh verificar.sh` nesta pasta com Python 3 e Lean 4.30.0-rc2 já instalados. O [verificador](verificar.sh) confere o hash prévio e compara as saídas de [Python](conferir.py) e Lean com os [controles sintéticos](registros/controles.txt) e o [registro de axiomas](registros/lean.txt). Os totais contam configurações dos domínios pré-fixados.
