# Quando um teste exaustivo não distingue o Frobenius do seu conjugado

**16 de dezembro de 2026** · [Censo inicial](README.md) · [Fórmula para $j=0$](criterio.md) · [Classificação geral](classificacao.md) · [Previsões por resíduos](extensao.md)

Um teste de implementação pode escolher o conjugado errado do Frobenius e ainda assim acertar em **todos os pontos racionais**. A segunda rodada investigou em quais curvas isso acontece e como desenhar um teste que detecte a troca.

**Resultado prático.** Se a curva inteira deixa passar a troca, qualquer ponto de ordem maior que 6 na torção quadrática a revela. Para primos maiores que 13, a curva e a torção nunca deixam passar a troca simultaneamente em todos os pontos. A [demonstração](classificacao.md) explica a hipótese, as exceções e o exemplo em que a ordem 6 ainda falha. Isso avalia uma etapa da implementação. Nada aqui calcula logaritmos discretos, recupera chaves ou estabelece uma redução da segurança do Bitcoin.

## A pergunta que mudou o estudo

A [primeira rodada](README.md) fixou $E:y^2=x^3+7$ e selecionou quatro curvas com um perfil de ordem e congruências. Portamos o cálculo ao C++ e estendemos o recorte até 8.191. Dos 114 novos campos, 92 deram ordem composta, 20 deram ordem prima fora do perfil e 2 deram ordem igual a $p$. **Nenhuma curva nova passou pelo perfil estrito.** O foco passou a ser a razão matemática de um teste exaustivo falhar.

A coincidência em um ponto $P$ significa $\pi(P)=\bar\pi(P)$, onde $\pi$ é o Frobenius e $\bar\pi$ sua isogenia dual. Em pontos racionais isso equivale a $[p-1]P=O$. Escrevemos $N$ para a ordem do grupo com o ponto no infinito e $C$ para o total de coincidências **afins**. Assim, $H=C+1$ inclui o infinito. Cada lado usa sua própria ordem e seu próprio Frobenius, ou a ação correspondente após o transporte da torção.

| Hipótese ou previsão | O que a derrubaria | Resultado |
| --- | --- | --- |
| Basta confiar na fórmula de um grupo cíclico | Um grupo com $C\ne\gcd(N,p-1)-1$ | **Refutada.** 237 erros em 498 grupos. Outros 7 grupos não cíclicos deram acerto acidental. [Diagnóstico](registros/ciclico.md) |
| Em $j=0$, com $p\equiv1\bmod3$, vale $C=\gcd(N,(p-1)^2)-1$ | Uma classe com outra contagem | 2.946 classes de isomorfismo, nenhuma divergência. [Demonstração](criterio.md) |
| Os números $p,N$ sempre determinam $C$ | Dois modelos com os mesmos $p,N$ e resultados diferentes | **Refutada.** Para $p=211$ e $N=225$, houve 14, 44, 74 ou 224 coincidências afins. [Quatro exemplos](registros/mesma_ordem.txt) |
| O valor de $j$ decide os casos de coincidência total que a divisibilidade deixa em aberto | Uma classe fora da tabela ou uma candidata aprovada incorretamente | 19.218 classes, nenhuma divergência. [Tabela e prova](classificacao.md) |
| Quando um lado passa inteiro, no oposto só passam pontos de ordem até 6 | Um ponto de ordem pelo menos 7 que passe | 611 lados totais, nenhum contraexemplo e 5 casos com ordem 6. [Pares](registros/pares.csv) |
| Para $c=7$ e $p\equiv7\bmod12$, a regra módulo 84 prevê o lado total | Um desacordo com as duas ordens medidas em uma faixa separada | 1.379 primos adicionais, 22 previsões positivas e nenhum desacordo. [Regra](extensao.md) |

Os testes são exploratórios. A fórmula e os contraexemplos foram desenvolvidos durante a investigação. A previsão módulo 84 foi gerada antes da contagem na faixa separada, no mesmo trabalho. Não houve pré-registro externo nem revisão por pares. Não reivindicamos prioridade sobre as deduções.

## Seis curvas por campo

