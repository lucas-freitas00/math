# Quanto custa uma frequência no PR 4?

16 de dezembro de 2026 · [Proposta de Oscar Smith](https://github.com/kzoacn/math/pull/4) · [Arquivos e intervalos auditados](custos.tsv) · [Desigualdade em Lean](Tarifa.lean)

**Cada parcela por frequência da rotina `Window.executeWork` supera $2^{412}$ unidades do modelo.** A afirmação exige que a parcela exista. Há caminhos sem essa cobrança. A desigualdade descreve o preço atribuído pela fórmula, sem medir o tempo ou o número de instruções do programa.

## O que o relógio limita

Fizemos uma inspeção estática de [`15dee4f8da57ed3423ce4d9f9afda4ed85c869c8`](https://github.com/oscardssmith/math/tree/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified). O PR estava em rascunho. O projeto pede [Lean 4.37.0](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/lean-toolchain#L1). Conferimos os bytes de 18 arquivos contra a árvore Git desse commit e examinamos as definições abaixo. Só compilamos a nossa desigualdade em Lean 4.30.0-rc2. A compilação e a reverificação do projeto externo ficam fora desta etapa.

| Objeto | Compromisso expresso no código |
| --- | --- |
| [`Binary.end_to_end`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereEndToEnd.lean#L70-L83) | Existe um único programa `B` válido e um relógio $t$ com `Specification.rate t (√12)`. Para toda entrada tipada e ambos os modos de saída, o valor de `timed` coincide com o de `solve` e o campo `.cost` de `timed` é limitado por $t(q)$. |
| [`Binary.solve`, `timed` e `erasure`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereEndToEnd.lean#L16-L44) | `solve` zera a contabilidade auxiliar das amostras e projeta o valor. `timed` usa `account` e é uma definição `noncomputable`. A igualdade de valores deixa em aberto o tempo de executar `solve`. |
| [`Specification.rate`, `halts` e `SearchAt`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/Specification.lean#L71-L96) | A taxa descreve o crescimento de um relógio. `SearchAt` exige ainda uma tabela finita fixa que pare com a resposta na fita dentro desse tempo, contando transições de `TM0`. |
| [`elliptic_discrete_logarithm` e `order_and_logarithm`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/Verification.lean#L28-L37) | Os enunciados de fita única usam uma constante positiva existencial. O valor $\sqrt{12}$ não é fixado ali. |

A distinção aparece na própria [nota do PR](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/PAPER.md#L70-L79). Em [`Programs.Valid`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereMachine.lean#L51-L64), os blocos binários iteram `step` de uma máquina de pilhas. [`Binary.Writes`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereWire.lean#L47-L69) inclui o orçamento das transferências de bits. São limites suficientes, não medições do primeiro instante em que cada rotina para. Já [`visitCharge`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperLLLCost.lean#L3-L24) combina uma contagem de visitas e um orçamento de iterações com um fator polinomial definido pelo modelo.

## Uma cobrança que podemos delimitar exatamente

A contabilidade em [`sampleWork`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereSampleRate.lean#L19-L45) soma grade, janelas e cálculo gaussiano. Para a parcela de janelas, [`sharedWindowWork`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsWorkNode.lean#L9-L41) usa `setupWork`, que chama [`executeWork`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsWork.lean#L8-L14). Este último multiplica a quantidade de frequências pelo preço unitário `tariff (load l N T (e+1) e p t)`. Aqui $e$ é um parâmetro natural local, e não o tamanho da chave.

1. A definição de [`load`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsTariff.lean#L65-L68) inclui $2^{s+32}$, em que $s$ é o primeiro argumento após a árvore. A chamada passa $s=e+1$, portanto a carga $u$ satisfaz $u\ge 2^{e+33}$.
2. A primeira parcela de [`tariff`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsTariff.lean#L23-L31) é $65536(u+2)^{12}$. As demais são naturais, logo

$$
\operatorname{tariff}(u)
\ge 2^{16}(u+2)^{12}
> 2^{16}\left(2^{e+33}\right)^{12}
=2^{412+12e}\ge 2^{412}.
$$

3. Se a multiplicidade for positiva, o produto supera o mesmo piso. Com multiplicidade zero o produto é zero. Além disso, `sharedWindowWork` tem saídas com valor zero e [`adaptive`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereDriverRun.lean#L8-L23) tem um ramo sem lotes de amostras. Não demonstramos que uma entrada de tamanho específico acione a cobrança.

O lema [`visits_work`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereCallsVisits.lean#L98-L118) limita visitas pelo trabalho atribuído. A direção importa. Um orçamento grande admite rotinas muito mais baratas. Um piso do orçamento não dá um piso das visitas, do tempo real ou da dificuldade do problema. Tampouco há contradição com uma taxa assintótica, que admite fatores constantes arbitrariamente grandes.

A parcela chega aos lotes por [`metered`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereMeter.lean#L45-L49), que soma as amostras, e [`withTables`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereExecuteRate.lean#L22-L24), que adiciona o custo das tabelas ao campo `setup`. [`packedEval`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereLiftExecute.lean#L48-L58) recebe esse orçamento no ramo adaptativo de [`Binary.middle`](https://github.com/oscardssmith/math/blob/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram/certified/ECSolve/PaperSphereBinary.lean#L21-L28). Essa ligação permite identificar o lugar da fórmula sem presumir que a rotina seja executada para toda entrada.

### Alcance da prova local

Em `Tarifa.lean`, `antes` e `depois` representam as somas naturais dos outros termos de `load`. `giro` e `nivel` representam os valores de `twistWork u` e `levelWork u u`. A prova vale para quaisquer valores naturais desses parâmetros. A correspondência da fórmula com o PR foi conferida por leitura. A prova local não importa o código do PR.

Execute nesta pasta com `lean -DwarningAsError=true Tarifa.lean`. Os teoremas `pisoPorFrequencia` e `pisoQuandoAtiva` usam apenas `propext` e `Quot.sound`. O controle `semFrequencias` não usa axiomas.

## O que faltaria para a fita única

Seria preciso implementar ou simular os cálculos numéricos em operações primitivas com tamanhos de operandos controlados, contabilizar leituras e deslocamentos em fita e provar que a máquina produz os mesmos bits, incluindo a limpeza final. A taxa depende do custo **total** dessa passagem.

Se $L(q)=\sqrt{\ln q\,\ln\ln q}$, multiplicar um relógio de taxa $\sqrt{12}$ por um fator $F(q)\ge1$ com $\ln F(q)=o(L(q))$ conserva o coeficiente. Basta somar os logaritmos e dividir por $L(q)$. Já o relógio quadrático $t(q)^2$ tem taxa $2\sqrt{12}$. Uma estimativa apenas quadrática de simulação seria insuficiente para deduzir o mesmo coeficiente diretamente. Isso não exclui uma simulação mais precisa.

## Conferência dos arquivos

O [inventário](custos.tsv) indica linhas contadas a partir de 1, bytes, identificador Git e SHA-256 do arquivo completo. Com o commit disponível em um repositório local, o trecho abaixo lê os objetos Git e compara os hashes, sem executar os arquivos auditados. Substitua o caminho na primeira linha.

```sh
python3 - /caminho/para/math-do-PR <<'PY'
import csv, hashlib, subprocess, sys
commit = "15dee4f8da57ed3423ce4d9f9afda4ed85c869c8"
with open("custos.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
if len(rows) != 18 or len({r["arquivo"] for r in rows}) != 18:
    raise SystemExit("Inventário incompleto ou com duplicações")
for row in rows:
    path = row["arquivo"]
    obj = f"{commit}:lean/ec-dlog-ram/certified/{path}"
    data = subprocess.check_output(["git", "-C", sys.argv[1], "cat-file", "blob", obj])
    header = b"blob " + str(len(data)).encode() + b"\0"
    if (len(data) != int(row["bytes"])
        or hashlib.sha1(header + data).hexdigest() != row["blob_git_sha1"]
        or hashlib.sha256(data).hexdigest() != row["sha256"]):
        raise SystemExit(f"Divergência em {path}")
print(f"{len(rows)} arquivos conferidos")
PY
```
