CXX ?= g++
CXXFLAGS ?= -O3
FLAGS = -std=c++20 -Wall -Wextra -Wpedantic -Werror -fopenmp
PY = python3 -IBS
OUT = .build
export OMP_NUM_THREADS ?= 9
export OMP_DYNAMIC = FALSE
export OMP_MAX_ACTIVE_LEVELS = 1

.PHONY: all check dados provas benchmark sanitizar
all: $(OUT)/laboratorio $(OUT)/precisao

$(OUT):
	mkdir -p $@

$(OUT)/laboratorio: cpp/laboratorio.cpp cpp/curvas.hpp cpp/extensao.hpp | $(OUT)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

$(OUT)/precisao: cpp/precisao.cpp cpp/extensao.hpp | $(OUT)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

check: dados provas bitcoin duplo etapa5 etapa6 etapa7 etapa8 etapa9 etapa10

SRC_D = bitcoin/duplo
OUT_D = $(OUT)/duplo
PROG_D = projecao geometria incidencia

.PHONY: duplo duplo-dados duplo-lean duplo-sanitizar
duplo: duplo-dados duplo-lean

$(OUT_D): | $(OUT)
	mkdir -p $@

$(OUT_D)/%: $(SRC_D)/%.cpp | $(OUT_D)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

duplo-dados: $(addprefix $(OUT_D)/,$(PROG_D))
	$(PY) $(SRC_D)/perfis.py > $(OUT_D)/perfis.csv
	$(PY) $(SRC_D)/reserva.py > $(OUT_D)/reserva.csv
	$(OUT_D)/projecao > $(OUT_D)/projecao.csv
	$(OUT_D)/geometria > $(OUT_D)/geometria.csv
	$(OUT_D)/incidencia $(OUT_D)/perfis.csv > $(OUT_D)/incidencia.csv
	$(PY) $(SRC_D)/validar.py $(OUT_D) > $(OUT_D)/resumo.txt
	set -e; for f in perfis.csv reserva.csv projecao.csv geometria.csv incidencia.csv resumo.txt; do cmp $(SRC_D)/registros/$$f $(OUT_D)/$$f; done

duplo-lean: | $(OUT_D)
	$(PY) $(SRC_D)/provas.py $(OUT_D) > $(OUT_D)/lean.txt
	cmp $(SRC_D)/registros/lean.txt $(OUT_D)/lean.txt

duplo-sanitizar: | $(OUT_D)
	set -e; for f in $(PROG_D); do \
	    $(CXX) $(SAN) $(FLAGS) $(SRC_D)/$$f.cpp -o $(OUT_D)/$$f-san; \
	done
	$(OUT_D)/projecao-san > $(OUT_D)/projecao-san.csv
	$(OUT_D)/geometria-san > $(OUT_D)/geometria-san.csv
	$(OUT_D)/incidencia-san $(SRC_D)/registros/perfis.csv > $(OUT_D)/incidencia-san.csv
	set -e; for f in $(PROG_D); do cmp $(SRC_D)/registros/$$f.csv $(OUT_D)/$$f-san.csv; done

.PHONY: bitcoin bitcoin-dados bitcoin-lean bitcoin-sanitizar
bitcoin: bitcoin-dados bitcoin-lean

$(OUT)/bitcoin: | $(OUT)
	mkdir -p $@

$(OUT)/bitcoin/ciclos: bitcoin/ciclos.cpp | $(OUT)/bitcoin
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

bitcoin-dados: $(OUT)/bitcoin/ciclos
	$< > $(OUT)/bitcoin/ciclos.csv
	cmp bitcoin/registros/ciclos.csv $(OUT)/bitcoin/ciclos.csv
	$(PY) bitcoin/conferir.py $(OUT)/bitcoin/ciclos.csv > $(OUT)/bitcoin/relatorio.txt
	cmp bitcoin/registros/relatorio.txt $(OUT)/bitcoin/relatorio.txt

bitcoin-lean: | $(OUT)/bitcoin
	cd lean && $(PY) verificar.py --bitcoin > ../$(OUT)/bitcoin/lean.txt
	cmp bitcoin/registros/lean.txt $(OUT)/bitcoin/lean.txt

bitcoin-sanitizar: | $(OUT)/bitcoin
	$(CXX) $(SAN) $(FLAGS) bitcoin/ciclos.cpp -o $(OUT)/bitcoin/san
	$(OUT)/bitcoin/san > $(OUT)/bitcoin/san.csv
	cmp bitcoin/registros/ciclos.csv $(OUT)/bitcoin/san.csv

