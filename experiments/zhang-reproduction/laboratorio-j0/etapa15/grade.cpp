// Teste independente da grade de §15.1. Somente polinômios bivariados sintéticos.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int dim = 15; // grau total até quatro
using Linha = std::array<int, dim>;
using Forma = std::array<int, 6>; // x², xy, y², x, y, 1

struct No {
    Forma quad{};
    Linha mon{};
};

std::vector<No> malha(int p, int lado, int d) {
    std::vector<No> out;
    for (int y = 0; y < lado; ++y) {
        for (int x = 0; x < lado; ++x) {
            No z;
            z.quad = {x*x%p, x*y%p, y*y%p, x, y, 1};
            int pos = 0, px = 1;
            for (int i = 0; i <= d; ++i) {
                int v = px;
                for (int j = 0; j <= d-i; ++j) {
                    z.mon.at(pos++) = v;
                    v = v*y%p;
                }
                px = px*x%p;
            }
            out.push_back(z);
        }
    }
    return out;
}

// Base escalonada das avaliações nas posições onde a exclusão não se anula.
int posto(const std::vector<No>& nos, const Forma& f, int p, int n, const Linha& inv) {
    std::array<Linha, dim> base{};
    int r = 0;
    for (const No& z : nos) {
        int valor = 0;
        for (int k = 0; k < 6; ++k) valor += z.quad[k]*f[k];
        if (valor%p == 0) continue;
        Linha a = z.mon;
        for (int i = 0; i < n; ++i) {
            int c = a[i];
            if (!c) continue;
            if (!base[i][i]) {
                for (int j = i; j < n; ++j) base[i][j] = a[j]*inv[c]%p;
                if (++r == n) return r;
                break;
            }
            for (int j = i+1; j < n; ++j) a[j] = (a[j]+(p-c)*base[i][j])%p;
        }
    }
    return r;
}

void painel(int p, int d) {
    const int n = (d+1)*(d+2)/2;
    if (n > dim || p > dim || d+3 > p) throw std::invalid_argument("parâmetros");
    Linha inv{};
    for (int i = 1; i < p; ++i) {
        for (int j = 1; j < p; ++j) if (i*j%p == 1) inv[i] = j;
        if (!inv[i]) throw std::logic_error("corpo");
    }
    // Um representante por classe de múltiplos escalares não nulos.
    std::vector<Forma> formas;
    for (int piv = 0; piv < 6; ++piv) {
        int qtd = 1;
        for (int j = piv+1; j < 6; ++j) qtd *= p;
        for (int codigo = 0; codigo < qtd; ++codigo) {
            int v = codigo;
            Forma f{};
            f[piv] = 1;
            for (int j = piv+1; j < 6; ++j) { f[j] = v%p; v /= p; }
            formas.push_back(f);
        }
    }
    for (int lado : {d+2,d+3}) {
        auto nos = malha(p,lado,d);
        int falhas = 0, menor = n;
        #pragma omp parallel for reduction(+:falhas) reduction(min:menor) schedule(static)
        for (int i = 0; i < static_cast<int>(formas.size()); ++i) {
            int r = posto(nos,formas[i],p,n,inv);
            falhas += r < n;
            if (r < menor) menor = r;
        }
        std::cout << p << ',' << d << ",2," << lado << ',' << formas.size() << ','
                  << n << ',' << menor << ',' << falhas << '\n';
    }
}
}

int main() {
    std::cout << "p,d,e,lado,exclusoes,colunas,posto_minimo,deficientes\n";
    for (int p : {5,7,11}) for (int d : {2,3,4}) if (d+3 <= p) painel(p,d);
}
