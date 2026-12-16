// Quatro certificados fixos, independentes do crivo por traços e do MDC.
// A ordem vem de um coeficiente binomial e do intervalo de Hasse.
// A abscissa vem das duas secantes de Vélu, com cancelamento da ordenada do núcleo.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

namespace {
using I = std::int64_t;
struct Caso {
    I p, n, a, b, beta;
    std::array<I, 8> z;
};
constexpr Caso casos[]{
    {63707587, 63720169, 1, 47780690, 28681327,
        {36896653,44640613,45877906,16388484,26002988,29280202,57794460,61656625}},
    {67133623, 67123261, 1, 50350217, 7080677,
        {20857133,56520860,56889251,13151351,19771523,24708325,30688911,45947134}},
    {69103747, 69118033, 1, 51827810, 24371346,
        {25902548,46536157,65768787,11772663,14259276,19128686,39735902,53310965}},
    {463294903, 463325689, 248863869, 7, 167258714,
        {29778818,192679285,240836798,76316912,78094069,171046168,184026731,417105924}}
};

void exigir(bool cond, const char* msg) {
    if (!cond) throw std::logic_error(msg);
}

bool primo(I n) {
    for (I i = 2; i*i <= n; ++i) if (n%i == 0) return false;
    return n > 1;
}

I potencia(I r, I k, I p) {
    I v = 1;
    for (r %= p; k; k /= 2) {
        if (k%2) v = v*r%p;
        r = r*r%p;
    }
    return v;
}

// p=6s+1. Na soma de (x³+b)^(3s), só o termo em x^(6s) sobrevive módulo p.
I ordem(I p, I b) {
    const I s = (p-1)/6;
    I num = 1, den = 1;
    #pragma omp parallel
    {
        I u = 1, v = 1;
        #pragma omp for schedule(static)
        for (I i = 1; i <= s; ++i) {
            u = u*(2*s+i)%p;
            v = v*i%p;
        }
        #pragma omp critical
        {
            num = num*u%p;
            den = den*v%p;
        }
    }
    const I r = num*potencia(den,p-2,p)%p * potencia(b,s,p)%p;
    const I t = r > p/2 ? r-p : r;
    exigir(p > 16 && t*t <= 4*p, "intervalo de Hasse");
    return p+1-t;
}

void verificar(const Caso& caso) {
    const auto& [p,n,a0,b,beta,z] = caso;
    exigir(p < 500'000'000 && p%12 == 7 && primo(p), "campo");
    exigir(b > 0 && b < p && n > 3 && n != p && primo(n) && ordem(p,b) == n, "ordem");
    exigir(beta > 1 && beta < p && potencia(beta,3,p) == 1, "rotacao");
    exigir(a0 > 0 && a0 < p && (potencia(a0,3,p)+4*b)%p == 0, "nucleo");
    const I v2 = (potencia(a0,3,p)+b)%p;
    exigir(potencia(v2,(p-1)/2,p) == p-1, "ordenada do nucleo");
    std::cout << "p=" << p << " n=" << n << " a=" << a0 << " b=" << b << " beta=" << beta << '\n';
    std::cout << "z,x,y,X,X_rot\n";
    I a = a0;
    for (int k = 0; k < 3; ++k, a = a*beta%p) {
        auto imagem = [=](I x, I y2) {
            // X(P) = x(P) + x(P+Q) + x(P-Q) - 2a, Q=(a,v).
            const I h = (x+p-a)%p;
            exigir(h != 0, "polo");
            const I inv = potencia(h*h%p,p-2,p);
            return (2*(y2+v2)%p*inv%p + 5*p - x - 4*a) % p;
        };
        for (I r : {beta, beta*beta%p}) {
            std::array<I,8> xs{};
            for (std::size_t i = 0; i < z.size(); ++i) {
                const I x = a*r%p*z[i]%p;
                xs[i] = x;
                const I y2 = (potencia(x,3,p)+b)%p;
                const I raiz = potencia(y2,(p+1)/4,p);
                exigir(raiz != 0 && raiz*raiz%p == y2, "ordenadas");
                const I u = imagem(x,y2), w = imagem(x*r%p,y2);
                exigir(u != w && potencia(u,3,p) == potencia(w,3,p), "cubos");
                exigir(w == u*potencia(r,i < 3 ? 1 : 2,p)%p, "ramo");
                if (!k && r == beta)
                    std::cout << z[i] << ',' << x << ',' << std::min(raiz,p-raiz)
                              << ',' << u << ',' << w << '\n';
            }
            std::sort(xs.begin(),xs.end());
            exigir(std::adjacent_find(xs.begin(),xs.end()) == xs.end(), "abscissas repetidas");
        }
    }
    std::cout << "3 nucleos x 2 rotacoes x 8 abscissas x 2 sinais OK\n";
}
} // namespace

int main() {
    for (const auto& c : casos) verificar(c);
}
