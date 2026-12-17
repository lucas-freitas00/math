# Rodada 16 · Protocolo da competição

Seis agentes trabalham em pastas separadas. Cada um escreve três previsões antes dos próprios testes e comunica o SHA-256 do texto. Conferimos os arquivos na reprodução. A sequência de trabalho é registrada na conversa. O resumo criptográfico fixa o conteúdo, sem funcionar como carimbo de tempo externo. A coordenação reserva a revisão cruzada para depois dos ensaios de cada participante.

## Regras

- C designa a conjectura conservadora, E a experimental e R a radical. As letras indicam intenção, sem efeito na pontuação.
- Toda hipótese precisa de um domínio, uma previsão e uma forma de detectar falha. Uma previsão derrubada continua na tabela. Uma prova de enunciado mais fraco não confirma o enunciado original.
- Distinguimos ensaio finito, argumento em papel e certificado de Lean. A conclusão mais forte só recebe crédito no escopo que a sustenta. A avaliação de segurança exige evidência independente.
- Uma contraprova deve obedecer às hipóteses do enunciado que derruba. Um exemplo que viola uma hipótese serve como controle. Quando se explicita uma generalização refutada, é ela que recebe o rótulo de contraprova.
- Repetir uma execução confirma sua reprodutibilidade. Uma revisão de mérito procura erros e compara previsões com testemunhas ou demonstrações diferentes.
- Os testes de assinaturas públicas com chaves descartáveis são um controle de conformidade separado. Não entram na disputa nem estimam a dificuldade do problema inverso.

## Pontuação definida para esta disputa

Aplicamos a rubrica por hipótese e somamos os pontos de cada equipe. Os critérios são cumulativos, exceto pelas faixas de desempenho. Os pontos sinalizam material para revisão e não estimam probabilidades nem prioridade científica.

| Critério | Pontos |
|---|---:|
| Previsão fundamentada com domínio identificável | 5 |
| Teste reproduzido com resultado verificável | 10 |
| Contraexemplo pertinente e reproduzido a conjectura ou generalização explícita | 20 |
| Ganho verificado de 10× ou 100× na tarefa sintética completa | 25 ou 40 |
| Verificação formal em Lean da conclusão central, inclusive sua refutação | 50 |
| Resultado matemático novo com revisão independente e confirmação de novidade | 100 |

Exigimos correção da saída e tarefas equivalentes para reconhecer ganho. Tempo e pico de memória do processo são métricas distintas. Um ganho no vetor, uma extrapolação ou uma redução na contagem de produtos isolada não pontuam como ganho global. Testes de tempo ficam separados das comparações determinísticas. Sem confirmação externa de originalidade não concedemos os 100 pontos.
