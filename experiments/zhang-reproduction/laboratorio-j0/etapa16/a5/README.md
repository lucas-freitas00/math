# A5 · Quanto do ganho chega ao ensaio completo?

**Nenhuma das cargas atingiu 10× em tempo e memória juntos.** O [pré-registro](pre.md) exige a meta na mediana e em pelo menos nove dos dez pares da mesma carga, para tempo, bytes dos dados e pico residente. A forma de gerar as entradas, os custos comuns e a referência escolhida mudam o resultado.

## A5-C · Refutada em uma das 66 configurações

Para custos locais $T,P$ e parcela comum $X\ge0$, a razão $(T+X)/(P+X)$ alcança $G>1$ exatamente quando $(G-1)X\le T-GP$. O [cálculo](historico.py) aplica a desigualdade separadamente aos produtos sem a geração e aos bytes dos vetores. Cada coluna de [limites.csv](limites.csv) dá o maior custo comum inteiro admissível. Um valor negativo indica meta inviável.

- Com 5% da geração, $(K,N,M)=(32,33,1024)$ ainda rende $50191/4156\approx12{,}077$ vezes em produtos. **Só acima de $7025/98304\approx7{,}1462\%$ da geração** a meta de 10× fica fora dos 66 casos. A igualdade ainda admite 10×. Esse limiar foi calculado depois do teste. Com geração integral, o máximo é 1,98776×. Sem geração, o máximo é 38,03017× e a previsão sobre 100× se sustenta.
- No lote $(192,387,1024)$, a razão dos vetores é 99,84766×. Mais 79.425 bytes comuns ainda permitiriam 10×, um byte extra já derrubaria a meta. Para 10× em produtos caberiam 6.409.746 produtos comuns dos 152.967.168 de geração. As medianas pareadas de tempo foram 1,16699× e 1,14719× nas CPUs 2 e 5. O maior dos cem pares históricos foi 1,22194×.

## A5-E e A5-R · Teste novo

Uma imagem sintética contém 262.144 amostras de 12 bits em palavras de 16 bits. Cada lei transforma $x$ em $\min(65535,\lfloor (ax^3+bx^2+cx+d+2^{23})/2^{24}\rfloor)$. O contrato devolve uma soma por lei. [C++20](painel.cpp) avalia por Horner. [Python](conferir.py) expande as potências com inteiros exatos e verifica todas as [145 somas](referencia.csv) de cada rota. A soma máxima é inferior a $2^{34}$.

Medianas pareadas de referência sobre candidata nos [150 processos](medicao.csv), em AMD EPYC 9V45, GCC 14.2, Linux, com duas threads para 16 e 128 leis e uma para uma lei.

| Leis | E tempo | E bytes | E pico | R tempo | R bytes | R pico |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1,1210 | 1,9922 | 1,1614 | 0,9755 | 0,9848 | 0,9967 |
| 16 | 0,9875 | 2,9753 | 1,4160 | 2,4919 | 1,0000 | 1,0000 |
| 128 | 0,9894 | 2,9653 | 1,4153 | 8,7976 | 1,0000 | 1,0000 |

**A5-E sustentada.** O bloco de 1.024 pixels reduz 256× o temporário de um quadro por trabalhador. Permanecem $524288+24M$ bytes comuns para entrada, leis e somas. Com 128 leis, os totais passam de 1.575.936 para 531.456 bytes. As medianas dos picos passam de 3.472 para 2.456 KiB.

**A5-R refutada.** Com 128 leis, somar por histograma deu 31,23× frente à avaliação direta. A tabela de consulta por nível venceu os outros três controles em todas as rodadas. Frente a ela, a mediana caiu para **8,80×** e só um par atingiu 10×. Ambas as rotas pedem 543.744 bytes nessa carga. A previsão de ficar abaixo de 10× com uma lei se confirmou. Entregar cada pixel transformado exigiria outro ensaio.

Cada processo aquece e mede uma rota. Cinco rotações e suas inversas equilibram a ordem. O tempo inclui alocação, geração, preparo, cálculo, cópia das somas e liberação. Os bytes contam os vetores dinâmicos vivos, sem pilha, metadados do alocador ou buffers de conferência. O pico é o VmHWM de todo o processo, inclusive aquecimento. A inicialização do processo, a validação e a impressão ficam fora do relógio. A série sem afinidade fixa descreve esta execução.

## Reprodução local

```sh
sh verificar.sh
OMP_NUM_THREADS=2 sh verificar.sh medir > nova.csv
python3 -IBS conferir.py resumo nova.csv
```

O primeiro comando compara só resultados determinísticos e valida a série arquivada. Os dois seguintes geram outra série. Requer Linux com procfs, GCC com OpenMP, Python 3.12 e ferramentas GNU usuais. [Fontes com SHA-256](fontes.sha256) incluem os [custos](../../etapa13/registros/custos.csv) e os tempos das [CPUs 2](../../etapa13/registros/tempo-2.csv) e [5](../../etapa13/registros/tempo-5.csv). As etapas [10](../../etapa10/README.md), [11](../../etapa11/README.md) e [12](../../etapa12/README.md) motivam separar produtos, bytes e execução integrada. As etapas [14](../../etapa14/README.md) e [15](../../etapa15/README.md) distinguem perfis de custo e execução. As conclusões aqui valem apenas para os painéis sintéticos.
