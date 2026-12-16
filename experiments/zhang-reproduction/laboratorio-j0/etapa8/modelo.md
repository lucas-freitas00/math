# Quanto custa conservar mais coeficientes?

**Para $r=32$, a fórmula sem denominador economiza multiplicações se o corte cair de 320 para 304 ou menos.** O grau mínimo é 256. Se outro cálculo exigir conservar até o grau 305, a economia desaparece mesmo que o cancelamento algébrico continue válido. Esses limites descrevem as rotinas densas deste ensaio. Um algoritmo diferente de multiplicação pode deslocá-los.

[Implementação](ensaio.cpp) · [Contagem independente](modelo.py) · [Prova do limiar](Limiar.lean) · [Medições nos dois lados](registros/limiares.csv)

## O que o programa reconstrói

A família de [curvas e pontos](curvas.md) usa $a_1=1-S$, $a_6=S+6S^2$ e $x_i=\xi_i+(x_i^{\rm final}-\xi_i)S$. Em $S=1$ recuperamos a curva final $y^2=x^3+7$. Na notação da [prova dos graus](lider.md), $Y_i^2+L_iY_i=N_i$ e $E_i=L_i^2+4N_i$. O programa levanta as duas raízes como séries na origem. Para cada uma das oito combinações de raízes, calcula a expressão **antes** da projeção. Em cada variável, a interpolação usa

$$
v^-+\frac{y_i-Y_i^-}{Y_i^+-Y_i^-}(v^+-v^-).
$$

O denominador tem termo constante invertível. Assim obtemos a projeção $\Phi_y$ na base multilinear, truncada até $S^K$. Na álgebra reduzida vale $UB^2=\delta^2 P_2$, com $W=B/\delta$ e $P_2=UW^2$. As [identidades da etapa 7](../etapa7/potencias.md) valem antes de projetar.

| Método | Polinômio reconstruído | Divisor na avaliação final | Grau atingido | Corte $K$ |
|---|---|---|---:|---:|
| `D` | $(D/\delta)^{2r}\Phi_y((UB^2)^r)$ | $D(1)^{2r}$ | $38r$ | $38r$ |
| `delta` | $\Phi_y((UB^2)^r)$ | $\delta(1)^{2r}$ | $10r$ | $10r$ |
| `P2` | $\Phi_y(P_2^r)$ | 1 | $8r$ | $8r$ |
| `P2_controle` | $\Phi_y(P_2^r)$ | 1 | $8r$ | $10r$ |

Aqui $D=E_1E_2E_3\delta(x_3-x_1)(x_3-x_2)$. A primeira linha escolhe de propósito um denominador comum maior. A segunda usa apenas o denominador que aparece em $W$ antes da simplificação. É a referência mais informativa. Nenhuma linha pretende reproduzir todas as escolhas de multiplicidades e precisão do algoritmo de Zhang.

Bastaria avaliar diretamente se o único objetivo fosse o valor final. O objeto deste experimento é o **polinômio projetado**. O programa usa a avaliação direta sem séries como controle, fora do intervalo cronometrado.

## Derivação do número de produtos

Sejam $r=2^h$, $N=K+1$ e $T=N(N+1)/2$. Cada convolução de dois vetores de comprimento $N$ realiza $T$ produtos, [conforme a prova em Lean](custo-lean.md). Os vetores curtos preservam o comprimento estrutural. O inteiro $b$ conta os produtos de uma inversão pela exponenciação binária a $p-2$ com acumulador inicial 1.

$$
b=\lfloor\log_2(p-2)\rfloor+\mathrm{popcount}(p-2).
$$

Nos 28 campos, $18\le b\le47$. Os custos independem do valor das coordenadas para o mesmo $p$ e corte admissível. Contam inclusive produtos com zero. A tabela decompõe [o código](ensaio.cpp) por trio.

| Trecho | Produtos |
|---|---:|
| Uma coluna, incluindo a raiz e o peso de interpolação | $3b+31+2T$ |
| Inversão de 2, três colunas, $H$ e $3x_1^2$ | $10b+102+6T$ |
| Um dos oito ramos de `delta` ou `D`, com $h$ quadraturas | $4(2N-1)+N+(3+h)T$ |
| Um dos oito ramos de `P2`, com $h$ quadraturas | $6(2N-1)+4+(4+h)T$ |
| Sete interpolações | $7T$ |
| Divisão final em `delta` ou `D` | $b+h+3$ |