Em vez de conservar apenas o coeficiente 7, percorremos todas as seis classes de $c\ne0$ módulo sextas potências. Para cada campo, partimos de 7, completamos as três classes módulo cubos e emparelhamos cada $c$ com $c\nu^3$ para um não quadrado $\nu$. A distinção importa. Para $p\equiv1\bmod12$, trocar apenas o sinal de $c$ produziria a mesma classe.

| Primos entre 131 e 8.191 | Campos | Classes | Pontos afins | Coincidências afins | Classes com coincidência total |
| --- | ---: | ---: | ---: | ---: | ---: |
| $p\equiv7\bmod12$ | 249 | 1.494 | 5.745.330 | 236.736 | 60 |
| $p\equiv1\bmod12$ | 242 | 1.452 | 5.789.820 | 152.112 | 41 |
| **Total** | **491** | **2.946** | **11.535.150** | **388.848** | **101** |

Em 46 campos, duas classes passaram inteiras. Em 9 campos, uma passou. Nos outros 436, nenhuma passou. Liberar $c$ mantendo os filtros sobre $p,N$ produziu 14 classes, das quais quatro são do perfil original com $c=7$. As cinco acima de 4.095 usam outros coeficientes. [Resumo e lista](registros/sexticas.txt).

O [censo C++](cpp/laboratorio.cpp) distribui um campo por tarefa OpenMP. Em cada ponto verifica a rotação de ordem 3, a orientação pelo diferencial, o resultado do conjugado e a condição $[p-1]P=O$. Confere também a forma de Smith e a cobertura por órbitas. Para as quatro curvas estritas, conta separadamente a ordem em $\mathbb F_{p^2}$. A escrita ordenada ocorre só após as tarefas.

* [curvas_8191.csv](registros/curvas_8191.csv) contém o recorte com coeficientes $7$ e $-7$. Os 135 registros iniciais são idênticos aos de [curvas.csv](curvas.csv). Um [segundo cálculo em Python](cpp/conferir.py) conferiu as 21 colunas e as quatro ordens na extensão.
* [sexticas.csv](registros/sexticas.csv) contém $p,c$, o coeficiente oposto, o traço, $N$, o primeiro divisor de Smith e $C$. O [controle em Python](cpp/sexticas.py) reconta as ordens por resíduos quadráticos e verifica as seis classes, as fórmulas e os pares. A medição ponto a ponto dos conjugados é do C++.
* [precisao.txt](registros/precisao.txt) compara duas expressões da norma em 68.790.290 abscissas de $\mathbb F_{p^2}$ para $p=1303,8191$. Não houve divergências em 64 bits. A simulação de truncamento do cubo para 32 bits mudou ambas as ordens. O teste com o produto $42u(v^2\bmod p)$ só alterou a maior.

O recorte de 249 campos faz parte do censo de 491. Não se devem somar os dois.

## Mudança de família e previsão em outra faixa

**Qualquer $j$.** O [censo por classes](registros/classificacao.csv) cobre todos os 64 primos de 5 a 317. Agrupamos 1.978.322 modelos em 19.218 classes e medimos as ordens de 4.002.766 pontos afins, um modelo por classe. Das 823 candidatas que atendiam à divisibilidade, 611 passaram inteiras. A classificação geométrica descartou exatamente os 212 falsos positivos. Para $p=5,7,13$ há pares em que ambos os lados passam. Há sobreposição com o censo de $j=0$.

**Teste por ordens.** Para cada primo $8192\le p\le65535$ com $p\equiv7\bmod12$, geramos [previsao.csv](registros/previsao.csv) usando as formas quadráticas e as classes módulo 84. Depois calculamos as duas ordens por somas separadas de quantidades de raízes quadradas, sem usar a previsão. [ordens.csv](registros/ordens.csv) registra os valores medidos e o sinal previsto, confirmado pela divisibilidade. A coluna de sinal usa 1 para a base, −1 para a torção e 0 quando nenhuma passa. O símbolo `-` na coluna de forma indica que o primo não tem nenhuma das duas formas possíveis neste recorte.

| Forma | Base total | Torção total | Nenhuma | Primos |
| --- | ---: | ---: | ---: | ---: |
| I | 6 | 6 | 6 | 18 |
| III | 6 | 4 | 2 | 12 |
| Fora das formas | 0 | 0 | 1.349 | 1.349 |
| **Total** | **12** | **10** | **1.357** | **1.379** |

