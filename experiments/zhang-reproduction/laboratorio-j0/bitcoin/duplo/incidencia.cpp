// Modelo cíclico abstrato. Os vértices são ciclos das permutações T e D.
// Cada classe observada dá uma unidade de peso à aresta dos ciclos que a contêm.
#include <algorithm>
#include <array>
#include <cstdint>
#include <exception>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <omp.h>

namespace {
using i64 = std::int64_t;

void exigir(bool ok, const char* motivo) {
    if (!ok) throw std::runtime_error(motivo);
}

bool primo(int n) {
    if (n < 2) return false;
    for (int f = 2; f*f <= n; ++f)
        if (n % f == 0) return false;
    return true;
}

struct Perfil {
    int p = 0, n = 0, r = 0, t = 0, d = 0, td = 0;
};

Perfil selecionar(const char* arquivo) {
    std::ifstream entrada(arquivo);
    std::string linha;
    exigir(std::getline(entrada, linha) && !linha.empty(), "CSV ausente ou vazio");
    if (linha.back() == '\r') linha.pop_back();
    exigir(linha == "p,n,r,ord_p,ord_2,ord_2p", "cabeçalho inesperado");
    Perfil melhor;
    while (std::getline(entrada, linha)) {
        Perfil x;
        std::istringstream in(linha);
        char sep = 0;
        exigir(bool(in >> x.p), "p ausente");
        for (auto campo : {&x.n, &x.r, &x.t, &x.d, &x.td})
            exigir((in >> sep) && sep == ',' && (in >> *campo), "linha malformada");
        exigir((in >> std::ws).eof(), "coluna extra");
        exigir(x.p >= (1 << 20) && x.p < (1 << 26) && x.p % 24 == 7 &&
               x.n > 1 && x.n < x.p && x.r > 0 && 192LL*x.r == x.n-1 &&
               std::gcd(x.r, 6) == 1 && primo(x.p) && primo(x.n),
               "perfil sintético fora do domínio");
        const i64 traco = x.p+1-x.n;
        exigir(traco*traco <= 4LL*x.p, "ordem fora do intervalo de Hasse");
        if (x.t == 32*x.r && x.d == 3*x.r && (!melhor.p || x.p < melhor.p))
            melhor = x;
    }
    exigir(entrada.eof(), "falha de leitura");
    exigir(melhor.p != 0, "nenhum modelo com os dois períodos pedidos");
    return melhor;
}

// Representante mínimo da classe por 1, pelos dois sinais ou pelas seis raízes.
// A raiz cúbica é encontrada sem usar as ordens declaradas para T e D.
struct Projecao {
    int n, tamanho, beta = 1;
    Projecao(int ordem, int fibra) : n(ordem), tamanho(fibra) {
        if (tamanho == 6) {
            while (beta < n && (i64(beta)*beta + beta + 1) % n) ++beta;
            exigir(beta < n, "raiz cúbica ausente");
        }
    }
    int classe(int a) const {
        if (tamanho == 1) return a;
        const int b = std::min(a, n-a);
        if (tamanho == 2) return b;
        const int c = i64(a)*beta % n;
        const int e = (2*n-a-c) % n;  // beta² = -1 - beta
        return std::min({b, c, n-c, e, n-e});
    }
};

struct Medida {
    int periodo = 0, ciclos = 0;
};

template<class F>
Medida percorrer(const Projecao& q, int fator, F visitar) {
    std::vector<bool> visto(q.n);
    Medida m;
    for (int z = 1; z < q.n; ++z) {
        if (visto[z] || q.classe(z) != z) continue;
        int atual = z, passos = 0;
        do {
            exigir(atual && !visto[atual], "trajetória não fecha na origem");
            visto[atual] = true;
            visitar(atual, m.ciclos);
            ++passos;
            atual = q.classe(i64(atual)*fator % q.n);
        } while (atual != z);
        exigir(!m.periodo || passos == m.periodo, "períodos não uniformes");
        m.periodo = passos;
        ++m.ciclos;
    }
    exigir(i64(m.periodo)*m.ciclos*q.tamanho == q.n-1, "cobertura incompleta");
    return m;
}

std::string analisar(const Perfil& a, int fibra) {
    const Projecao q(a.n, fibra);
    // Os perfis filtrados têm no máximo 6 e 64 ciclos, respectivamente.
    // O produto pode ter muitos mais e é percorrido sem armazenar rótulos.
    std::vector<std::uint8_t> t(a.n), d(a.n);
    auto rotular = [&](int fator, auto& labels) {
        return percorrer(q, fator, [&](int z, int i) {
            exigir(i < 255, "ordem incompatível com os rótulos");
            labels[z] = i+1;
        });
    };
    const Medida T = rotular(a.p, t), D = rotular(2, d);
    if (fibra == 1)
        exigir(T.periodo == a.t && D.periodo == a.d, "períodos T ou D divergentes");

    // Matriz de incidência pesada. Na lista de vértices, D começa após T.
    const int nt = T.ciclos, nd = D.ciclos;
    std::vector<int> peso(nt*nd);
    for (int z = 1; z < a.n; ++z) {
        exigir(bool(t[z]) == bool(d[z]), "domínios distintos");
        if (t[z]) ++peso[(t[z]-1)*nd + (d[z]-1)];
    }
    std::vector<int> pai(nt+nd);
    std::iota(pai.begin(), pai.end(), 0);
    auto raiz = [&](int v) {
        while (pai[v] != v) v = pai[v];
        return v;
    };
    int arestas = 0, minimo = a.n, maximo = 0;
    for (int i = 0; i < nt; ++i) {
        for (int j = 0; j < nd; ++j) {
            const int w = peso[i*nd+j];
            if (!w) continue;
            ++arestas;
            minimo = std::min(minimo, w);
            maximo = std::max(maximo, w);
            pai[raiz(nt+j)] = raiz(i);
        }
    }
    std::vector<int> ct(nt+nd), cd(nt+nd), ctd(nt+nd);
    for (int i = 0; i < nt; ++i) ++ct[raiz(i)];
    for (int j = 0; j < nd; ++j) ++cd[raiz(nt+j)];

    int anterior = -1, grupo = -1;
    const Medida TD = percorrer(q, 2*a.p, [&](int z, int ciclo) {
        exigir(t[z] != 0, "classe do produto fora do domínio");
        const int atual = raiz(t[z]-1);
        if (ciclo != anterior) {
            anterior = ciclo;
            grupo = atual;
            ++ctd[grupo];
        }
        exigir(atual == grupo, "o produto mudou de componente");
    });
    if (fibra == 1) exigir(TD.periodo == a.td, "período do produto divergente");

    int componentes = 0, capacidade = 0;
    int tmin = nt, tmax = 0, dmin = nd, dmax = 0;
    bool transitivo = true;
    for (int i = 0; i < nt+nd; ++i) {
        if (pai[i] != i) continue;
        ++componentes;
        capacidade += ct[i]*cd[i];
        tmin = std::min(tmin, ct[i]);
        tmax = std::max(tmax, ct[i]);
        dmin = std::min(dmin, cd[i]);
        dmax = std::max(dmax, cd[i]);
        transitivo = transitivo && ctd[i] == 1;
    }
    std::ostringstream out;
    out << a.p << ',' << a.n << ',' << a.r << ',' << fibra << ',' << (a.n-1)/fibra
        << ',' << T.periodo << ',' << nt << ',' << D.periodo << ',' << nd
        << ',' << arestas << ',' << minimo << ',' << maximo << ',' << componentes
        << ',' << tmin << ',' << tmax << ',' << dmin << ',' << dmax
        << ',' << (arestas == capacidade) << ',' << TD.periodo << ',' << TD.ciclos
        << ',' << transitivo << '\n';
    return out.str();
}
}  // namespace

int main(int argc, char** argv) try {
    exigir(argc == 2, "uso: incidencia perfis.csv");
    const Perfil a = selecionar(argv[1]);
    std::array<std::string, 3> linhas;
    std::array<std::exception_ptr, 3> erros{};
    #pragma omp parallel for schedule(dynamic,1) num_threads(std::min(3, omp_get_max_threads()))
    for (int i = 0; i < 3; ++i) {
        try {
            linhas[i] = analisar(a, std::array{1, 2, 6}[i]);
        } catch (...) {
            erros[i] = std::current_exception();
        }
    }
    for (const auto& erro : erros) if (erro) std::rethrow_exception(erro);
    std::cout << "p,n,r,d,valores,periodo_t,ciclos_t,periodo_d,ciclos_d,arestas,"
                 "peso_min,peso_max,componentes,t_min,t_max,d_min,d_max,completas,"
                 "periodo_td,ciclos_td,td_transitivo\n";
    for (const auto& linha : linhas) std::cout << linha;
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