Na coluna, a raiz custa $b+T-N$, o primeiro ramo da ordenada exige $N$ produtos pelo inverso de 2 e a divisão de séries custa $b+T$. Os 31 produtos restantes vêm de $\xi_i$, do valor inicial da raiz, de $L_i$ e de $E_i$. O termo $2N-1$ é uma multiplicação truncada por um vetor de comprimento 2.

Somando, os dois custos principais são

$$
\begin{aligned}
C_\delta(h,b,K)&=11b+73+h+72N+(37+8h)T,\\
C_2(h,b,K)&=10b+86+96N+(45+8h)T.
\end{aligned}
$$

Os seis múltiplos de $T$ das colunas vêm de recorrências triangulares. Por isso o contador `densas` registra $31+8h$ ou $39+8h$ convoluções por trio. A rota `D` usa $C_\delta$ com $K=38r$ e acrescenta

$$
125+\sum_{i=0}^{h}(14\cdot 2^i+1)^2+(28r+1)(N-14r).
$$

O adicional cobre a formação de $R=D/\delta$, o produto escalar para recuperar $D(1)$, as quadraturas de $R$ com grau inicial 14 e a última multiplicação truncada. As três fórmulas e a versão de controle reproduzem exatamente os 168 totais de [produtos](registros/operacoes.csv). A conferência usa o número de bits de cada primo e a multiplicidade de cada campo no painel.

## Quanto do corte pode ser preservado?

Compare $C_\delta(h,b,10r)$ e $C_2(h,b,K)$ para $8r\le K\le10r$. A segunda expressão cresce com $K$. A diferença entre a primeira e a segunda cresce com $b$. Portanto basta confirmar uma economia positiva em $b=18$ no último corte vantajoso e um excesso em $b=47$ no corte seguinte.

| $r$ | Grau mínimo | Último $K$ vantajoso | Referência | Produtos poupados no último $K$ | Produtos extras em $K+1$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 8 | 10 | 350 a 379 | 167 a 196 |
| 2 | 16 | 18 | 20 | 19 a 48 | 1.108 a 1.137 |
| 4 | 32 | 36 | 40 | 2.157 a 2.186 | 228 a 257 |
| 8 | 64 | 74 | 80 | 4.571 a 4.600 | 740 a 769 |
| 16 | 128 | 151 | 160 | 1.482 a 1.511 | 10.366 a 10.395 |
| 32 | 256 | 304 | 320 | 6.754 a 6.783 | 19.323 a 19.352 |

![Custo de cada corte na potência 32 e mudança de sinal entre os graus 304 e 305](graficos/limiar.svg)

O [verificador Python](modelo.py) procura os limiares por contagem. O modo `--limiares` do C++ recebe as seis previsões como constantes, calcula os polinômios nos dois cortes vizinhos para cada trio, compara o valor final e o selo da série e mede a diferença de produtos. São 2.688 avaliações adicionais das fronteiras, além das respectivas referências. O [registro](registros/limiares.csv) separa os extremos por largura.

O [Lean](Limiar.lean) demonstra as duas desigualdades em toda a faixa $18\le b\le47$ para os seis pares $(h,K_*)$, com $K\le K_*$ se e somente se $C_2<C_\delta$. As fórmulas de custo são hipóteses externas ao Lean. O limite descreve multiplicações, sem prometer o mesmo ponto de transição no relógio.

## O que cresce com a potência

Numa extensão matemática dessas rotinas para $h$ arbitrário e $p$ fixo, substitua $K=gr$ nas fórmulas. O termo de quadraturas dos oito ramos dá

$$
C=4g^2r^2\log_2 r+O(r^2).
$$

A soma das quadraturas extras na rota `D` é geométrica de ordem $r^2$. Por isso, o quociente de produtos entre `delta` e `P2` tende a $100/64=1{,}5625$. A razão entre as duas variantes com corte $10r$ tende a 1. Os modelos têm a mesma ordem de crescimento. A implementação limita $r$ a 32 e a aritmética a campos pequenos. A fórmula assintótica descreve a extensão da contagem com acumuladores adequados, sem extrapolar o tempo do programa.

Uma convolução tem custo quadrático no corte. O fator $\log_2 r$ vem das quadraturas sucessivas de séries já densas. Essa escala local é distinta da dependência no tamanho da entrada do [preprint](escalas.md).
