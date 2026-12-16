// Censo fechado de curvas sintéticas y²=x³+7. Sem entrada de pontos ou parâmetros.
#include <cstdint>
#include <exception>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#include <omp.h>

namespace {
using i64 = std::int64_t;
constexpr int minimo = 131;
constexpr int limite = (1 << 20) - 1;

void exigir(bool cond, const char* teste) {
    if (!cond) throw std::logic_error(teste);
}

int mais(int a, int b, int p) {
    const int r = a + b;
    return r >= p ? r - p : r;
}

// Ordem por diferenças finitas. Os primeiros valores das diferenças sucessivas
// de x³+7 são 7,1,6,6. A recorrência independe do teste de traço em Python.
int ordem(int p) {
    std::vector<std::uint8_t> multiplicidade(p);
    multiplicidade[0] = 1;
    int quad = 1;
    for (int y = 1; y <= p/2; ++y) {
        multiplicidade[quad] = 2;
        if (y < p/2) quad = mais(quad, 2*y + 1, p);
    }
    int n = 1, f = 7, d = 1, dd = 6;
    for (int x = 0; x < p; ++x) {
        n += multiplicidade[f];
        f = mais(f, d, p);
        d = mais(d, dd, p);
        dd = mais(dd, 6, p);
    }
    exigir(f == 7 && d == 1 && dd == 6, "diferenças finitas");
    return n;
}

struct Ponto {
    int x = -1, y = 0;
};

struct Curva {
    const int p;
    std::vector<int> inv, raiz;

    explicit Curva(int primo) : p(primo), inv(p), raiz(p, -1) {
        inv[1] = 1;
        for (int a = 2; a < p; ++a) inv[a] = p - i64(p/a)*inv[p%a] % p;
        for (int y = 0; y <= p/2; ++y) raiz[i64(y)*y % p] = y;
    }
    int reduzir(i64 z) const {
        const int r = static_cast<int>(z % p);
        return r < 0 ? r+p : r;
    }
    int cubo(int x) const { return static_cast<int>((i64(x)*x % p)*x % p); }
    Ponto somar(Ponto u, Ponto v) const {
        if (u.x < 0) return v;
        if (v.x < 0) return u;
        int m;
        if (u.x == v.x) {
            if (u.y != v.y || u.y == 0) return {};
            m = reduzir(3LL*u.x*u.x % p * inv[mais(u.y, u.y, p)]);
        } else {
            const int dx = v.x-u.x;
            m = reduzir(i64(v.y-u.y)*inv[dx < 0 ? dx+p : dx]);
        }
        const int x = reduzir(i64(m)*m-u.x-v.x);
        return {x, reduzir(i64(m)*(u.x-x)-u.y)};
    }
    // Ação do conjugado nos pontos racionais, sem conhecer o período previsto.
    Ponto conjugado(Ponto ponto) const {
        Ponto soma;
        for (int e = p; e > 0; e /= 2) {
            if (e%2) soma = somar(soma, ponto);
            if (e > 1) ponto = somar(ponto, ponto);
        }
        return soma;
    }
};

struct Permutacao {
    std::vector<int> imagem;
    std::vector<std::uint8_t> fibras;
    explicit Permutacao(int tam) : imagem(tam, -1), fibras(tam) {}
    void ligar(int a, int b) {
        exigir(imagem[a] < 0 || imagem[a] == b, "projeção incompatível");
        imagem[a] = b;
        exigir(fibras[a] < 6, "fibra excede seis pontos");
        ++fibras[a];
    }
    std::pair<int, int> medir(int tamanho, int pontos) const {
        std::vector<bool> visto(imagem.size());
        int periodo = 0, ciclos = 0;
        for (int i = 0; i < static_cast<int>(imagem.size()); ++i) {
            if (imagem[i] < 0 || visto[i]) continue;
            int j = i, passos = 0;
            do {
                exigir(!visto[j] && imagem[j] >= 0, "cauda ou imagem ausente");
                exigir(fibras[j] == tamanho, "tamanho da fibra");
                visto[j] = true;
                ++passos;
                j = imagem[j];
            } while (j != i);
            exigir(!periodo || periodo == passos, "períodos distintos");
            periodo = passos;
            ++ciclos;
        }
        exigir(i64(periodo)*ciclos*tamanho == pontos, "cobertura");
        return {periodo, ciclos};
    }
};

std::string analisar(int p, int n) {
    const Curva e(p);
    Permutacao completa(2*p), abscissa(p), cubica(p);
    int afins = 0;
    for (int x = 0; x < p; ++x) {
        const int x3 = e.cubo(x);
        const int y = e.raiz[mais(x3, 7, p)];
        if (y < 0) continue;
        exigir(x && y, "órbita com estabilizador");
        for (int v : {y, p-y}) {
            const Ponto q = e.conjugado({x, v});
            exigir(q.x > 0 && q.y > 0, "imagem excepcional");
            const int q3 = e.cubo(q.x);
            exigir(i64(q.y)*q.y % p == mais(q3, 7, p), "imagem fora da curva");
            completa.ligar(2*x + v%2, 2*q.x + q.y%2);
            abscissa.ligar(x, q.x);
            cubica.ligar(x3, q3);
            ++afins;
        }
    }
    exigir(afins == n-1, "contagem por raízes");
    std::ostringstream linha;
    linha << p << ',' << n;
    for (const auto& [periodo, ciclos] : {completa.medir(1, afins),
            abscissa.medir(2, afins), cubica.medir(6, afins)})
        linha << ',' << periodo << ',' << ciclos;
    return linha.str();
}
}  // namespace

int main() try {
    std::vector<std::uint8_t> primo(limite+1, 1);
    primo[0] = primo[1] = 0;
    for (int i = 2; i*i <= limite; ++i)
        if (primo[i])
            for (int j = i*i; j <= limite; j += i) primo[j] = 0;
    std::vector<int> campos;
    for (int p = minimo; p <= limite; ++p)
        if (p%24 == 7 && primo[p]) campos.push_back(p);
    const int total = static_cast<int>(campos.size());
    std::vector<std::string> linhas(total);
    std::vector<std::exception_ptr> erros(total);
    int equipe = 0;
    #pragma omp parallel default(none) shared(equipe, total, campos, primo, linhas, erros)
    {
        #pragma omp single
        equipe = omp_get_num_threads();
        #pragma omp for schedule(dynamic,1)
        for (int i = total-1; i >= 0; --i) {
            try {
                const int p = campos[i], n = ordem(p);
                if (n < p && n%24 == 1 && primo[n]) linhas[i] = analisar(p, n);
            } catch (...) {
                erros[i] = std::current_exception();
            }
        }
    }
    std::cout << "p,n,periodo_ponto,ciclos_ponto,periodo_x,ciclos_x,periodo_x3,ciclos_x3\n";
    int selecionadas = 0;
    for (int i = 0; i < total; ++i) {
        if (erros[i]) {
            std::cerr << "p=" << campos[i] << ' ';
            std::rethrow_exception(erros[i]);
        }
        if (!linhas[i].empty()) {
            ++selecionadas;
            std::cout << linhas[i] << '\n';
        }
    }
    std::cerr << "campos=" << total << " selecionadas=" << selecionadas
              << " threads=" << equipe << '\n';
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
