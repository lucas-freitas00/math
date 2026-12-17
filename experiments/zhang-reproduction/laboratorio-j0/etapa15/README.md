# Etapa 15 · O que a auditoria de Kiltz conseguiu verificar

**Duas partes da conta passaram pela verificação formal.** A mudança da ordem das somas conserva o resultado, e a grade de interpolação continua válida quando se descartam os pontos previstos. Resta provar que os valores produzidos pela geometria do artigo cumprem todas as hipóteses dessas contas.

[Artigo v1 de 16/12/2026](https://hexagonmath.org/2612.03048v1) · [Fonte LaTeX](https://hexagonmath.org/src/2612.03048v1/files) · [Critério para a grade](grade.md) · [Custos e repositórios do Bitcoin](custos.md) · [Registro de Lean](registros/lean.txt)

## O que mudou no estudo

| Pergunta | Resultado | Alcance |
|---|---|---|
| A soma pode perder termos ao dobrar os índices? | Para todo tamanho ímpar, não. Os pares de índices são permutados. | Teorema sobre tabelas em anel comutativo |
| Quanto importa a escala de cada parcela? | Para preservar todas as somas nulas de uma tabela arbitrária, os multiplicadores residuais precisam ser iguais. | Teorema sobre erros de escala após o transporte |
| É seguro excluir pontos da grade? | Sim, com a condição estrita da seção 15. Em 594.198 configurações sintéticas o teste não perdeu posto. | Teorema condicional e teste finito |
| O que acontece diminuindo o lado da grade em uma unidade? | 164 das mesmas 594.198 configurações passaram a ocultar uma diferença. A [nota](grade.md) explica quando isso ocorre em duas variáveis. | Controles fora das hipóteses do artigo |
| A constante 2 está demonstrada? | O mínimo do perfil publicado é 2. A auditoria global ainda depende das cotas anteriores. | Álgebra do perfil, sem simulação do método completo |

A conta de mais de $2^{4030}$ marcações é específica do caminho de reconstrução da v1. O §7.1 prevê uma alternativa quando a escolha de formas falha. O tamanho de um menor denso do §5.3 também é enorme, com mais de $2^{184}$ posições. Esses números não determinam o custo de toda execução. [Cálculos e limites da interpretação](custos.md).

Consultamos versões fixas de bitcoin/bips, bitcoin-core/secp256k1 e bitcoin/bitcoin. Os parâmetros públicos satisfazem as hipóteses aritméticas do caso de ordem prima conhecida. O estudo não encontrou evidência de redução prática da segurança do Bitcoin. Não processamos dados de carteiras.

## Como ler a seção 19

Imagine que os subtotais corretos sejam $1,-1,0$. A soma é zero. Se alguém multiplicar apenas o segundo por dois, o resultado passa a ser $-1$. A ordem das parcelas continua certa, mas a informação contida no zero se perde.

Em [Composicao.lean](Composicao.lean) separamos quatro passos da [prova publicada](https://hexagonmath.org/pdf/2612.03048v1#page=30).

1. O teorema `duas_somas` expande (19.2) dentro de (19.3). Em índices módulo $\ell=2r+1$, duplicar é uma permutação. Logo o par $(2j,4k)$ percorre cada posição uma vez. A prova vale para tabelas arbitrárias, inclusive com zeros. Identificar essas posições com um plano requer a independência dos dois geradores.
2. O lema `expoentes` confere os expoentes $4k^2$ e $4ka_i$ da equação (19.5), supondo a regra de transporte do lema 18.1. A comparação original é entre funcionais sobre fibras antes de avaliar a seção. Assim ela não divide pelo valor de uma seção que pode ser zero.
3. O teorema `preserva` aplica um multiplicador residual $w_k$ a cada subtotal já transportado. Se todo vetor de soma zero permanece com soma zero, testar $+1$ e $-1$ em duas posições força os respectivos multiplicadores a coincidir. A recíproca usa distributividade. Uma escala comum zero também preservaria essa implicação, mas apagaria a informação. Para preservar os zeros nos dois sentidos, uma unidade comum basta. Os fatores geométricos de (19.5) podem variar com os rótulos. O critério se refere à diferença que sobraria após aplicá-los corretamente. Uma família restrita de tabelas pode exigir menos.
4. O §19.1 usa $e=v_p(D_w)$ e as precisões $p^{1+2e}$, $p^{1+e}$ e $p$. Os lemas `divisao` e `duas_divisoes` tratam o caso inteiro com uma unidade modular. O controle `falta_um` mostra que, no modelo com peso $p^e$, reduzir a precisão inicial em um expoente pode confundir 0 e 1. O [teste](conferir.py) cobre 20.600 escolhas, incluindo mudanças de representante intermediário. A extensão a anéis de valorização e a produção dos valores geométricos ficam fora desses lemas.

**Ainda em aberto nesta auditoria.** A proposição 17.1 precisa entregar a descida com as normalizações declaradas. O lema 23.1 precisa fornecer amostras correspondentes a uma única escolha coerente. A ligação com a seção 15 depende do retorno da solução interpolada ao anel original. Esses três pontos separam a verificação das identidades da certificação do teorema 1.1. O próximo teste prioritário é conferir a compatibilidade das escolhas dos §§17–18 e 23 com (19.4) quando uma seção se anula.

## Reprodução

A partir de [laboratorio-j0](../), com Lean 4.30.0-rc2, GNU Make, GCC 14.2 com OpenMP e Python 3.12, execute

```sh
make -j3 etapa15 etapa15-sanitizar
```

O alvo local compara os arquivos de saída com os [registros](registros/). São 26 declarações públicas em três arquivos Lean com `Std`, compiladas com avisos tratados como erros. A lista de axiomas usa apenas `propext`, `Classical.choice` e `Quot.sound` nos teoremas que precisam deles. A execução C++ com nove threads, a repetição serial e a execução com AddressSanitizer e UndefinedBehaviorSanitizer produziram a mesma tabela. O Python recontou os casos na fronteira por divisão polinomial.

A verificação opcional das fontes usa os oito arquivos originais nos commits de [fontes.csv](fontes.csv). Para um diretório que contenha as subpastas `bitcoin/bips`, `bitcoin-core/secp256k1` e `bitcoin/bitcoin` com esses arquivos, execute

```sh
make etapa15-fontes FONTES15=/caminho/para/fontes
```

Rodamos também esse alvo. Ele não acessa a rede. Os registros guardam os identificadores Git de cada arquivo conferido.
