# Custos da v1 de Kiltz e parâmetros do Bitcoin

Revisão de 16/12/2026. Referências principais em [fourfold.tex](https://hexagonmath.org/api/v1/works/2612.03048v1/source?path=fourfold.tex), [PDF](https://hexagonmath.org/pdf/2612.03048v1) e [oito arquivos nos repositórios oficiais](fontes.csv). Os tetos, índices e sinais foram conferidos diretamente no LaTeX. O artigo fixa um modelo de custo em operações de bits e conta também a memória das chamadas suspensas.

## O que os três repositórios estabelecem

| Fonte | Conferência |
|---|---|
| [BIP 340](https://github.com/bitcoin/bips/blob/01b72c1d9261c9c8fef2708387824180c217ee4f/bip-0340.mediawiki#L96-L119) e [BIP 341](https://github.com/bitcoin/bips/blob/01b72c1d9261c9c8fef2708387824180c217ee4f/bip-0341.mediawiki#L61-L65) | Curva $y^2=x^3+7$, primo do corpo, ordem, convenção de coordenada $y$ par e verificação Taproot pelo caminho da chave. |
| [libsecp256k1, grupo](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/group_impl.h#L973-L988), [escalares](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/scalar_4x64_impl.h#L15-L19) e [conversão](https://github.com/bitcoin-core/secp256k1/blob/813a75ea98aa5fde3956951114bdab0000e7d66d/src/modules/extrakeys/main_impl.h#L29-L49) | Cofator 1 na curva real, ordem em quatro palavras de 64 bits e conversão pública com paridade fixada. As curvas internas de testes exaustivos usam outros parâmetros. |
| Bitcoin Core, [interpretador](https://github.com/bitcoin/bitcoin/blob/e5c0f0b3eeaaf4e8f8beb54616b9ca0b23d09c75/src/script/interpreter.cpp#L1984-L1985), [chave pública](https://github.com/bitcoin/bitcoin/blob/e5c0f0b3eeaaf4e8f8beb54616b9ca0b23d09c75/src/pubkey.cpp#L236-L242) e [cópia interna do grupo](https://github.com/bitcoin/bitcoin/blob/e5c0f0b3eeaaf4e8f8beb54616b9ca0b23d09c75/src/secp256k1/src/group_impl.h#L973-L988) | O caminho observado converte a chave e verifica a assinatura. Os dois arquivos de grupo têm hashes diferentes, mas concordam nos parâmetros conferidos. |

O [conferidor](conferir.py) recalcula os identificadores Git dos arquivos e verifica os trechos citados. A conferência é estática. Reutilizamos os [certificados de primalidade](../bitcoin/pratt.csv) do laboratório para $p$ e $\ell$. A ordem do grupo é a publicada. Com cofator 1 e ordem prima, todo ponto válido diferente do infinito gera o grupo. Temos $\ell>3$, $p\ne\ell$ e ambos têm 256 bits. Cabem nas hipóteses aritméticas do [teorema 1.1](https://hexagonmath.org/pdf/2612.03048v1#page=1) para pontos do grupo. O enunciado é assintótico. A leitura do código não fornece o tempo de execução para uma instância concreta.

## Três quantidades que não devem ser somadas

1. **A aproximação do resumo.** A observação 1.3 exibe cerca de $2^{87}$ ao omitir fatores da expressão assintótica. Esse número não fixa o trabalho total nem o nível de segurança.
2. **A parcela de tamanho finito.** Na notação do artigo, $\ell$ é a ordem, e $n=3+\lceil\log_2\ell\rceil=259$. A [equação (2.1)](https://hexagonmath.org/pdf/2612.03048v1#page=4) dá $a=17$, $\lceil\log_2 n\rceil=9$, $d=11$, $g=2$, $B=65537$ e $Y=B^2$. A parcela $Y^2 n^{d/2}$ da cota (2.4) está estritamente entre $2^{108}$ e $2^{109}$, por comparação dos quadrados em inteiros. Falta o fator $D_*$. Também não se trata de um piso de operações.
3. **Tamanhos da construção auxiliar.** Os itens abaixo descrevem objetos e enumerações específicas. Podem estar dentro dos fatores ocultos do artigo. Não são medições de tempo.

## O que a contagem de marcações realmente limita

No [§5.3](https://hexagonmath.org/pdf/2612.03048v1#page=9), $g_0=N=4$, $\delta=24\cdot4^4=6144$ e $a_*=49$. Assim $J_{\max}=4(6144+49+4+5)=24808$. A condição para o primo auxiliar é

$$
m_0>24\cdot24808^4=9090300805683707904.
$$

O [§10.2](https://hexagonmath.org/pdf/2612.03048v1#page=16) toma todas as marcações de uma base ordenada. O [§11](https://hexagonmath.org/pdf/2612.03048v1#page=18) testa cada uma para descartar as que anulam o denominador identicamente. Com $M=9090300805683707905$, inteiro que serve apenas como limite, para todo primo permitido obtemos

$$
|\mathrm{GL}_8(\mathbb F_{m_0})|
=\prod_{i=0}^7(m_0^8-m_0^i)
\ge ((M-1)M^7)^8>2^{4030}.
$$

A justificativa da fórmula conta, a cada coluna, os vetores fora do espaço gerado pelas anteriores. [Custos15.piso](Custos.lean) certifica a desigualdade a partir desse produto. **A contagem vale para a enumeração literal quando a reconstrução é executada.** O [§7.1](https://hexagonmath.org/pdf/2612.03048v1#page=13) também prevê soma direta se a busca das formas esgotar o corpo sem sucesso. A prova só garante que essa alternativa fica restrita a tamanhos limitados. Não determinamos qual caminho uma entrada específica de 256 bits seguiria. A contagem não dá uma cota universal de tempo ou de memória.

## Outra checagem de tamanho

O §5.3 fornece dois postos. O primeiro é $8^8=16.777.216$. No segundo, o determinante de $50I_3+\mathbf1\mathbf1^\top$ vale $50^2\cdot53$. A ordem do segundo menor é

$$
r=4^{12}(50^2\cdot53)^4=5\,171\,105\,628\,160\,000\,000\,000\,000\,000.
$$

Se escrito como matriz quadrada densa, esse menor tem $2^{184}<r^2<2^{185}$ posições. Uma posição comporta um elemento do anel. O número de bits por posição, a possibilidade de recomputação e representações implícitas impedem converter esse resultado em um piso de RAM. O cálculo confere a substituição nas fórmulas de posto, sem provar Riemann–Roch.

## Tempo e memória da composição

No [apêndice J](https://hexagonmath.org/pdf/2612.03048v1#page=53), a contagem de frequências admite $D_*Y^2$. O número de grupos por frequência admite $D_*n^{d/2}$, e a análise cobra $D_*$ por grupo. Produtos de uma quantidade fixa de fatores $D_*=2^{O(\sqrt n)}$ continuam nessa classe. A estimativa para as chamadas internas é a premissa decisiva do [§23.5](https://hexagonmath.org/pdf/2612.03048v1#page=39).

* Com limites uniformes $D$ para as quantidades auxiliares, $T+D(T+D^2)\le(1+2D)T$ se $T\ge D^2$. Esta condição vale assintoticamente para uma envoltória $T$ com o crescimento indicado. Em paralelo à soma interna ativa fica uma soma externa suspensa. Com mais um bloco auxiliar, o pico desses três blocos é no máximo $3D$ se cada um cabe em $D$.
* Reutilizar memória entre grupos e frequências exige uma execução sequencial. O [§15.2](https://hexagonmath.org/pdf/2612.03048v1#page=25) exige ainda espaço para o sistema inteiro, as séries, as tabelas e os dados de amostragem. O argumento depende dos limites dos graus, dos postos e dos comprimentos em bits. Não deduzimos deles um tamanho concreto de RAM.
* Com $d\sim c\sqrt{n/\log_2 n}$, a expressão principal é $2/c+c/2$. O mínimo 2 ocorre apenas em $c=2$, pois a diferença para 2 é $(c-2)^2/(2c)$. Em Lean verificamos o mínimo e a desigualdade de composição. Ficam condicionados à análise anterior de Kiltz os fatores omitidos e o número de chamadas.
* No [§22](https://hexagonmath.org/pdf/2612.03048v1#page=35), o caso geral sem informação de ordem inclui fatoração aleatória. O artigo separa tempo esperado e pico de memória em cada execução. Para o grupo de ordem prima conhecida acima, a análise relevante é a determinística.

[Resultados inteiros](registros/cotas.txt) · [Verificação de fontes](registros/fontes.txt) · [Voltar à etapa 15](README.md)
