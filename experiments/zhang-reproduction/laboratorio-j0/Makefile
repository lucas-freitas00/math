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

check: dados provas bitcoin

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
