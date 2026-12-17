// Grade completa de cinco variáveis. Testa a extensão de A5 por posto direto.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>

using Termos = std::array<int, 10>;
using Linha = std::array<int, 21>;
using Ponto = std::array<int, 5>;

static void exigir(bool b) {
    if (!b) std::abort();
}

static int potencia(int x, int n) {
    int z = 1;
    for (int j = 0; j < n; ++j) z *= x;
    return z;
}

template<std::size_t N>
static std::array<int, N> digitos(int z, int p) {
    std::array<int, N> v{};
    for (auto &x : v) {
        x = z % p;
        z /= p;
    }
    exigir(z == 0);
    return v;
}

// Para grau 2 ou 3 uma fatoração homogênea tem um fator linear.
// Os graus individuais se somam, então os dois suportes devem ser disjuntos.
// Gera todos os produtos possíveis, inclusive os múltiplos escalares.
static std::vector<int> produtos(int p, int e, const Termos &masc) {
    std::vector<int> redutivel(potencia(p, 10));
    for (int a = 1; a < potencia(p, 5); ++a) {
        auto linear = digitos<5>(a,p);
        unsigned usados = 0;
        for (int i = 0; i < 5; ++i) if (linear[i]) usados |= 1U << i;
        std::vector<int> termos;
        for (unsigned m = 1; m < 32; ++m)
            if (!(m & usados) && std::popcount(m) == e-1) termos.push_back(static_cast<int>(m));
        int limite = potencia(p, static_cast<int>(termos.size()));
        for (int b = 1; b < limite; ++b) {
            auto resto = digitos<10>(b,p);
            Termos v{};
            for (int i = 0; i < 5; ++i) if (linear[i]) {
                for (size_t j = 0; j < termos.size(); ++j) {
                    int m = (1 << i) | termos[j];
                    auto it = std::find(masc.begin(), masc.end(), m);
                    exigir(it != masc.end());
                    v[it-masc.begin()] = linear[i]*resto[j] % p;
                }
            }
            int codigo = 0;
            for (int i = 9; i >= 0; --i) codigo = p*codigo+v[i];
            exigir(codigo > 0);
            redutivel[codigo] = 1;
        }
    }
    return redutivel;
}

static int posto(int p, const Termos &c, const std::vector<Termos> &valores,
                 const std::vector<Linha> &av) {
    int n = p == 2 ? 6 : 21;
    std::array<Linha,21> base{};
    int r = 0;
    for (size_t k = 0; k < av.size(); ++k) {
        int h = 0;
        for (int j = 0; j < 10; ++j) h += c[j]*valores[k][j];
        if (h%p == 0) continue;
        Linha v = av[k];
        for (int i = 0; i < n; ++i) {
            int z = v[i];
            if (!z) continue;
            if (!base[i][i]) {
                // Em F2 e F3 cada escalar não nulo é seu próprio inverso.
                for (int j = i; j < n; ++j) base[i][j] = (v[j]*z)%p;
                if (++r == n) return r;
                break;
            }
            for (int j = i; j < n; ++j) v[j] = (v[j]+(p-z)*base[i][j])%p;
        }
    }
    return r;
}

static void painel(int p, int e) {
    Termos masc{};
    int l = 0;
    for (unsigned m = 1; m < 32; ++m) if (std::popcount(m) == e) masc[l++] = m;
    exigir(l == 10);
    const auto red = produtos(p,e,masc);
    std::vector<Linha> av;
    std::vector<Termos> valores;
    const int pontos = potencia(p,5);
    for (int k = 0; k < pontos; ++k) {
        Ponto x = digitos<5>(k*17%pontos,p);
        Termos t{};
        for (int j = 0; j < 10; ++j) {
            int v = 1;
            for (int i = 0; i < 5; ++i) if (masc[j] & (1 << i)) v *= x[i];
            t[j] = v%p;
        }
        valores.push_back(t);
        Linha v{};
        v[0] = 1;
        for (int i = 0; i < 5; ++i) v[i+1] = x[i];
        int h = 6;
        if (p == 3) for (int i = 0; i < 5; ++i)
            for (int j = i; j < 5; ++j) v[h++] = x[i]*x[j]%p;
        exigir(h == (p == 2 ? 6 : 21));
        av.push_back(v);
    }
    int ir = 0, re = 0, falha_ir = 0, falha_re = 0;
    int limite = potencia(p,10);
    #pragma omp parallel for schedule(static) reduction(+:ir,re,falha_ir,falha_re)
    for (int a = 1; a < limite; ++a) {
        auto c = digitos<10>(a,p);
        auto it = std::find_if(c.begin(),c.end(),[](int z){return z != 0;});
        if (*it != 1) continue;
        bool falha = posto(p,c,valores,av) < (p == 2 ? 6 : 21);
        if (red[a]) {
            ++re;
            falha_re += falha;
        } else {
            ++ir;
            falha_ir += falha;
        }
    }
    exigir(ir+re == (limite-1)/(p-1));
    exigir(falha_re == re); // 1-L^(p-1) anula a parcela com fator linear L não nulo.
    if (p == 3) exigir(falha_ir == 0);
    if (p == 2 && e == 3) exigir(falha_ir > 0);
    std::cout << p << ',' << e << ',' << ir+re << ',' << ir << ',' << falha_ir
              << ',' << re << ',' << falha_re << '\n';
}

int main() {
    std::cout << "p,grau,classes,irredutiveis,perdas_irredutiveis,redutiveis,perdas_redutiveis\n";
    for (const auto p : {2,3}) for (const auto e : {2,3}) painel(p,e);
}
