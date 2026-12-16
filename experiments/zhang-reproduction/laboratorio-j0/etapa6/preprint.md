# O que o preprint de 16 de dezembro estabelece

[Preprint 2612.02490v1](https://hexagonmath.org/2612.02490v1) · [Revisão do autor](https://github.com/kzoacn/math/tree/90fe9f2b74a83b6138af0063688356711ea81b78/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) · [Versão publicada](https://github.com/kzoacn/math/releases/tag/ec-dlog-sqrt12-v1) · [Conferência local](registros/preprint.txt)

**O resultado assintótico tem respaldo formal para uma constante positiva.** A constante $\sqrt{12}$ é uma afirmação mais específica, com demonstração matemática para outro algoritmo e verificação formal parcial. O [próprio texto, p. 1](https://hexagonmath.org/pdf/2612.02490v1#page=1) distingue os dois resultados e informa que o trabalho, produzido em grande parte com IA, aguarda revisão humana. Este é o artigo de curvas elípticas. O identificador 2612.02475v1 da discussão inicial corresponde a outro trabalho.

## Onde está cada afirmação

| Fonte | O que se pode conferir | O que continua fora desse item |
|---|---|---|
| [Teorema 1.1 e prova arquivada](../../../../lean/ec-dlog-lean/certified/ECSolve/Verification.lean#L28-L62) | Uma máquina determinística de uma fita e um relógio uniforme com taxa $L_q[1/2,c]$ para algum $c>0$. Existe também a versão que retorna a ordem. | A identificação de $c$ com $\sqrt{12}$ e uma previsão prática para $q$ fixo. |
| [Teorema 1.2 e seção 10](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L135-L177) | A demonstração no artigo deriva $\sqrt{12}$ usando estimativas distintas para varreduras e avaliações locais. | Uma formalização completa que construa essa máquina e prove as premissas de custo. |
| [LocalTape](../../../../lean/ec-dlog-sqrt12/LocalTape.lean#L182-L207) e [AgainstV1](../../../../lean/ec-dlog-sqrt12/AgainstV1.lean#L15-L30) | Invariância de uma execução restrita a uma região, sob a hipótese de confinamento. O relógio satisfaz a especificação se houver um `Schedule` adequado. | A prova de que o procedimento concreto realiza o cronograma para toda entrada válida. |
| [Reprodução de terceiro na issue 2](https://github.com/kzoacn/math/issues/2) | O autor da issue relata compilação a partir dos fontes, auditoria de axiomas, verificações por outros núcleos e testes finitos. | A revisão de cada passagem matemática da segunda demonstração. |
| [PR 4](https://github.com/kzoacn/math/pull/4) na [revisão examinada](https://github.com/oscardssmith/math/tree/15dee4f8da57ed3423ce4d9f9afda4ed85c869c8/lean/ec-dlog-ram) | Outra formalização de $\sqrt{12}$ em um modelo de custo aritmético. Veja a [análise das cobranças](custos.md). | A ligação entre o preço abstrato e as transições da máquina de uma fita da seção 10. |

### O que significa a especificação

Na [entrada](../../../../lean/ec-dlog-lean/certified/ECSolve/PrimaryInput.lean), são promessas a apresentação válida do corpo e a validade dos objetos da curva. A [especificação](../../../../lean/ec-dlog-lean/certified/ECSolve/Specification.lean#L55-L98) exige o menor expoente não negativo, ou uma saída distinta se não houver solução. A máquina e o relógio são escolhidos antes da quantificação sobre as entradas. A taxa descreve o crescimento de um limite superior quando o tamanho do corpo tende ao infinito. O enunciado inclui corpos primos e não requer que o logaritmo exista.

### O elo entre a prova no texto e o relógio

Em notação da seção 10, $n=3+\lceil\log_2 q\rceil$ e $X_n=\sqrt{n\log_2 n}$. Desconsiderando fatores de logaritmo $o(X_n)$, são $Y^8$ operações externas com varreduras de tamanho $Y^2$, mais $Y^2$ avaliações locais de custo $Y^4 n^{d/2}$ cada. O custo estimado é $Y^{10}+Y^6n^{d/2}$. Se $d\sim\alpha\sqrt{n/\log_2 n}$, o coeficiente é

$$
\max\left(\frac{10}{\alpha},\frac{6}{\alpha}+\frac{\alpha}{2}\right).
$$

O segundo termo excede $\sqrt{12}$ por $(\alpha-\sqrt{12})^2/(2\alpha)$. Para $\alpha=\sqrt{12}$ o primeiro termo fica abaixo dele. Portanto a otimização está correta dadas as cotas. Uma forma de identificar a premissa importante é supor, só para comparação, que **toda** operação interna também pagasse uma varredura de tamanho $Y^2$. O segundo termo seria então $8/\alpha+\alpha/2$ e o mesmo cálculo daria mínimo 4. Essa comparação demonstra a sensibilidade do argumento à localidade. A [seção 10](../../../../preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/build/cost.tex#L105-L133) justifica a separação no papel. O [suplemento](../../../../lean/ec-dlog-sqrt12/RateSqrtTwelve.lean#L200-L208) recebe limites explícitos como hipóteses. Nada nessa conta mede um tempo de execução.

## Conferência independente desta rodada

- A árvore do artigo na revisão `2497f9b` de `main` coincidia com a da versão `90fe9f2`. O PDF tem o SHA-256 do ativo `ec-dlog-sqrt12.pdf` da versão publicada. Conferimos os 22 arquivos do manifesto e comparamos os 14 fontes TeX, byte a byte, com o ZIP.
- [preprint.py](preprint.py) verifica os 506 itens de `modules.sha256` e encontra esses 506 módulos percorrendo os imports locais a partir de `ECSolve.Verification`. Também confere os cinco hashes da interface do suplemento. O número difere dos 522 módulos da compilação opcional com pontos de entrada e resultados adicionais, descrita no [arquivo do autor](../../../../lean/ec-dlog-lean/README.md). É uma conferência estática de versão e dependências. Não recompilamos o projeto completo de Zhang.
- A [issue 3](https://github.com/kzoacn/math/issues/3#issuecomment-7783928572) trata de uma divisão omitida no verificador independente. A correção eliminou as 144 divergências entre 504 casos. Nesta rodada, a [interpolação](interpolacao.md) chegou até $S=1$ por dois caminhos e teve controles que falham quando se altera o procedimento.
- As [provas Lean locais](registros/lean.txt) tratam de identidades algébricas e limites condicionais internos ao laboratório. O [censo](registros/censo.csv) responde a uma questão geométrica própria. Esses resultados têm alcance menor que uma reprodução integral do algoritmo.

**Alcance para o Bitcoin.** O interesse está em um resultado clássico subexponencial formulado para curvas gerais sobre corpos finitos, incluindo corpos primos. A expressão assintótica não determina custos em 256 bits. Os casos finitos aqui não demonstram vantagem prática na secp256k1. Não usamos carteiras, chaves ou pontos de usuários.