Aqui apenas 30 campos pertencem às formas relevantes. A proporção alta de zeros torna a acurácia agregada pouco informativa sozinha. A verificação por ordens usa o critério provado para $j=0$. Não repetimos a ação ponto a ponto nessa faixa nem inferimos equidistribuição.

## O que foi formalizado

O [verificador](lean/verificar.py) usa Lean 4.30.0-rc2 e a biblioteca padrão. Ele compila três módulos com avisos tratados como erros e consulta os axiomas dos dez teoremas públicos. O [registro](registros/lean.txt) mostra apenas os axiomas padrão. Não foi necessário baixar Mathlib nem recompilar as provas de Zhang.

| Módulo | Conteúdo verificado |
| --- | --- |
| [Criterio.lean](lean/Criterio.lean) | A divisibilidade corresponde, sob as identidades de norma e traço, a uma unidade de Eisenstein que leva o elemento ao conjugado. |
| [Contagem.lean](lean/Contagem.lean) | A fórmula de Smith se reduz a um único máximo divisor comum na família $j=0$. |
| [Classificacao.lean](lean/Classificacao.lean) | Nas candidatas com $r=1,2,3$, o primeiro divisor $d$ divide $k$ e a contagem com infinito se reduz a $d\lvert t-2\rvert$. |

O modelo geométrico, a cardinalidade dos núcleos, os automorfismos, o limite de ordem 6 e o argumento de reciprocidade estão demonstrados em texto. O Lean não verifica esses passos nem o código C++.

## Reprodução local

Ambiente medido em Linux x86-64, 9 CPUs lógicas, GCC 14.2 com OpenMP, Python 3.12.16 e [Lean 4.30.0-rc2](https://github.com/leanprover/lean4/releases/tag/v4.30.0-rc2). A versão é fixada em [lean-toolchain](lean/lean-toolchain). Na raiz do repositório, com GNU Make, compilador C++20, Python 3.10 ou mais recente e Lean no caminho de execução, use

```sh
cd experiments/zhang-reproduction/laboratorio-j0
make -j2 check OMP_NUM_THREADS=9
make sanitizar OMP_NUM_THREADS=9
make benchmark
```

O [Makefile](Makefile) escreve em `.build/` e compara os dados com os registros versionados. Para executar só os testes numéricos use `make dados`. Para compilar apenas os teoremas use `make provas`. A bateria de desempenho mede o censo C++ completo, sem os controles Python ou Lean. O teste com AddressSanitizer e UndefinedBehaviorSanitizer foi executado com `ASAN_OPTIONS=detect_leaks=0` e não avalia vazamentos.

### Ganho do OpenMP

Medimos o tempo de parede incluindo o início do processo e a gravação dos dois CSVs. Alternamos a ordem dos grupos de threads em três rodadas e comparamos os arquivos após cada execução. As 12 saídas foram idênticas. [Tempos em nanossegundos](registros/benchmark.csv) e [procedimento](cpp/benchmark.py).

| Threads | Mediana | Ganho sobre 1 thread |
| ---: | ---: | ---: |
| 1 | 2,903 s | 1,00× |
| 4 | 0,751 s | 3,86× |
| 8 | 0,410 s | 7,09× |
| 9 | 0,380 s | 7,64× |

São medições locais com três amostras por configuração. O ganho é de paralelização do censo. Não mede a complexidade de um algoritmo de logaritmo discreto.

## Como escolher o próximo teste

Antes de ampliar um intervalo, registrar a hipótese, uma observação que a derrubaria e um controle que explique um eventual acerto acidental. Quando uma hipótese falhar, conservar um contraexemplo pequeno. Testes antigos servem para detectar regressões durante mudanças de implementação.

Uma questão que ficou aberta é se a fórmula quantitativa continua válida sempre que o anel de endomorfismos é maximal, além de $j=0$. Um teste útil exigiria identificar o anel de forma independente e manter $p,N$ fixos quando possível. Inferir o anel da própria contagem e depois usá-lo para explicá-la seria circular.
