# Auditoria independente das cadeias

**Nos 87 expoentes do painel, a cadeia compacta minimiza simultaneamente o número de passos e o número de produtos entre operandos distintos.** Também atinge o menor pico entre as cadeias de comprimento mínimo. A busca de [auditar.py](auditar.py) parte do expoente desejado e desfaz somas. Ela não importa os geradores [otimas.py](otimas.py) ou [metodos.py](metodos.py).

| Método | Passos somados | Peso somado | Maior pico | Expoentes com passos acima do mínimo |
|---|---:|---:|---:|---:|
| Ótima por comprimento e pico | 556 | 764 | 4 | 0 |
| Binária | 583 | 764 | 3 | 26 |
| Janela | 573 | 782 | 5 | 13 |
| Compacta | 556 | 719 | 4 | 0 |

Cada expoente de 1 a 87 entra uma vez. Sejam $Q$ as quadraturas, $M$ os produtos entre operandos distintos, $L=Q+M$ os passos e $W=Q+2M=L+M$ o peso. A tabela compara cadeias isoladas e não contabiliza as demais operações de interpolação. Com $s=79$, as variantes ótima e compacta usam nove passos e quatro vetores, mas seus pesos são 16 e 12.

## Por que a compacta atende a vários preços

Com preço fixo $q$ por quadratura e $m$ por produto entre operandos distintos, o custo é

$$
qQ+mM=qL+(m-q)M.
$$

Para $0\le q\le m$, ambos os coeficientes da última expressão são não negativos. Portanto a compacta minimiza esse custo em cada expoente do painel. Isso inclui preços iguais e a convenção de uma quadratura por metade do preço de um produto. O resultado pressupõe preços uniformes dentro de cada cadeia. A memória, os custos de cópia e os efeitos de cache ficam fora da afirmação. Não extrapolamos a coincidência dos mínimos para outros expoentes.

A busca reversa abaixo certifica $L$. Para certificar $M$, denote por $w$ o número de bits iguais a 1 em $s$. Duplicar um expoente preserva esse número. Uma soma de expoentes distintos pode no máximo dobrar o maior número de bits iguais a 1 já obtido. Segue $w\le2^M$.

Há um refinamento para $w=4$. Antes da primeira soma entre operandos distintos, todos os expoentes são potências de dois. O primeiro resultado distinto é um binômio $2^i+2^j$, com $i\ne j$. Até a segunda soma desse tipo, há apenas potências de dois e cópias desse binômio deslocadas por duplicações. Para obter quatro bits usando só duas somas distintas, a segunda precisa combinar duas cópias deslocadas do mesmo binômio, sem transporte. Duplicações posteriores apenas deslocam o conjunto de posições. Assim as quatro posições ordenadas $d_0<d_1<d_2<d_3$ satisfazem

$$
d_0+d_3=d_1+d_2.
$$

Quando a identidade falha, são necessários pelo menos três produtos entre operandos distintos. Isso acontece em 14 expoentes do painel. O verificador exige que a compacta atinja exatamente esse limite quando aplicável e $\lceil\log_2 w\rceil$ nos demais casos.

## Busca reversa

Os expoentes são crescentes e cada soma usa dois resultados já produzidos, possivelmente iguais. A unidade representa o vetor de entrada $U$, sempre residente. O destino é alocado antes de liberar os operandos. Remover passos que nunca contribuem para a resposta só reduz o custo e nunca aumenta o pico.

O estado é um conjunto $F$ de expoentes maiores que 1 exigidos pelos passos já desfeitos. Inicialmente $F=\{s\}$, omitindo o 1. Se $v=\max F$, o último passo útil do prefixo tem de produzir $v$. Testamos todas as decomposições $v=x+y$ com $1\le x\le y$, incluindo as que não usam o resultado imediatamente anterior. O novo conjunto é

$$
F'=\big((F\setminus\{v\})\cup\{x,y\}\big)\setminus\{1\}.
$$

No passo que produz $v$, o pico inclui $|F'|$ vetores, $U$ e o destino. A busca guarda o orçamento restante, o limite de pico e o critério de preço. Um estado vazio só é aceito com saldo zero.

- Se há $d$ unidades de orçamento, restam no máximo $d$ passos. São impossíveis mais de $d$ expoentes pendentes. O expoente de índice $j$ em ordem decrescente, a partir de zero, é no máximo $2^{d-j}$, pois precisa deixar lugar para $j$ valores maiores.
- Para um preço $1+e$ por produto distinto e 1 por quadratura, formar $k$ pendências a partir de uma exige desfazer pelo menos $k-1$ produtos distintos. Ainda são necessários pelo menos $k$ passos para gerar essas pendências. Assim o orçamento total $c$ satisfaz $c\ge(1+e)(k-1)+k$. Essa desigualdade limita o pico a $\lfloor(c+1+e)/(2+e)\rfloor+2$. Também vale a cota trivial $c+1$.
- Testamos orçamentos crescentes até o preço binário, que fornece uma solução. Para $e=0$ conferimos a tupla ordenada de comprimento, pico e lista de pares. Para $e=1$ conferimos peso, $M$, pico e lista de pares. O limite de quatro vetores da compacta não é imposto à busca reversa. O resultado irrestrito coincide inclusive nos desempates.

### O custo de limitar o pico a três vetores

Com apenas três vetores, já estão reservados $U$ e o destino. Resta espaço para um único valor anterior diferente de $U$. Em uma cadeia útil crescente, a partir dele só se pode duplicar ou somar 1. Para todo $s\ge1$, o preço binário

$$
b_e(s)=\lfloor\log_2 s\rfloor+(1+e)(\operatorname{popcount}(s)-1)
$$

é mínimo sob esse pico para $e=0,1$. De fato, $b_e(1)=0$, a duplicação aumenta $b_e$ em 1 e somar 1 a $v>1$ aumenta $b_e$ em no máximo $1+e$, mesmo na passagem por uma potência de dois. A soma dos aumentos é uma cota inferior atingida pelo método binário. Os 26 expoentes em que se poupam passos frente à binária exigem, portanto, pelo menos quatro vetores nessa convenção.

## Verificação de execução

O programa calcula os intervalos de vida de cada expoente e confere o pico declarado. Executa as 348 cadeias em quatro entradas de $\mathbb F_{101}[X]/(X^9)$, incluindo um divisor de zero, e verifica **9.072 multiplicações**. Para a referência, gera todas as potências por multiplicação escolar sucessiva pela base. Para a cadeia, empacota coeficientes como dígitos na base $2^{17}$. Cada coeficiente de um produto inteiro é no máximo $9\cdot100^2<2^{17}$, sem transporte. A cada passo, extrai nove dígitos e reduz módulo 101. A comparação usa todos os coeficientes em cada potência intermediária.

Na pasta desta nota, com os CSVs emitidos pelos dois geradores, execute

~~~sh
python3 -IBS auditar.py registros/otimas.csv registros/metodos.csv
~~~

A saída CSV lista os passos, o pico e o peso de cada método por expoente. Uma divergência interrompe a execução.
