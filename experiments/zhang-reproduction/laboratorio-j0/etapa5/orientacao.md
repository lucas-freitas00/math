# A rotação de duplicação prevê quantos núcleos existem

Seja $E:y^2=x^3+b$ com $p>3$ primo, $p\equiv 1\pmod 3$, $b\ne0$ em $\mathbb F_p$ e $n=\#E(\mathbb F_p)>3$ primo. Mantemos $n\ne p$ como no censo. Defina $m=(p-1)/3$, $\gamma=b^m$, $\rho(x,y)=(\gamma x,y)$ e $D(P)=[2]P$. Como $E(\mathbb F_p)$ tem ordem ímpar, $b$ não pode ser cubo. Caso contrário haveria um ponto com $y=0$. Portanto $\gamma$ tem ordem 3. A rotação não fixa nenhum ponto afim, pois $x=0$ daria um ponto de ordem 3. Em particular $3\mid n-1$.

**Proposição.** Há quatro núcleos de ordem 3 estáveis pelo Frobenius exatamente quando a ação de $D^{(n-1)/3}$ é $\rho^{-1}$ em $E(\mathbb F_p)$. Nos demais casos há apenas um. Mais precisamente, as condições seguintes são equivalentes.

1. Existem quatro núcleos estáveis, contados como subgrupos geométricos.
2. $-4b$ é um cubo em $\mathbb F_p$.
3. $9\mid 2p+2-n$.
4. $p+n\equiv5\pmod 9$.
5. $D^{(n-1)/3}=\rho^{-1}$ no grupo racional.

As quatro primeiras equivalências admitem um argumento elementar em curvas. A última usa a [dedução anterior por somas de Jacobi](../bitcoin/duplo/orientacao.md). O número de núcleos não é o número de curvas de destino não isomorfas.

## Prova por torção quadrática

A [equação para os núcleos](geometria.md) é $a(a^3+4b)=0$. Como o corpo contém as raízes cúbicas da unidade, existem zero ou três raízes não nulas. Isso dá 1 ⇔ 2.

Tome um não quadrado $d$ e a torção quadrática $E':y^2=x^3+b'$ com $b'=d^3b$. A troca $x\mapsto dx$ multiplica o lado direito por $d^3$. Por soma de caracteres quadráticos, $\#E'(\mathbb F_p)=2p+2-n$. Como $b$ não é quadrado, $b'$ é quadrado. Também $-3$ é quadrado, pois o polinômio $X^2+X+1$ tem raízes no corpo.

Quando $-4b$ é cubo, os pontos de ordem 3 de $E'$ têm abscissas $0$ ou as três raízes de $a'^3=-4b'$. As ordenadas têm quadrados $b'$ e $-3b'$, respectivamente. Os oito pontos são racionais. Com o infinito, dão um subgrupo de ordem 9, provando 2 ⇒ 3.

Reciprocamente, se $9\mid\#E'(\mathbb F_p)$ e faltasse algum ponto de 3-torção, a parte 3-primária do grupo abeliano finito seria cíclica. De fato, dois fatores cíclicos não triviais já dariam nove pontos anulados por 3. No caso cíclico há um único subgrupo de ordem 9. A rotação $\phi(x,y)=(\beta x,y)$, com $\beta$ de ordem 3, preserva esse subgrupo e nele age por algum inteiro $k$ módulo 9.

A relação $1+\phi+\phi^2=0$ segue da reta horizontal pelos três pontos, com multiplicidade três se $x=0$. Logo $k^2+k+1\equiv0\pmod 9$. Isso exigiria $k\equiv1\pmod3$, mas para $k=1+3h$ o polinômio vale 3 módulo 9. A contradição prova que toda a 3-torção é racional em $E'$, logo $-4b'$ e $-4b$ são cubos.

Por fim $(2p+2-n)+(p+n)=3p+2\equiv5\pmod 9$, o que prova 3 ⇔ 4. A tabela de orientação demonstrada na [rodada passada](../bitcoin/duplo/orientacao.md#3-regra-módulo-9) identifica 4 e 5.

## Uma expressão para os três casos

A ação admite uma fórmula que depende só de $p$ uma vez dadas as hipóteses e a potência da duplicação.

$$
\boxed{\quad D^{(n-1)/3}(x,y)=\left(2^{-(p-1)/3}x,\ y\right)\quad}
$$

O escalar da abscissa está em $\mathbb F_p$. O expoente da duplicação usa a ordem $n$ do grupo. A conclusão vale para pontos afins **racionais** e o infinito é fixo.

Na [notação da demonstração por Jacobi](../bitcoin/duplo/orientacao.md), escreva $\pi=A+B\phi$ para o Frobenius, com $\rho=\phi^e$. Usamos dois resultados daquela demonstração, $A+B\equiv-1\pmod3$ e $D^{(n-1)/3}=\phi^{-B-e}$ no grupo racional. Em $E[3]$, a igualdade $(\phi-1)^2=-3\phi$ dá

$$
\pi=-1+B(\phi-1)=-\phi^{-B}.
$$

Escolha agora no fecho algébrico um ponto $Q$ de ordem 3 com $x(Q)=a\ne0$. Da imagem de sua abscissa por $\pi$ resulta $a^p=\beta^{-B}a$. De $a^3=-4b$ e $m$ par, obtemos

$$
\beta^{-B}=(-4b)^m=(2^m)^2\gamma.
$$

Escrevendo $2^m=\beta^d$ e $\gamma=\beta^e$, temos $2d+e\equiv-B\pmod3$. Portanto $d\equiv B+e\pmod3$, de onde sai a expressão em destaque. Em particular $2^m=\gamma$ equivale à existência dos três núcleos adicionais. A expressão também distingue as outras duas ações quando esses núcleos faltam.

**Exemplo.** Em $p=13$, $b=2$, $n=19$, os núcleos têm $a=0,7,8,11$. Obtemos $\gamma=3$ e $2^{-4}=9\bmod13$. Assim $D^6(1,4)=(9,4)$, a rotação inversa.

## Verificação e alcance

[Residuos.lean](Residuos.lean) verifica quatro passos de aritmética modular. A teoria de curvas e a identidade anterior de Jacobi são argumentos em texto. [criterios.py](criterios.py) compara a fórmula em $p$ com duplicações diretas em 74 curvas pequenas e com as ações afins do [arquivo de 1.900 medições](../bitcoin/duplo/registros/geometria.csv), sem executar de novo o programa anterior. Cada curva pequena tem ordem prima, então uma igualdade de homomorfismos em um ponto não nulo basta.

O [registro](registros/criterios.txt) distingue a contagem de núcleos da contagem de pontos para os quais os cubos das abscissas continuam iguais após o quociente. A primeira é determinada pela orientação inversa. A segunda varia até entre os três modelos com essa mesma orientação. O argumento combina fatos clássicos sobre a torção e o cálculo da etapa anterior. Não reivindicamos prioridade bibliográfica.