dados: all
	$(OUT)/laboratorio --completo $(OUT)
	cmp registros/curvas_8191.csv $(OUT)/curvas_8191.csv
	cmp registros/sexticas.csv $(OUT)/sexticas.csv
	$(PY) cpp/conferir.py $(OUT)/curvas_8191.csv --contar-fp2
	$(PY) cpp/controle_ciclico.py $(OUT)/curvas_8191.csv > $(OUT)/ciclico.md
	$(PY) cpp/sexticas.py $(OUT)/sexticas.csv > $(OUT)/sexticas.txt
	$(PY) cpp/sexticas.py --prever > $(OUT)/previsao.csv
	cmp registros/previsao.csv $(OUT)/previsao.csv
	$(PY) cpp/sexticas.py --ordens $(OUT)/previsao.csv > $(OUT)/ordens.csv
	$(PY) cpp/mesma_ordem.py > $(OUT)/mesma_ordem.txt
	$(PY) cpp/classificacao.py $(OUT)
	$(OUT)/precisao > $(OUT)/precisao.txt
	set -e; for f in ciclico.md sexticas.txt ordens.csv mesma_ordem.txt classificacao.csv pares.csv precisao.txt; do cmp registros/$$f $(OUT)/$$f; done

provas: | $(OUT)
	cd lean && $(PY) verificar.py > ../$(OUT)/lean.txt
	cmp registros/lean.txt $(OUT)/lean.txt

benchmark: $(OUT)/laboratorio
	$(PY) cpp/benchmark.py $< > $(OUT)/benchmark.csv
	cat $(OUT)/benchmark.csv

SAN = -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all
sanitizar: | $(OUT)
	$(CXX) $(SAN) $(FLAGS) cpp/laboratorio.cpp -o $(OUT)/lab_san
	$(CXX) $(SAN) $(FLAGS) cpp/precisao.cpp -o $(OUT)/precisao_san
	$(OUT)/lab_san --completo $(OUT)/san
	cmp registros/curvas_8191.csv $(OUT)/san/curvas_8191.csv
	cmp registros/sexticas.csv $(OUT)/san/sexticas.csv
	$(OUT)/precisao_san > $(OUT)/san/precisao.txt
	cmp registros/precisao.txt $(OUT)/san/precisao.txt

# Quinta rodada. As leituras do arquivo de orientação usam apenas os CSV versionados.
SRC5 = etapa5
OUT5 = $(OUT)/etapa5
PROG5 = isogenias varredura
.PHONY: etapa5 etapa5-dados etapa5-lean etapa5-sanitizar etapa5-origem
etapa5: etapa5-dados etapa5-lean

$(OUT5): | $(OUT)
	mkdir -p $@

$(OUT5)/%: $(SRC5)/%.cpp | $(OUT5)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa5-dados: $(addprefix $(OUT5)/,$(PROG5))
	$(OUT5)/isogenias > $(OUT5)/isogenias.csv
	$(OUT5)/varredura > $(OUT5)/varredura.csv
	$(PY) $(SRC5)/criterios.py $(OUT5)/isogenias.csv $(OUT5)/varredura.csv > $(OUT5)/criterios.txt
	$(PY) $(SRC5)/series.py > $(OUT5)/series.txt
	set -e; for f in isogenias.csv varredura.csv criterios.txt series.txt; do cmp $(SRC5)/registros/$$f $(OUT5)/$$f; done

etapa5-lean: | $(OUT5)
	(set -e; cd lean; for f in Transporte Residuos Tarifa; do lean -j2 -DwarningAsError=true ../$(SRC5)/$$f.lean; done) > $(OUT5)/lean.txt
	cmp $(SRC5)/registros/lean.txt $(OUT5)/lean.txt

etapa5-sanitizar: | $(OUT5)
	set -e; for f in $(PROG5); do \
	    $(CXX) $(SAN) $(FLAGS) $(SRC5)/$$f.cpp -o $(OUT5)/$$f-san; \
	    $(OUT5)/$$f-san > $(OUT5)/$$f-san.csv; \
	    cmp $(SRC5)/registros/$$f.csv $(OUT5)/$$f-san.csv; \
	done

etapa5-origem: | $(OUT5)
	test -n "$(NAKAMURA)"
	$(PY) $(SRC5)/reproduzir.py "$(NAKAMURA)" > $(OUT5)/origem.txt
	cmp $(SRC5)/registros/origem.txt $(OUT5)/origem.txt

# Sexta rodada. O CSV integral fica em .build com a soma SHA-256 versionada.
SRC6 = etapa6
OUT6 = $(OUT)/etapa6
PY6 = preprint frobenius custos interpolacao
.PHONY: etapa6 etapa6-dados etapa6-lean etapa6-sanitizar
etapa6: etapa6-dados etapa6-lean

$(OUT6): | $(OUT)
	mkdir -p $@

