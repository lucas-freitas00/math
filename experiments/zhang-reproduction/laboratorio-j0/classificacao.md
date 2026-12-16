# Quando nenhum ponto racional distingue os conjugados?

Fixe um primo $p\ge5$ e uma curva elíptica $E/\mathbb F_p$, sem restrições sobre $j$. Sejam $\pi$ o Frobenius, $\bar\pi$ a isogenia dual, $N=\#E(\mathbb F_p)$, $t=p+1-N$ e $m=p-1$. Escreva $H$ para o número de pontos racionais em que $\pi$ e $\bar\pi$ coincidem, **incluindo** $O$. Nos arquivos que contam pontos afins, $C=H-1$.

## Classificação

Calcule $r=(t-2)^2/N$. Há coincidência total, isto é, $H=N$, exatamente nas seguintes situações.

| Valor de $r$ | Condição adicional | Possibilidade de coincidência total |
| --- | --- | --- |
| $0$ | Qualquer $j$ | Sempre |
| $1$ ou $3$ | $j=0$ | Exatamente nessa família |
| $2$ | $j=1728$ em $\mathbb F_p$ | Exatamente nessa família |
| Não inteiro | Qualquer $j$ | Nunca |

Não há outros valores inteiros. A classificação se aplica à torção usando o traço e a ordem da própria torção.

## Demonstração

Em $E(\mathbb F_p)$, $\pi$ age como a identidade e $\bar\pi$ como $[p]$. Logo $H$ conta o núcleo de $[m]$ nesse grupo. Se $H=N$, o grupo está contido em $E[m]$, que tem $m^2$ elementos. Como $m=N+t-2$, temos

$$
N\mid m^2\quad\Longleftrightarrow\quad r\in\mathbb Z.
$$

Além disso $4N-(t-2)^2=4p-t^2>0$ por Hasse e porque $p$ é primo. Assim $0\le r<4$. Quando $r=0$, $m=N$ e o resultado segue do teorema de Lagrange.

**O papel dos automorfismos.** Ponha $f=\pi-1$ e $\bar f=\bar\pi-1$. Ambos têm grau $N$ e $f$ é separável, pois seu diferencial é $-1$. Trabalhe em $\operatorname{End}(E_{\overline{\mathbb F}_p})\otimes\mathbb Q$. O elemento $u=\bar f/f$ está bem definido porque $f\bar f=N$ e $f$ comuta com $\bar f$. Então

$$
u+u^{-1}=\frac{(f+\bar f)^2}{N}-2=r-2.
$$

A igualdade $H=N$ equivale a $u$ ser um automorfismo de $E$ que fixa $O$. De fato, se ela vale, $\bar f$ anula os $N$ pontos do núcleo de $f$. Como o grau é $N$, $\bar f$ também é separável e os núcleos são iguais. Pela unicidade do quociente por um subgrupo finito, $\bar f=v f$ para um automorfismo $v$, logo $u=v$. A recíproca segue da mesma igualdade.

Para $r=1,2,3$, a equação de $u$ é respectivamente $u^2+u+1=0$, $u^2+1=0$, $u^2-u+1=0$. As ordens são 3, 4 e 6. Em característica maior que 3, um modelo curto $y^2=x^3+ax+b$ admite apenas os automorfismos $(x,y)\mapsto(z^2x,z^3y)$ com $z^4a=a$ e $z^6b=b$. Assim, ordens 3 e 6 exigem $a=0$ e ordem 4 exige $b=0$. São precisamente as condições da tabela.

**Por que as condições bastam.** Para $r\in\{1,2,3\}$, temos $r\mid t-2$ porque $r$ é livre de quadrados. Defina $k=(t-2)/r$. Então

$$
N=rk^2,\qquad p=1+rk(k+1).
$$

Se $r=1$ ou 3, segue $p\equiv1\pmod3$. No caso $r=1$, a única outra possibilidade seria $3\mid p$, excluída pela hipótese $p\ge5$. Para $r=2$ temos $p\equiv1\pmod4$. Portanto, na família indicada, existe sobre $\mathbb F_p$ um automorfismo $v$ de ordem 3, 4 ou 6 conforme o caso. Ele comuta com $\pi$ e com $u$. Como $v+v^{-1}=r-2$, temos

$$
(u-v)(u-v^{-1})=0.
$$

Não há divisores de zero nessa álgebra de endomorfismos racionais. Uma isogenia não nula tem inversa racional dada pela dual dividida pelo grau. Logo $u=v$ ou $u=v^{-1}$, o que prova a suficiência.

## A contagem parcial nas candidatas

Escreva $E(\mathbb F_p)\simeq\mathbb Z/d\mathbb Z\oplus\mathbb Z/(N/d)\mathbb Z$, com $d^2\mid N$. Para $r\in\{1,2,3\}$, de $d^2\mid rk^2$ segue $d\mid k$. Como $|k|/d$ é coprimo com $k+1$,

$$
H=\gcd(d,m)\gcd(N/d,m)=d\,|rk|=d\,|t-2|.
$$

Isso explica os quatro resultados de [um mesmo campo e uma mesma ordem](registros/mesma_ordem.txt). Com $p=211$, $N=225$, $t=-13$, $r=1$ e $k=-15$, temos $C=15d-1$. As ordens dos grupos permanecem fixas enquanto seus divisores elementares variam.

| $(a,b)$ | $d$ | $C$ afim | Classes com esse $C$ entre as dez de ordem 225 |
| --- | ---: | ---: | ---: |
| $(1,74)$ | 1 | 14 | 6 |
| $(1,132)$ | 3 | 44 | 2 |
| $(2,116)$ | 5 | 74 | 1 |
| $(0,-7)$ | 15 | 224 | 1 |

