// Censo de curvas y²=x³+b de ordem prima com quatro núcleos estáveis de grau 3.
// Saída padrão agregada por C. --todas imprime uma linha por corpo.
#include <algorithm>
#include <array>
#include <cstdint>
#include <initializer_list>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
constexpr int limite = 70'000'000;
static_assert(limite <= 100'000'000);
using I = std::int64_t;

void exigir(bool ok, const char* mensagem) {
    if (!ok) throw std::logic_error(mensagem);
}

// Coeficientes em ordem crescente. O polinômio zero tem grau -1.
struct Pol {
    std::array<I, 17> c{};
    int grau = -1;
};

struct Corpo {
    int p;
    I mod(I a) const {
        const I r = a % p;
        return r < 0 ? r + p : r;
    }
    I pot(I a, I k) const {
        I r = 1;
        for (a = mod(a); k; k >>= 1) {
            if (k & 1) r = r*a % p;
            a = a*a % p;
        }
        return r;
    }
    I cubo(I a) const { return a*a % p * a % p; }

    Pol pol(std::initializer_list<I> l) const {
        Pol f;
        for (I a : l) f.c[++f.grau] = mod(a);
        return f;
    }
    void monico(Pol& f) const {
        if (f.grau < 0 || f.c[f.grau] == 1) return;
        const I inv = pot(f.c[f.grau], p-2);
        for (int i = 0; i <= f.grau; ++i) f.c[i] = f.c[i]*inv % p;
    }
    // O divisor é mônico. Cada coeficiente antes da redução acumula
    // no máximo 9 produtos na multiplicação e 9 subtrações, tudo em int64.
    Pol resto(Pol f, const Pol& g) const {
        exigir(g.grau >= 0 && g.c[g.grau] == 1, "divisor inválido");
        while (f.grau >= g.grau) {
            const I t = f.c[f.grau] % p;
            for (int i = 0; i < g.grau; ++i)
                f.c[f.grau-g.grau+i] -= t*g.c[i];
            f.c[f.grau--] = 0;
        }
        for (int i = 0; i <= f.grau; ++i) f.c[i] = mod(f.c[i]);
        while (f.grau >= 0 && !f.c[f.grau]) --f.grau;
        return f;
    }
    Pol mdc(Pol a, Pol b) const {
        while (b.grau >= 0) {
            monico(b);
            Pol r = resto(a, b);
            a = b;
            b = r;
        }
        monico(a);
        return a;
    }
    Pol convolucao(const Pol& a, const Pol& b) const {
        if (a.grau < 0 || b.grau < 0) return {};
        Pol r;
        r.grau = a.grau+b.grau;
        for (int i = 0; i <= a.grau; ++i)
            for (int j = 0; j <= b.grau; ++j)
                r.c[i+j] += a.c[i]*b.c[j];
        return r;
    }
    Pol pot(Pol a, int k, const Pol& g) const {
        Pol r = pol({1});
        for (; k; k >>= 1) {
            if (k & 1) r = resto(convolucao(r, a), g);
            a = resto(convolucao(a, a), g);
        }
        return r;
    }
    Pol deslocar(Pol f, int i, I v) const {
        f.c[i] = mod(f.c[i]+v);
        f.grau = std::max(f.grau, i);
        while (f.grau >= 0 && !f.c[f.grau]) --f.grau;
        return f;
    }
};

struct Linha {
    int p, n, t, y;
    I a = 0, b = 0, beta = 0;
    int r3 = 0, r5 = 0, v3 = 0, v5 = 0, C = 0;
};

std::vector<Linha> candidatos() {
    // Nos quatro núcleos da etapa 5 o Frobenius π=A+Bω age por -1 em E[3].
    // Logo π ≡ -1 mod 3 em Z[ω], B é múltiplo de 3 e t=2A-B ≡ 1 mod 3.
    // A norma p dá 4p=t²+27y² com y=|B|/3. A ordem ímpar exige t,y ímpares.
    // Reciprocamente a norma e a classe mod 3 fixam π até conjugação,
    // pois as seis unidades são distintas mod 3. Basta x=|t| e y positivos.
    // Se 4p=t²+27y², então |t| <= 2 sqrt(p). O crivo cobre p e n=p+1-t.
    int margem = 1;
    while (margem*margem < 4*limite) ++margem;
    const int teto = limite+1+margem;
    std::vector<bool> primo(teto+1, true);
    primo[0] = primo[1] = false;
    for (int i = 2; i*i <= teto; ++i)
        if (primo[i]) for (int j = i*i; j <= teto; j += i) primo[j] = false;
    std::vector<Linha> v;
    for (int y = 1; 27*y*y <= 4*limite; y += 2) {
        for (int x = 1; x*x+27*y*y <= 4*limite; x += 2) {
            if (x % 3 == 0) continue;
            const int p = (x*x+27*y*y)/4;
            if (p < 7 || !primo[p]) continue;
            const int t = x % 3 == 1 ? x : -x;
            const int n = p+1-t;
            if (n <= 3 || n == p || !primo[n]) continue;
            exigir(p % 3 == 1 && (p+n) % 9 == 5, "congruências");
            v.push_back({p, n, t, y});
        }
    }
    std::sort(v.begin(), v.end(), [](const Linha& u, const Linha& w){return u.p < w.p;});
    for (std::size_t i = 1; i < v.size(); ++i)
        exigir(v[i-1].p < v[i].p, "campo repetido");
    return v;
}