$(OUT6)/%: $(SRC6)/%.cpp | $(OUT6)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa6-dados: $(OUT6)/censo $(OUT6)/testemunhas
	$(OUT6)/censo > $(OUT6)/censo.csv
	$(OUT6)/censo --todas > $(OUT6)/todas.csv
	(cd $(OUT6) && sha256sum todas.csv) > $(OUT6)/todas.sha256
	$(OUT6)/testemunhas > $(OUT6)/testemunhas.txt
	$(PY) $(SRC6)/sinais.py $(OUT6)/todas.csv > $(OUT6)/sinais.csv
	set -e; for f in $(PY6); do $(PY) $(SRC6)/$$f.py > $(OUT6)/$$f.txt; done
	set -e; for f in censo.csv todas.sha256 sinais.csv testemunhas.txt $(addsuffix .txt,$(PY6)); do \
	    cmp $(SRC6)/registros/$$f $(OUT6)/$$f; \
	done

etapa6-lean: | $(OUT6)
	(set -e; cd lean; for f in Contagem Cancelamento; do lean -j2 -DwarningAsError=true ../$(SRC6)/$$f.lean; done) > $(OUT6)/lean.txt
	cmp $(SRC6)/registros/lean.txt $(OUT6)/lean.txt

etapa6-sanitizar: | $(OUT6)
	set -e; for f in censo testemunhas; do \
	    $(CXX) $(SAN) $(FLAGS) $(SRC6)/$$f.cpp -o $(OUT6)/$$f-san; \
	    $(OUT6)/$$f-san > $(OUT6)/$$f-san.txt; \
	done
	cmp $(SRC6)/registros/censo.csv $(OUT6)/censo-san.txt
	cmp $(SRC6)/registros/testemunhas.txt $(OUT6)/testemunhas-san.txt

# Sétima rodada. Só usa os novos ensaios e os módulos de séries das etapas 5 e 6.
SRC7 = etapa7
OUT7 = $(OUT)/etapa7
TXT7 = potencias estrutura revisao
.PHONY: etapa7 etapa7-dados etapa7-lean etapa7-sanitizar
etapa7: etapa7-dados etapa7-lean

$(OUT7): | $(OUT)
	mkdir -p $@

$(OUT7)/%: $(SRC7)/%.cpp | $(OUT7)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa7-dados: $(OUT7)/censo $(OUT7)/ordens
	$(OUT7)/censo > $(OUT7)/censo.csv
	$(OUT7)/ordens > $(OUT7)/ordens.txt
	$(PY) $(SRC7)/graus.py > $(OUT7)/graus.csv
	set -e; for f in $(TXT7); do $(PY) $(SRC7)/$$f.py > $(OUT7)/$$f.txt; done
	set -e; for f in censo.csv graus.csv ordens.txt $(addsuffix .txt,$(TXT7)); do \
	    cmp $(SRC7)/registros/$$f $(OUT7)/$$f; \
	done

etapa7-lean: | $(OUT7)
	(set -e; cd lean; for f in Potencias Grau; do lean -j2 -DwarningAsError=true ../$(SRC7)/$$f.lean; done) > $(OUT7)/lean.txt
	cmp $(SRC7)/registros/lean.txt $(OUT7)/lean.txt

etapa7-sanitizar: | $(OUT7)
	set -e; for f in censo ordens; do \
	    $(CXX) $(SAN) $(FLAGS) $(SRC7)/$$f.cpp -o $(OUT7)/$$f-san; \
	    $(OUT7)/$$f-san > $(OUT7)/$$f-san.txt; \
	done
	cmp $(SRC7)/registros/censo.csv $(OUT7)/censo-san.txt
	cmp $(SRC7)/registros/ordens.txt $(OUT7)/ordens-san.txt

# Oitava rodada. A reprodução compara dados exatos e reprocessa tempos publicados.
SRC8 = etapa8
OUT8 = $(OUT)/etapa8
REG8 = $(SRC8)/registros
CSV8 = curvas operacoes limiares frequencia escalas resumo replica/resumo comparacao
TXT8 = auditoria bip340 lider modelo
.PHONY: etapa8 etapa8-dados etapa8-lean etapa8-medir etapa8-sanitizar
etapa8: etapa8-dados etapa8-lean

$(OUT8): | $(OUT)
	mkdir -p $@

$(OUT8)/ensaio: cpp/series_truncadas.hpp

$(OUT8)/%: $(SRC8)/%.cpp | $(OUT8)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

$(OUT8)/curvas.csv: $(SRC8)/curvas.py | $(OUT8)
	$(PY) $< > $@.tmp && mv $@.tmp $@

