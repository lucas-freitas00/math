// Soma das intensidades corrigidas por leis cúbicas. Sem arquivos de entrada.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <memory>
#include <numeric>
#include <omp.h>
#include <stdexcept>
#include <string>

using Pixel = std::uint16_t;
using Soma = std::uint64_t;
using U = std::uint32_t;
constexpr int N = 1 << 18, niveis = 4096, bloco = 1024;
enum Rota { quadro, blocos, direta, consulta, histograma };
constexpr const char *nomes[] = {"quadro", "blocos", "direta", "consulta", "histograma"};

struct Lei {
    U a, b, c, d;
    Pixel operator()(Soma x) const {
        Soma y = ((a*x + b)*x + c)*x + d;
        return static_cast<Pixel>(std::min<Soma>(65535, (y + (1u << 23)) >> 24));
    }
};
static_assert(sizeof(Lei) == 16);

struct Entrega {
    std::array<Soma, 128> totais{};
    std::size_t bytes = 0, temporarios = 0;
    bool operator==(const Entrega &) const = default;
};

// Os vetores coexistem até a entrega. Contamos só os bytes pedidos pelos dados.
template<class T>
auto alocar(std::size_t n, Entrega &e, bool temporario = false) {
    std::unique_ptr<T[]> p(n ? new T[n] : nullptr);
    e.bytes += sizeof(T)*n;
    if (temporario) e.temporarios += sizeof(T)*n;
    return p;
}

Soma materializar(const Pixel *imagem, Lei f, Pixel *buf, int passo) {
    Soma total = 0;
    for (int i = 0; i < N; i += passo) {
        for (int k = 0; k < passo; ++k) buf[k] = f(imagem[i+k]);
        total = std::accumulate(buf, buf+passo, total);
    }
    return total;
}

void rodada(Rota r, int m, int equipe, Entrega &e) {
    int passo = r == quadro ? N : r == blocos ? bloco : r == consulta ? niveis : 0;
    auto imagem = alocar<Pixel>(N, e);
    auto leis = alocar<Lei>(m, e);
    auto saida = alocar<Soma>(m, e);
    auto buf = alocar<Pixel>(passo*equipe, e, true);
    auto freq = alocar<U>(r == histograma ? niveis : 0, e, true);
    for (U i = 0; i < N; ++i) {
        U z = i*2654435761u + 7919u;
        imagem[i] = ((z ^ (z >> 16))*2246822519u) >> 20;
    }
    for (U j = 0; j < static_cast<U>(m); ++j)
        leis[j] = {1+(13*j+7)%27, (397*j+17)%4096,
                   (235711*j+1471)%8388608, (18937009*j+1267)%536870912};
    if (r == histograma) {
        std::fill_n(freq.get(), niveis, 0u);
        for (int i = 0; i < N; ++i) ++freq[imagem[i]];
    }
    #pragma omp parallel for num_threads(equipe) schedule(static)
    for (int j = 0; j < m; ++j) {
        if (omp_get_num_threads() != equipe) std::abort();
        int ini = omp_get_thread_num()*passo;
        Lei f = leis[j];
        Soma total = 0;
        if (r == histograma) {
            for (int x = 0; x < niveis; ++x) total += Soma(freq[x])*f(x);
        } else if (r == direta) {
            for (int i = 0; i < N; ++i) total += f(imagem[i]);
        } else if (r == consulta) {
            Pixel *lut = buf.get()+ini;
            for (int x = 0; x < niveis; ++x) lut[x] = f(x);
            for (int i = 0; i < N; ++i) total += lut[imagem[i]];
        } else {
            total = materializar(imagem.get(), f, buf.get()+ini, passo);
        }
        saida[j] = total;
    }
    std::copy_n(saida.get(), m, e.totais.begin());
}

// VmHWM é do processo deste executável, sem herdar o máximo do lançador Python.
long pico_kib() {
    std::ifstream status("/proc/self/status");
    std::string campo;
    while (status >> campo) {
        long valor;
        if (campo == "VmHWM:" && status >> valor && valor > 0) return valor;
        std::getline(status, campo);
    }
    throw std::runtime_error("VmHWM indisponível");
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int r = std::stoi(argv[1]), m = std::stoi(argv[2]);
    if (r < 0 || r > 4 || (m != 1 && m != 16 && m != 128)) return 2;
    omp_set_dynamic(0);
    int equipe = std::min(m, omp_get_max_threads());
    Entrega antes, depois;
    rodada(Rota(r), m, equipe, antes);
    auto t = std::chrono::steady_clock::now();
    rodada(Rota(r), m, equipe, depois);
    auto ns = std::chrono::duration_cast<std::chrono::nanoseconds>(
        std::chrono::steady_clock::now()-t).count();
    if (antes != depois || ns <= 0) return 1;
    auto rss = pico_kib();
    std::cout << m << ',' << nomes[r] << ',' << equipe << ',' << depois.bytes
              << ',' << depois.temporarios << ',' << ns << ',' << rss << ',';
    for (int j = 0; j < m; ++j) std::cout << (j ? " " : "") << depois.totais[j];
    std::cout << '\n';
}
