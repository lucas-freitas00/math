# Controle de conformidade do BIP 340

**32 assinaturas originais aceitas, 96 controles rejeitados, zero divergências** por lote de 128 casos. Repetimos com chaves novas. O [registro](registros.txt) contém as contagens de um lote. Trata-se de uma verificação de interoperabilidade das assinaturas Schnorr. Não mede a dificuldade de obter um segredo a partir de uma chave pública.

O [programa C](conformidade.c) usa `getrandom` e a API da libsecp256k1 para gerar 32 pares descartáveis e assinar quatro mensagens de cada tamanho em bytes, 0, 1, 17, 32, 33, 64, 100 e 255. A fonte de aleatoriedade do sistema também fornece a aleatoriedade auxiliar. O programa testa o original e três alterações isoladas.

1. Inverte um bit na mensagem, ou troca a mensagem vazia pelo byte 1.
2. Inverte um bit no fim da assinatura original.
3. Substitui a chave pública pela próxima do lote, voltando à primeira no último caso.

O [segundo verificador](conferir.py) confere as mudanças, a distinção das 32 chaves públicas e todas as decisões pela [referência Python do BIP 340](https://github.com/bitcoin/bips/blob/01b72c1d9261c9c8fef2708387824180c217ee4f/bip-0340/reference.py). Só mensagens, assinaturas, chaves públicas e decisões passam pelo canal local entre os processos. Não há entrada de chaves de terceiros, arquivo de chaves, transação, carteira ou acesso à rede. Os dados sorteados variam de uma execução para outra.

## Reproduzir em Linux

O [script](verificar.sh) usa GCC, Git, Python 3 e ferramentas GNU. Forneça uma pasta `R` com estas três cópias locais nas revisões indicadas.

| Subpasta de R | Revisão | Uso |
|---|---|---|
| `bitcoin-core/secp256k1` | [813a75e](https://github.com/bitcoin-core/secp256k1/tree/813a75ea98aa5fde3956951114bdab0000e7d66d) | Biblioteca compilada dos [71 arquivos conferidos](../../etapa11/fontes.tsv) |
| `bitcoin/bips` | [01b72c1](https://github.com/bitcoin/bips/tree/01b72c1d9261c9c8fef2708387824180c217ee4f) | Especificações 340 e 341 e verificação de referência |
| `bitcoin/bitcoin` | [e5c0f0b](https://github.com/bitcoin/bitcoin/tree/e5c0f0b3eeaaf4e8f8beb54616b9ca0b23d09c75) | Conferência estática do interpretador, da chave pública e dos parâmetros internos |

Na pasta `laboratorio-j0`, com `R` apontando para o diretório absoluto das fontes, execute

```sh
make etapa16-bitcoin SECP256K1="$R/bitcoin-core/secp256k1" FONTES16="$R"
```

As duas variáveis também permitem separar o diretório dos 71 arquivos do diretório com os [oito arquivos de parâmetros](../../etapa15/fontes.csv) e `bitcoin/bips/bip-0340/reference.py`. O script confere os identificadores de conteúdo antes de compilar a biblioteca e usar a referência Python. A compilação usa uma cópia temporária. O Bitcoin Core completo e a execução de scripts de transação ficam fora do controle.