etapa8-dados: $(OUT8)/ensaio $(OUT8)/frequencia $(OUT8)/curvas.csv
	$(OUT8)/ensaio $(OUT8)/curvas.csv > $(OUT8)/operacoes.csv
	$(OUT8)/ensaio $(OUT8)/curvas.csv --limiares > $(OUT8)/limiares.csv
	$(OUT8)/frequencia $(OUT8)/curvas.csv > $(OUT8)/frequencia.csv
	$(PY) $(SRC8)/escalas.py > $(OUT8)/escalas.csv
	$(PY) $(SRC8)/auditoria.py > $(OUT8)/auditoria.txt
	$(PY) $(SRC8)/bip340.py > $(OUT8)/bip340.txt
	$(PY) $(SRC8)/lider.py $(OUT8)/curvas.csv > $(OUT8)/lider.txt
	$(PY) $(SRC8)/modelo.py $(OUT8) > $(OUT8)/modelo.txt
	$(PY) $(SRC8)/resumir.py $(OUT8) $(REG8) > $(OUT8)/resumo.csv
	mkdir -p $(OUT8)/replica
	$(PY) $(SRC8)/resumir.py $(OUT8) $(REG8)/replica > $(OUT8)/replica/resumo.csv
	$(PY) $(SRC8)/comparar.py $(OUT8) > $(OUT8)/comparacao.csv
	$(PY) $(SRC8)/graficos.py $(OUT8) $(OUT8)/graficos
	set -e; for f in $(addsuffix .csv,$(CSV8)) $(addsuffix .txt,$(TXT8)) graficos/ganhos.svg graficos/limiar.svg; do \
	    case "$$f" in graficos/*) original=$(SRC8);; *) original=$(REG8);; esac; \
	    cmp $$original/$$f $(OUT8)/$$f; \
	done

etapa8-lean: | $(OUT8)
	(set -e; cd lean; for f in Custo Limiar; do lean -j2 -DwarningAsError=true ../$(SRC8)/$$f.lean; done) > $(OUT8)/lean.txt
	cmp $(REG8)/lean.txt $(OUT8)/lean.txt

# Ensaios novos ficam separados da série de referência. Permitir a execução sequencial.
etapa8-medir: $(OUT8)/ensaio $(OUT8)/curvas.csv
	cmp $(REG8)/curvas.csv $(OUT8)/curvas.csv
	mkdir -p $(OUT8)/medicoes
	set -e; for t in 1 9; do \
	    OMP_NUM_THREADS=$$t $(OUT8)/ensaio $(OUT8)/curvas.csv 7 \
	        > $(OUT8)/medicoes/tempos$$t.csv 2> $(OUT8)/medicoes/rss$$t.txt; \
	done
	$(PY) $(SRC8)/resumir.py $(REG8) $(OUT8)/medicoes > $(OUT8)/medicoes/resumo.csv

etapa8-sanitizar: $(OUT8)/curvas.csv
	set -e; for f in frequencia ensaio; do \
	    $(CXX) $(SAN) $(FLAGS) $(SRC8)/$$f.cpp -o $(OUT8)/$$f-san; \
	    $(OUT8)/$$f-san $(OUT8)/curvas.csv > $(OUT8)/$$f-san.csv; \
	done
	$(OUT8)/ensaio-san $(OUT8)/curvas.csv --limiares > $(OUT8)/limiares-san.csv
	cmp $(REG8)/frequencia.csv $(OUT8)/frequencia-san.csv
	cmp $(REG8)/operacoes.csv $(OUT8)/ensaio-san.csv
	cmp $(REG8)/limiares.csv $(OUT8)/limiares-san.csv

# Nona rodada. Dois polinômios e três formas de distribuir a precisão.
SRC9 = etapa9
OUT9 = $(OUT)/etapa9
REG9 = $(SRC9)/registros
CURVAS9 = $(REG8)/curvas.csv
.PHONY: etapa9 etapa9-dados etapa9-lean etapa9-medir etapa9-sanitizar
etapa9: etapa9-dados etapa9-lean

$(OUT9): | $(OUT)
	mkdir -p $@

$(OUT9)/compartilhar: $(SRC9)/compartilhar.cpp cpp/duas_saidas.hpp cpp/series_truncadas.hpp | $(OUT9)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa9-dados: $(OUT9)/compartilhar
	$< $(CURVAS9) > $(OUT9)/operacoes.csv
	$(PY) $(SRC9)/modelo.py $(CURVAS9) $(OUT9)/operacoes.csv > $(OUT9)/modelo.csv
	$(PY) $(SRC9)/escala.py $(CURVAS9) $(OUT9)/operacoes.csv > $(OUT9)/escala.csv
	$(PY) $(SRC9)/conferir.py $(CURVAS9) $(OUT9)/operacoes.csv > $(OUT9)/conferencia.csv
	$(PY) $(SRC9)/tempos.py $(CURVAS9) $(REG9) > $(OUT9)/tempos.csv
	$(PY) $(SRC9)/grafico.py $(CURVAS9) $(OUT9)/operacoes.csv $(OUT9)/cortes.svg
	set -e; for f in operacoes modelo escala conferencia tempos; do cmp $(REG9)/$$f.csv $(OUT9)/$$f.csv; done
	cmp $(SRC9)/cortes.svg $(OUT9)/cortes.svg

etapa9-lean: | $(OUT9)
	(cd lean && lean -j2 -DwarningAsError=true ../$(SRC9)/Compartilhar.lean) > $(OUT9)/lean.txt
	cmp $(REG9)/lean.txt $(OUT9)/lean.txt

# A medição produz quatro séries novas e deixa os registros publicados intactos.
etapa9-medir: $(OUT9)/compartilhar
	mkdir -p $(OUT9)/medicoes
	set -e; for p in a b; do for t in 1 9; do \
	    OMP_NUM_THREADS=$$t $< $(CURVAS9) --medir \
	        > $(OUT9)/medicoes/tempo-$$p-$$t.csv 2> $(OUT9)/medicoes/rss-$$p-$$t.txt; \
	done; done
	$(PY) $(SRC9)/tempos.py $(CURVAS9) $(OUT9)/medicoes > $(OUT9)/medicoes/tempos.csv

etapa9-sanitizar: | $(OUT9)
	$(CXX) $(SAN) $(FLAGS) $(SRC9)/compartilhar.cpp -o $(OUT9)/compartilhar-san
	$(OUT9)/compartilhar-san $(CURVAS9) > $(OUT9)/san.csv
	cmp $(REG9)/operacoes.csv $(OUT9)/san.csv

# Décima rodada. Cadeias de adição e projeção antecipada de duas saídas.
SRC10 = etapa10
OUT10 = $(OUT)/etapa10
REG10 = $(SRC10)/registros
OTIMAS10 = $(REG10)/otimas.csv
CADEIAS10 = $(REG10)/metodos.csv
PAINEL10 = $(OUT10)/painel
.PHONY: etapa10 etapa10-dados etapa10-lean etapa10-medir etapa10-sanitizar
etapa10: etapa10-dados etapa10-lean

$(OUT10): | $(OUT)
	mkdir -p $@

$(PAINEL10): $(SRC10)/painel.cpp cpp/duas_saidas.hpp cpp/series_truncadas.hpp | $(OUT10)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa10-dados: $(PAINEL10)
	$(PY) $(SRC10)/otimas.py > $(OUT10)/otimas.csv
	$(PY) $(SRC10)/metodos.py > $(OUT10)/metodos.csv
	cmp $(REG10)/otimas.csv $(OUT10)/otimas.csv
	cmp $(REG10)/metodos.csv $(OUT10)/metodos.csv
	$(PY) $(SRC10)/auditar.py $(OUT10)/otimas.csv $(OUT10)/metodos.csv > $(OUT10)/auditoria.csv
	$(PAINEL10) $(REG8)/curvas.csv $(OUT10)/otimas.csv $(OUT10)/metodos.csv > $(OUT10)/operacoes.csv
	$(PY) $(SRC10)/escala.py > $(OUT10)/escala.csv
	$(PY) $(SRC10)/bitcoin.py > $(OUT10)/bitcoin.txt
	for f in auditoria escala operacoes bitcoin; do \
	    ext=csv; [ "$$f" != bitcoin ] || ext=txt; \
	    cmp $(REG10)/$$f.$$ext $(OUT10)/$$f.$$ext; \
	done

etapa10-lean: | $(OUT10)
	(cd lean && for f in Cadeias Projecao; do lean -j2 -DwarningAsError=true ../$(SRC10)/$$f.lean; done) > $(OUT10)/lean.txt
	cmp $(REG10)/lean.txt $(OUT10)/lean.txt

etapa10-medir: $(PAINEL10)
	mkdir -p $(OUT10)/medicoes
	set -e; for p in a b; do for t in 1 9; do \
	    OMP_NUM_THREADS=$$t $< $(REG8)/curvas.csv $(OTIMAS10) $(CADEIAS10) --medir-$$p \
	        > $(OUT10)/medicoes/tempo-$$p-$$t.csv 2> $(OUT10)/medicoes/rss-$$p-$$t.txt; \
	done; done

etapa10-sanitizar: $(PAINEL10)
	$(CXX) $(SAN) $(FLAGS) $(SRC10)/painel.cpp -o $(OUT10)/painel-san
	ASAN_OPTIONS=detect_leaks=0 $(OUT10)/painel-san $(REG8)/curvas.csv $(OTIMAS10) $(CADEIAS10) > $(OUT10)/san.csv
	cmp $(REG10)/operacoes.csv $(OUT10)/san.csv

# Décima primeira rodada. Os testes numéricos arquivados independem do código externo.
SRC11 = etapa11
OUT11 = $(OUT)/etapa11
REG11 = $(SRC11)/registros
MED11 = $(OUT11)/medicoes
SECP256K1 ?= $(OUT11)/upstream
.PHONY: etapa11 etapa11-medir etapa11-sanitizar

etapa11:
	$(PY) $(SRC11)/cadeias.py $(OUT11)/gerados
	cmp $(REG11)/cadeias.csv $(OUT11)/gerados/cadeias.csv
	$(PY) $(SRC11)/resumo.py $(REG11) > $(OUT11)/resumo.txt
	cmp $(REG11)/resumo.txt $(OUT11)/resumo.txt
	$(PY) $(SRC11)/api.py $(REG11) > $(OUT11)/integracao.txt
	cmp $(REG11)/integracao.txt $(OUT11)/integracao.txt
	$(PY) $(SRC11)/resumo.py $(REG11)/replica > $(OUT11)/resumo-replica.txt
	cmp $(REG11)/replica/resumo.txt $(OUT11)/resumo-replica.txt
	$(PY) $(SRC11)/api.py $(REG11)/replica > $(OUT11)/integracao-replica.txt
	cmp $(REG11)/replica/integracao.txt $(OUT11)/integracao-replica.txt

etapa11-medir: etapa11
	bash $(SRC11)/executar.sh "$(SECP256K1)" $(MED11) medir
	$(PY) $(SRC11)/resumo.py $(MED11) > $(MED11)/resumo.txt
	bash $(SRC11)/executar.sh "$(SECP256K1)" $(MED11) integrar
	$(PY) $(SRC11)/api.py $(MED11) > $(MED11)/integracao.txt

etapa11-sanitizar: etapa11
	bash $(SRC11)/executar.sh "$(SECP256K1)" $(OUT11)/san sanitizar

# Etapa 12. A auditoria usa a amostra arquivada. O alvo amostra requer NumPy.
SRC12 = etapa12
OUT12 = $(OUT)/etapa12
REG12 = $(SRC12)/registros
PAINEL12 = $(OUT12)/painel
CPU_A ?= 2
CPU_B ?= 5
.PHONY: etapa12 etapa12-dados etapa12-controles etapa12-residuos etapa12-caminhos etapa12-lean etapa12-amostra etapa12-medir etapa12-sanitizar
etapa12: etapa12-dados etapa12-controles etapa12-residuos etapa12-caminhos etapa12-lean

$(OUT12): | $(OUT)
	mkdir -p $@

$(PAINEL12): $(SRC12)/painel.cpp | $(OUT12)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa12-amostra: | $(OUT12)
	python3 -I $(SRC12)/amostra.py > $(OUT12)/entrada.csv
	cmp $(REG12)/entrada.csv $(OUT12)/entrada.csv

etapa12-controles: | $(OUT12)
	$(PY) $(SRC12)/auditoria.py artigo > $(OUT12)/artigo.txt
	cmp $(REG12)/artigo.txt $(OUT12)/artigo.txt
	$(PY) $(SRC12)/auditoria.py controles > $(OUT12)/controles.csv
	cmp $(REG12)/controles.csv $(OUT12)/controles.csv

etapa12-residuos: | $(OUT12)
	$(PY) $(SRC12)/residuo.py > $(OUT12)/residuo.csv
	cmp $(REG12)/residuo.csv $(OUT12)/residuo.csv

etapa12-caminhos: | $(OUT12)
	$(PY) $(SRC12)/caminhos.py > $(OUT12)/caminhos.csv
	cmp $(REG12)/caminhos.csv $(OUT12)/caminhos.csv

etapa12-lean: | $(OUT12)
	(cd lean && for f in Adjunta Certificado; do lean -j2 -DwarningAsError=true ../$(SRC12)/$$f.lean || exit 1; done) > $(OUT12)/lean.txt
	cmp $(REG12)/lean.txt $(OUT12)/lean.txt

etapa12-dados: $(PAINEL12)
	$< > $(OUT12)/custos.csv
	cmp $(REG12)/custos.csv $(OUT12)/custos.csv
	$(PY) $(SRC12)/custos.py $(OUT12) $(REG12) > $(OUT12)/resumo.csv
	cmp $(REG12)/resumo.csv $(OUT12)/resumo.csv

etapa12-medir: etapa12-dados
	mkdir -p $(OUT12)/medicoes
	test "$(CPU_A)" != "$(CPU_B)"
	OMP_NUM_THREADS=1 taskset -c $(CPU_A) $(PAINEL12) --medir > $(OUT12)/medicoes/tempo-$(CPU_A).csv
	OMP_NUM_THREADS=1 taskset -c $(CPU_B) $(PAINEL12) --medir > $(OUT12)/medicoes/tempo-$(CPU_B).csv
	$(PY) $(SRC12)/custos.py $(OUT12) $(OUT12)/medicoes $(CPU_A) $(CPU_B) > $(OUT12)/medicoes/resumo.csv

etapa12-sanitizar: | $(OUT12)
	$(CXX) $(SAN) -fno-pie -no-pie $(FLAGS) $(SRC12)/painel.cpp -o $(OUT12)/painel-san
	ASAN_OPTIONS=detect_leaks=0 $(OUT12)/painel-san > $(OUT12)/san.csv
	cmp $(REG12)/custos.csv $(OUT12)/san.csv

# Etapa 13. Contagem exata, auditoria da escala e tempos do ensaio sintético.
SRC13 = etapa13
OUT13 = $(OUT)/etapa13
REG13 = $(SRC13)/registros
MED13 = $(OUT13)/medicoes
PAINEL13 = $(OUT13)/painel
.PHONY: etapa13 etapa13-escala etapa13-lean etapa13-dados etapa13-sanitizar etapa13-medir

etapa13: etapa13-escala etapa13-lean etapa13-dados

$(OUT13): | $(OUT)
	mkdir -p $@

$(PAINEL13): $(SRC13)/painel.cpp | $(OUT13)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa13-escala: | $(OUT13)
	$(PY) $(SRC13)/escala.py $(OUT13)
	cmp $(REG13)/escala.csv $(OUT13)/escala.csv
	cmp $(REG13)/intervalos.csv $(OUT13)/intervalos.csv
	$(PY) $(SRC13)/grupos.py > $(OUT13)/grupos.txt
	cmp $(REG13)/grupos.txt $(OUT13)/grupos.txt

etapa13-lean: | $(OUT13)
	(cd lean && lean -j2 -DwarningAsError=true ../$(SRC13)/Custos.lean) > $(OUT13)/lean.txt
	cmp $(REG13)/lean.txt $(OUT13)/lean.txt

etapa13-dados: $(PAINEL13)
	$< > $(OUT13)/bruto.csv
	$(PY) $(SRC13)/conferir.py $(OUT13) > $(OUT13)/resumo.txt
	cmp $(REG13)/custos.csv $(OUT13)/custos.csv
	cmp $(REG13)/resumo.txt $(OUT13)/resumo.txt
	$(PY) $(SRC13)/conferir.py $(OUT13) $(REG13) 2 5 > $(OUT13)/tempos.csv
	cmp $(REG13)/tempos.csv $(OUT13)/tempos.csv

etapa13-sanitizar: etapa13-dados
	$(CXX) $(SAN) -fno-pie -no-pie $(FLAGS) $(SRC13)/painel.cpp -o $(OUT13)/painel-san
	ASAN_OPTIONS=detect_leaks=0 $(OUT13)/painel-san > $(OUT13)/san.csv
	cmp $(OUT13)/bruto.csv $(OUT13)/san.csv

etapa13-medir: etapa13-dados
	mkdir -p $(MED13)
	test "$(CPU_A)" != "$(CPU_B)"
	OMP_NUM_THREADS=1 taskset -c $(CPU_A) $(PAINEL13) --medir > $(MED13)/tempo-$(CPU_A).csv
	OMP_NUM_THREADS=1 taskset -c $(CPU_B) $(PAINEL13) --medir > $(MED13)/tempo-$(CPU_B).csv
	$(PY) $(SRC13)/conferir.py $(OUT13) $(MED13) $(CPU_A) $(CPU_B) > $(MED13)/tempos.csv

# Etapa 14. A comparação dos perfis e das varreduras usa somente dados sintéticos.
SRC14 = etapa14
OUT14 = $(OUT)/etapa14
REG14 = $(SRC14)/registros
PAINEL14 = $(OUT14)/auditoria
.PHONY: etapa14 etapa14-lean etapa14-dados etapa14-sanitizar

etapa14: etapa14-lean etapa14-dados

$(OUT14): | $(OUT)
	mkdir -p $@

$(PAINEL14): $(SRC14)/auditoria.cpp | $(OUT14)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa14-lean: | $(OUT14)
	(cd lean && for f in Fita Taxa; do lean -j2 -DwarningAsError=true ../$(SRC14)/$$f.lean || exit 1; done) > $(OUT14)/lean.txt
	cmp $(REG14)/lean.txt $(OUT14)/lean.txt

etapa14-dados: $(PAINEL14)
	$< caixas > $(OUT14)/caixas.csv
	$< localidade > $(OUT14)/localidade.csv
	$(PY) $(SRC14)/conferir.py $(OUT14) > $(OUT14)/conferencia.txt
	for f in caixas.csv localidade.csv resumo.csv perfis.csv fatores.csv conferencia.txt; do cmp $(REG14)/$$f $(OUT14)/$$f || exit 1; done

etapa14-sanitizar: etapa14-dados
	$(CXX) $(SAN) -fno-pie -no-pie $(FLAGS) $(SRC14)/auditoria.cpp -o $(OUT14)/auditoria-san
	ASAN_OPTIONS=detect_leaks=0 $(OUT14)/auditoria-san caixas > $(OUT14)/san-caixas.csv
	ASAN_OPTIONS=detect_leaks=0 $(OUT14)/auditoria-san localidade > $(OUT14)/san-localidade.csv
	cmp $(OUT14)/caixas.csv $(OUT14)/san-caixas.csv
	cmp $(OUT14)/localidade.csv $(OUT14)/san-localidade.csv

VERIFICADOR14 ?= $(OUT14)/fontes-v2
.PHONY: etapa14-controle etapa14-v2
etapa14: etapa14-controle

etapa14-controle: | $(OUT14)
	$(PY) $(SRC14)/controle_v2.py > $(OUT14)/controle.txt
	cmp $(REG14)/controle.txt $(OUT14)/controle.txt

# Opcional. Os dois arquivos da v2 são lidos somente depois de validar os hashes.
etapa14-v2: etapa14-controle
	$(PY) $(SRC14)/controle_v2.py "$(VERIFICADOR14)" > $(OUT14)/v2.txt
	cmp $(REG14)/v2.txt $(OUT14)/v2.txt

# Etapa 15. Auditoria da v1 de Kiltz com dados algébricos sintéticos.
SRC15 = etapa15
OUT15 = $(OUT)/etapa15
REG15 = $(SRC15)/registros
GRADE15 = $(OUT15)/grade
FONTES15 ?= $(OUT15)/fontes
.PHONY: etapa15 etapa15-lean etapa15-dados etapa15-sanitizar etapa15-fontes

etapa15: etapa15-lean etapa15-dados

$(OUT15): | $(OUT)
	mkdir -p $@

$(GRADE15): $(SRC15)/grade.cpp | $(OUT15)
	$(CXX) $(CXXFLAGS) $(FLAGS) $< -o $@

etapa15-lean: | $(OUT15)
	(cd lean && for f in Composicao Grade Custos; do lean -j2 -DwarningAsError=true ../$(SRC15)/$$f.lean || exit 1; done) > $(OUT15)/lean.txt
	cmp $(REG15)/lean.txt $(OUT15)/lean.txt
	! grep -E 'sorryAx|ofReduceBool|implementedBy' $(OUT15)/lean.txt

etapa15-dados: $(GRADE15)
	$(GRADE15) > $(OUT15)/grade.csv
	OMP_NUM_THREADS=1 $(GRADE15) > $(OUT15)/serial.csv
	cmp $(OUT15)/grade.csv $(OUT15)/serial.csv
	$(PY) $(SRC15)/grade.py $(OUT15)/grade.csv > $(OUT15)/divisibilidade.txt
	$(PY) $(SRC15)/conferir.py > $(OUT15)/cotas.txt
	for f in grade.csv divisibilidade.txt cotas.txt; do cmp $(REG15)/$$f $(OUT15)/$$f || exit 1; done

etapa15-sanitizar: etapa15-dados
	$(CXX) $(SAN) -fno-pie -no-pie $(FLAGS) $(SRC15)/grade.cpp -o $(OUT15)/grade-san
	ASAN_OPTIONS=detect_leaks=0 $(OUT15)/grade-san > $(OUT15)/san.csv
	cmp $(OUT15)/grade.csv $(OUT15)/san.csv

etapa15-fontes: | $(OUT15)
	$(PY) $(SRC15)/conferir.py "$(FONTES15)" > $(OUT15)/fontes.txt
	cmp $(REG15)/fontes.txt $(OUT15)/fontes.txt

# Etapa 16. Auditoria algébrica, provas em Lean e medições sintéticas.
FONTES16 ?= $(FONTES15)
.PHONY: etapa16 etapa16-bitcoin
etapa16:
	cd etapa16 && sh conferir.sh

etapa16-bitcoin:
	sh etapa16/bitcoin/verificar.sh "$(SECP256K1)" "$(FONTES16)"

# Etapa 17. Interpolação e multiplicidades em cortes de Segre.
NODE ?= node
.PHONY: etapa17
etapa17: | $(OUT)
	mkdir -p $(OUT)/etapa17
	$(NODE) etapa17/conferir.cjs > $(OUT)/etapa17/ensaio.txt
	cmp etapa17/registros/ensaio.txt $(OUT)/etapa17/ensaio.txt
	cat $(OUT)/etapa17/ensaio.txt

.PHONY: etapa18
etapa18:
	cd etapa18 && sh verificar.sh