void classificar(Linha& l) {
    const Corpo f{l.p};
    const I p = l.p;
    // a com símbolo quadrático oposto ao de -1 torna b=-a³/4 não quadrado.
    l.a = 1;
    while (l.a < p && f.pot(-l.a, (p-1)/2) != p-1) ++l.a;
    exigir(l.a < p, "falta a");
    l.b = f.mod(-f.cubo(l.a)*f.pot(4, p-2));
    l.beta = f.pot(l.b, (p-1)/3);
    exigir(l.beta != 1 && f.cubo(l.beta) == 1, "b cúbico");
    exigir(f.pot(l.b, (p-1)/2) == p-1 && f.mod(f.cubo(l.a)+4*l.b) == 0,
           "classe do coeficiente");
    // Em z=x/(a beta) as duas equações têm coeficientes inteiros.
    // r reúne as raízes racionais distintas. v seleciona χ(1-4z³)=-1.
    const Pol P3 = f.pol({1,2,4,2});
    const Pol P5 = f.pol({3,7,11,3,2,1});
    Pol H = f.convolucao(P3, P5);
    f.monico(H);
    const Pol r = f.mdc(H, f.deslocar(f.pot(f.pol({0,1}), l.p, H), 1, -1));
    const Pol v = f.mdc(r, f.deslocar(f.pot(f.pol({1,0,0,-4}), (l.p-1)/2, H), 0, 1));
    l.r3 = f.mdc(r, P3).grau;
    l.r5 = f.mdc(r, P5).grau;
    l.v3 = f.mdc(v, P3).grau;
    l.v5 = f.mdc(v, P5).grau;
    // A união via produto evita a dupla contagem mesmo em p=19.
    exigir(p == 19 || (r.grau == l.r3+l.r5 && v.grau == l.v3+l.v5), "resultante");
    l.C = 2*v.grau;
    exigir(l.C >= 0 && l.C <= 16 && 3*l.C <= l.n-1, "cota");
}

// Contraprova direta. Um vetor de quadrados conta os pontos da curva inteira.
// Comparamos X(x)^3 e X(beta*x)^3 pelas frações de Vélu, sem usar P3 e P5.
void conferir(const Linha& l) {
    const Corpo f{l.p};
    const I p = l.p, a = l.a, b = l.b;
    std::vector<unsigned char> quadrados(p);
    quadrados[0] = 1;
    // Dois representantes distintos de 1 a (p-1)/2 têm quadrados distintos.
    #pragma omp parallel for if(p >= 1000000) schedule(static)
    for (I i = 1; i <= (p-1)/2; ++i) quadrados[i*i % p] = 2;
    const I h = 6*a*a % p, k = 4*(f.cubo(a)+b) % p;
    auto fracao = [&](I x) {
        const I t = f.mod(x-a), d = t*t % p;
        return std::pair{(x*d+h*t+k)%p,d};
    };
    int n = 1, C = 0, polos = 0;
    #pragma omp parallel for if(p >= 1000000) schedule(static) reduction(+:n,C,polos)
    for (I x = 0; x < p; ++x) {
        const int m = quadrados[(f.cubo(x)+b)%p];
        if (!m) continue;
        n += m;
        const auto [u,d] = fracao(x);
        const auto [v,e] = fracao(l.beta*x%p);
        if (!d || !e) ++polos;
        if (f.cubo(u*e%p) == f.cubo(v*d%p)) C += m;
    }
    exigir(!polos, "polo racional");
    exigir(n == l.n && C == l.C, "contagem direta");
}

void imprimir(const Linha& l) {
    std::cout << l.p << ',' << l.n << ',' << l.t << ',' << l.y << ',' << l.a << ','
              << l.b << ',' << l.beta << ',' << l.r3 << ',' << l.r5 << ',' << l.v3 << ',' << l.v5;
}
} // namespace

int main(int argc, char** argv) {
    const bool todas = argc == 2 && std::string(argv[1]) == "--todas";
    if (argc != 1 && !todas) return 2;
    auto linhas = candidatos();
    std::vector<std::string> erros(linhas.size());
    #pragma omp parallel for schedule(dynamic, 32)
    for (std::size_t j = 0; j < linhas.size(); ++j) {
        try { classificar(linhas[j]); }
        catch (const std::exception& e) { erros[j] = e.what(); }
    }
    std::array<int,9> cont{};
    std::array<const Linha*,9> min{};
    for (std::size_t j = 0; j < linhas.size(); ++j) {
        if (!erros[j].empty()) throw std::logic_error(std::to_string(linhas[j].p)+": "+erros[j]);
        const auto& l = linhas[j];
        ++cont[l.C/2];
        if (!min[l.C/2]) min[l.C/2] = &l;
    }
    // Verificação exaustiva no menor campo de cada classe e em todo C=16.
    for (const auto& l : linhas)
        if (l.C == 16 || min[l.C/2] == &l) conferir(l);
    std::cout << (todas ? "C," : "C,campos,") << "p,n,traco,y,a,b,beta,r3,r5,v3,v5\n";
    if (todas) {
        for (const auto& l : linhas) {
            std::cout << l.C << ',';
            imprimir(l);
            std::cout << '\n';
        }
    } else {
        for (int i = 0; i <= 8; ++i) {
            std::cout << 2*i << ',' << cont[i] << ',';
            if (min[i]) imprimir(*min[i]);
            else std::cout << ",,,,,,,,,,";
            std::cout << '\n';
        }
    }
}