## O limite de ordem 6 no lado oposto

Suponha que a coincidência seja total na base. Transporte a torção quadrática para a curva sobre o fecho algébrico. Se $P$ é um ponto da torção em que os conjugados coincidem, temos $\pi(P)=\bar\pi(P)=-P$. Portanto $f(P)=\bar f(P)=[-2]P$. Como $\bar f=uf$,

$$
[2]\,(u-1)P=O.
$$

Isso limita tanto a ordem de cada ponto quanto o tamanho do conjunto. A identidade $(1-u^{-1})(1-u)=4-r$ dá $\deg(1-u)=4-r$ pois o dual do automorfismo é $u^{-1}$. O núcleo de $[2]\,(u-1)$ tem $4(4-r)$ elementos, já que o grau é coprimo com $p$. O subgrupo de coincidências opostas é parte desse núcleo.

| $r$ na base | Consequência para o ponto oposto | Limite para $H$ oposto, com $O$ |
| ---: | --- | ---: |
| 0 | $[4]P=O$ pois $u=-1$ | 16 |
| 1 | $[6]P=O$ | 12 |
| 2 | $[4]P=O$ | 8 |
| 3 | $[2]P=O$ | 4 |

Nas três últimas linhas multiplicamos a relação por $1-u^{-1}$. Em particular, **qualquer ponto de ordem maior que 6 do outro lado distingue os conjugados** sob a hipótese de coincidência total na base. O limite é atingido. Em $p=73$, o modelo $(a,b)=(0,7)$ tem ordem 64 e coincidência total. A classe oposta tem representante $(0,1)$, ordem 84 e 12 coincidências com $O$, entre elas pontos de ordem 6.

Para $p>13$ os dois lados não podem ser totais. Na linha 0 a ordem oposta é $p+3>16$. Na linha 1, $1+k(k+1)>13$ força $k\ge4$ ou $k\le-5$, logo a ordem oposta $(k+1)^2+3$ supera 12. Nas demais, Hasse dá $p+1-2\sqrt p>8$ para $p\ge17$.

## Teste fora do recorte original

O [verificador](cpp/classificacao.py) percorre todos os pares $(a,b)$ não singulares. Agrupa modelos por $(a,b)\mapsto(z^4a,z^6b)$, com $z\in\mathbb F_p^\times$, e escolhe um representante por classe. A cobertura confere $p^2-p$ modelos e $2(p-2)+\gcd(4,p-1)+\gcd(6,p-1)$ classes em cada campo. Nos representantes, mede a ordem de cada ponto afim por somas sucessivas, obtém $d$ dividindo $N$ pelo mínimo múltiplo comum dessas ordens e testa se cada ordem divide $p-1$. Só então aplica a tabela.

**Primeira faixa, 45 primos de 5 a 211**

| $r$ | Classes | Coincidência total medida | Previsões incorretas da classificação |
| --- | ---: | ---: | ---: |
| 0 | 329 | 329 | 0 |
| 1 | 80 | 14 | 0 |
| 2 | 56 | 12 | 0 |
| 3 | 29 | 10 | 0 |
| Não inteiro | 8.502 | 0 | 0 |
| **Total** | **8.996** | **365** | **0** |

Foram 605.140 modelos e 1.232.236 pontos afins nos representantes. A divisibilidade sozinha teria dado 129 falsos positivos em 494 candidatas. A fórmula de contagem parcial também passou nas 165 classes com $r=1,2,3$. [Dados por primo](registros/classificacao.csv). A linha de $p=211$ inclui outras ordens além de 225. Este censo inclui o exemplo que motivou a classificação, portanto é uma verificação exploratória.

**Faixa adicional, 19 primos de 223 a 317**

A classificação foi mantida sem ajustes. Entre as 10.222 classes adicionais, houve 329 candidatas e 246 coincidências totais. As quantidades totais foram 238, 4, 2 e 2 para $r=0,1,2,3$ respectivamente. Nenhuma divergência. Os dados novos correspondem a 1.373.182 modelos e 2.770.530 pontos afins nos representantes. Alguns casos de $j=0$ também estão no censo em C++.

**Pares nas duas faixas.** Para um não quadrado $w$, o programa identifica a classe de $(aw^2,bw^3)$ e consulta as ordens já medidas ali. Nos [611 casos com base total](registros/pares.csv), o expoente do subgrupo de coincidências opostas dividiu o limite de cada linha e sua cardinalidade dividiu $4(4-r)$. As maiores ordens individuais foram respectivamente 4, 6, 2 e 2. Cinco casos atingiram a ordem 6. Ocorreram três pares com coincidência total simultânea, em $p=5,7,13$. Cada par aparece nas duas direções. A coluna $H$ oposta inclui $O$, ao contrário das contagens afins no censo de $j=0$.

## Alcance e referências

[Classificacao.lean](lean/Classificacao.lean) prova $d\mid k$ e a simplificação do produto de máximos divisores comuns. A demonstração geométrica acima é em texto. Não alegamos prioridade bibliográfica.

A teoria usada está nas notas de Andrew Sutherland sobre [quocientes separáveis, teoremas 5.8 e 5.11](https://math.mit.edu/classes/18.783/2023/LectureNotes5.pdf), [estrutura dos grupos e isogenias duais](https://math.mit.edu/classes/18.783/2023/LectureNotes6.pdf), [Frobenius e Hasse, teorema 7.3](https://math.mit.edu/classes/18.783/2023/LectureNotes7.pdf) e [automorfismos de curvas elípticas, teorema 26.11](https://math.mit.edu/classes/18.782/2023sp/LectureNotes26.pdf#page=4).

[Resultados e reprodução](resultados.md)
