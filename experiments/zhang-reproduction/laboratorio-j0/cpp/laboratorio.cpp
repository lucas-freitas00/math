// Censo fechado de corpos pequenos. Um campo por tarefa OpenMP.
#include "curvas.hpp"
#include "extensao.hpp"

#include <algorithm>
#include <exception>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <omp.h>
#include <set>
#include <sstream>
#include <string_view>

namespace {
using lab::Lado;
using lab::Linha;

std::string_view coorte(int p, int n) {
    if (!lab::primo(n)) return "composta";
    if (p == n) return "anomala";
    if (n < p && p % 24 == 7 && n % 24 == 1) return "estrita";
    return "prima_ampliada";
}

void lado_csv(std::ostream& out, const Lado& l) {
    out << ',' << l.n << ',' << l.d << ',' << l.orbitas_2 << ',' << l.orbitas_3
        << ',' << l.orbitas_6 << ',' << l.cegos << ',' << l.previsao;
}

std::string original(const Linha& r) {
    const auto classe = coorte(r.p, r.base.n);
    std::ostringstream out;
    out << r.p << ',' << classe << ',' << r.t << ',' << r.beta << ',' << r.a << ',' << r.b;
    lado_csv(out, r.base);
    lado_csv(out, r.torcao);
    out << ',';
    if (classe == "estrita") {
        const auto medido = lab::ordem_extensao(r.p);
        if (medido != std::int64_t(r.base.n) * r.torcao.n)
            throw std::logic_error("ordem em Fp²");
        out << medido;
    }
    out << '\n';
    return out.str();
}

struct Bloco {
    std::string curva, sexticas;
    std::exception_ptr erro;
};

void calcular_campo(int p, bool completo, Bloco& bloco) {
    // Cada classe módulo cubos fornece duas classes módulo sextas potências.
    // Começamos por 7 para compartilhar a execução com a bateria anterior.
    std::set<int> cubos;
    std::ostringstream linhas;
    const auto par = [&](int c) {
        if (!cubos.insert(lab::potencia(c, (p-1)/3, p)).second) return;
        const Linha r = lab::calcular(p, c);
        if (c == 7 && p % 12 == 7) bloco.curva = original(r);
        if (!completo) return;
        const int ct = lab::constante_torcao(p, c);
        const auto emitir = [&](int b, int outro, const Lado& lado) {
            linhas << p << ',' << b << ',' << outro << ',' << p+1-lado.n
                   << ',' << lado.n << ',' << lado.d << ',' << lado.cegos << '\n';
        };
        emitir(c, ct, r.base);
        emitir(ct, c, r.torcao);
    };
    par(7);
    if (!completo) return;
    for (int c = 1; c < p && cubos.size() < 3; ++c) par(c);
    if (cubos.size() != 3) throw std::logic_error("classes de cubos incompletas");
    bloco.sexticas = linhas.str();
}

void escrever(const std::filesystem::path& arquivo, std::string_view cabecalho,
              const std::vector<Bloco>& dados, std::string Bloco::*membro) {
    std::ofstream out;
    out.exceptions(std::ios::badbit | std::ios::failbit);
    out.open(arquivo, std::ios::binary);
    out << cabecalho << '\n';
    for (const auto& bloco : dados) out << bloco.*membro;
    out.close();
}
}  // namespace

int main(int argc, char** argv) try {
    const std::string_view modo = argc > 1 ? argv[1] : "";
    const bool referencia = modo == "--referencia";
    const bool completo = modo == "--completo";
    if (argc != 3 || (!referencia && !completo && modo != "--ampliado")) {
        std::cerr << "Uso: laboratorio {--referencia|--ampliado|--completo} pasta_de_saida\n";
        return 2;
    }
    const int limite = referencia ? 4095 : 8191;
    std::vector<int> primos;
    for (int p = 131; p <= limite; ++p)
        if ((completo ? p % 3 == 1 : p % 12 == 7) && lab::primo(p)) primos.push_back(p);

    // Os maiores campos saem primeiro. Cada índice é escrito por uma única
    // thread. A ordenação final não depende do escalonamento nem do hardware.
    const int total = static_cast<int>(primos.size());
    std::vector<Bloco> blocos(total);
    int threads = 0;
    #pragma omp parallel default(none) shared(blocos, primos, threads, total, completo)
    {
        #pragma omp single
        threads = omp_get_num_threads();
        #pragma omp for schedule(dynamic, 1)
        for (int i = total-1; i >= 0; --i) {
            try {
                calcular_campo(primos[i], completo, blocos[i]);
            } catch (...) {
                blocos[i].erro = std::current_exception();
            }
        }
    }
    for (int i = 0; i < total; ++i) {
        if (blocos[i].erro) {
            std::cerr << "p=" << primos[i] << ": ";
            std::rethrow_exception(blocos[i].erro);
        }
    }
    const std::filesystem::path pasta(argv[2]);
    std::filesystem::create_directories(pasta);
    escrever(pasta / (referencia ? "referencia.csv" : "curvas_8191.csv"),
             "p,coorte,t,beta,A,B,base_n,base_d,base_orbitas_2,base_orbitas_3,"
             "base_orbitas_6,base_cegos,base_previsao,torcao_n,torcao_d,torcao_orbitas_2,"
             "torcao_orbitas_3,torcao_orbitas_6,torcao_cegos,torcao_previsao,ordem_fp2_medida",
             blocos, &Bloco::curva);
    if (completo)
        escrever(pasta / "sexticas.csv", "p,c,par,t,n,d,cegos", blocos, &Bloco::sexticas);
    std::cout << "campos=" << total << " threads=" << threads << '\n';
} catch (const std::exception& erro) {
    std::cerr << erro.what() << '\n';
    return 1;
}
