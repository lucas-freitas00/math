# Verificador v2 · Um controle separado para fam_W3

**A versão v2 corrigiu os dois trechos apontados pelo autor. Uma terceira rotina experimental conserva um erro de divisão e aplica um sinal duas vezes.** Em um teste independente de 320 determinantes de ordem três, a função principal `fam_W` acertou todos os valores. A rotina `fam_W3` divergiu em 276. Isolamos as duas diferenças com intervenções em memória na cópia verificada.

[Script](controle_v2.py) · [Saída com o código v2](registros/v2.txt) · [Controle local](registros/controle.txt) · [Resultado anterior da etapa 5](../etapa5/series.md)

## O que mudou

Na [resposta à nossa contribuição na issue 3](https://github.com/kzoacn/math/issues/3#issuecomment-7788928358), Nakamura confirmou 144 divergências em 504 casos antes da correção e zero depois. O autor também informou a correção de uma segunda ocorrência e a publicação da [v2](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/releases/tag/v2). Esses números pertencem ao ensaio antigo.

Conferimos o commit [65121d51](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/tree/65121d51b944a904913c22db5084656917b15621) da tag v2. As linhas [36](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/65121d51b944a904913c22db5084656917b15621/famdet.py#L36) e [171](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/65121d51b944a904913c22db5084656917b15621/famdet.py#L171) preservam a divisão. A terceira expressão está em [fam_W3, linhas 287–318](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/65121d51b944a904913c22db5084656917b15621/famdet.py#L287-L318), usada por [run_W3.py](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/65121d51b944a904913c22db5084656917b15621/run_W3.py#L1-L31). O ensaio abaixo chama a função diretamente com entradas próprias. O resultado é específico da rotina experimental e não contradiz a confirmação sobre o ensaio anterior.

## Um exemplo com quatro sinais

Usamos $y^2=x^3+3$ sobre $\mathbb F_{11}$ e duas colunas $(x,y)=(1,2)$, $(u,v)=(0,5)$. Para índices $(2s,t)$, com $s,t\in\{-1,1\}$, o coeficiente linear $b$ da primeira ordenada satisfaz $2syb=3x^2$. Enumeramos os 11 resíduos e selecionamos a solução única. Pela [fórmula (3.5)](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/nets.tex#L38-L60), a matriz tem linhas $(1,x,sy)$, $(0,1,b)$ e $(1,u,tv)$. Seu determinante é multiplicado por $st(2y)$ e dividido por $(u-x)^2$ quando os sinais coincidem, ou por um caso contrário.

- Na linha 299, o produto de uma unidade por seu inverso vira um. A expressão perde a divisão que determina $b$. No caso $s=1$, a identidade pede $4b=3$ em $\mathbb F_{11}$, logo $b=9$. A função dá 3.
- Na linha 316, a variável local já inclui o sinal da ordenada. O segundo sinal afeta o ramo negativo quando a multiplicidade é dois. A [função principal](https://github.com/enkynakamura/ec-dlog-sqrt12-verifier/blob/65121d51b944a904913c22db5084656917b15621/famdet.py#L129-L147) parte da ordenada original.

| Índices | Referência | v2 experimental | Só divisão | Só sinal | Ambos |
|---|---:|---:|---:|---:|---:|
| $(2,1)$ | 4 | 2 | 4 | 2 | 4 |
| $(2,-1)$ | 3 | 5 | 3 | 5 | 3 |
| $(-2,1)$ | 8 | 5 | 3 | 6 | 8 |
| $(-2,-1)$ | 7 | 2 | 4 | 9 | 7 |
| Divergências nos 320 casos | 0 | 276 | 148 | 256 | 0 |

Os 320 casos cobrem todos os 80 pares ordenados de pontos afins dessa cúbica com ordenadas não nulas e abscissas distintas, para os quatro sinais. O teste usa séries constantes, $K=0$, e a expansão transversal até grau um. O programa de referência calcula o determinante pelas seis permutações e usa a solução enumerada para $b$. A conferência externa compara cada resultado desse cálculo com as funções originais e as três variantes. O teste não estabelece validade para outras multiplicidades, cortes ou corpos. As duas diferenças são do verificador, sem implicação demonstrada para a cota de tempo.

## Reprodução com as fontes originais

Em `laboratorio-j0`, com os dois arquivos originais disponíveis em uma mesma pasta, passe o diretório em `VERIFICADOR14`. Uma maneira de obter a cópia fixada é

```sh
origem=https://raw.githubusercontent.com/enkynakamura/ec-dlog-sqrt12-verifier/65121d51b944a904913c22db5084656917b15621
mkdir -p .build/etapa14/fontes-v2
for arquivo in famdet.py theta_eval.py
do
    curl --fail --silent --show-error --location "$origem/$arquivo" -o ".build/etapa14/fontes-v2/$arquivo" || exit 1
done
make etapa14-v2
```

O teste confere o SHA-256 de cada arquivo antes de extrair as definições correspondentes. A execução carrega exclusivamente as funções de série e de determinante selecionadas pelos nomes no script, sem instalar dependências nem alterar os arquivos. A verificação usou os arquivos do commit. O pacote de release não foi usado como fonte.

| Arquivo | SHA-256 |
|---|---|
| famdet.py | `752fe84f849af3636fbe675078e07a2b53ed35e177abbdc8d2d86cc9ea9ab4b7` |
| theta_eval.py | `84408d61786ef2455dfb556dfd93b267788b1443fb2f79f7a213fccbe924ffa9` |
