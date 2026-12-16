// Frequência exata de queda da ordem projetada, com x1 e x3 fixas.
// Entrada certificada por curvas.py. Ver frequencia.md para a derivação.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using I = std::int64_t;
thread_local I p;  // Cada thread processa um trio por vez, p < 2^30.

void exigir(bool ok, const char* motivo) {
    if (!ok) throw std::runtime_error(motivo);
}
I mod(I a) { return (a %= p) < 0 ? a + p : a; }
I quad(I x) { return mod(x*x); }
I cubo(I x) { return mod(quad(x)*x); }
I inverso(I a) {
    exigir(mod(a) != 0, "divisão por zero");
    I r = 1;
    for (I k = p-2; k; k >>= 1, a = quad(a))
        if (k & 1) r = mod(r*a);
    return r;
}

// Polinômios em r com coeficiente constante na posição zero.
struct Pol {
    std::vector<I> c;
    Pol(I x = 0) { if (mod(x)) c.push_back(mod(x)); }
    int grau() const { return static_cast<int>(c.size())-1; }
    void limpar() { while (!c.empty() && !c.back()) c.pop_back(); }
};
Pol operator+(Pol a, const Pol& b) {
    a.c.resize(std::max(a.c.size(), b.c.size()));
    for (int i=0; i<=b.grau(); ++i) a.c[i] = mod(a.c[i]+b.c[i]);
    a.limpar();
    return a;
}
Pol operator*(const Pol& a, const Pol& b) {
    if (a.c.empty() || b.c.empty()) return {};
    Pol f;
    f.c.resize(a.grau()+b.grau()+1);
    for (int i=0; i<=a.grau(); ++i)
        for (int j=0; j<=b.grau(); ++j)
            f.c[i+j] = mod(f.c[i+j]+a.c[i]*b.c[j]);
    f.limpar();
    return f;
}
Pol operator-(const Pol& a, const Pol& b) { return a+(-1)*b; }
Pol resto(Pol a, const Pol& b) {
    exigir(!b.c.empty(), "divisor nulo");
    if (a.grau() < b.grau()) return a;
    const I inv = inverso(b.c.back());
    while (a.grau() >= b.grau()) {
        const I t = mod(a.c.back()*inv);
        const int d = a.grau()-b.grau();
        for (int j=0; j<=b.grau(); ++j) a.c[d+j] = mod(a.c[d+j]-t*b.c[j]);
        a.limpar();
    }
    return a;
}
Pol mdc(Pol a, Pol b) {
    while (!b.c.empty()) {
        a = resto(std::move(a), b);
        std::swap(a, b);
    }
    return a;
}
Pol potencia(Pol a, I k, const Pol& f) {
    Pol res(1);
    a = resto(std::move(a), f);
    for (; k; k >>= 1, a = resto(a*a, f))
        if (k & 1) res = resto(res*a, f);
    return res;
}

struct Trio { I bits, primo, n, id, a, y, b, v, c, w; };
struct Conta {
    I total = 0, fora = 0, uw3 = 0, uw4 = 0;
    Conta& operator+=(const Conta& b) {
        total += b.total;
        fora += b.fora;
        uw3 += b.uw3;
        uw4 += b.uw4;
        return *this;
    }
    bool operator==(const Conta&) const = default;
    I validas() const { return total-fora; }
};

Conta censo(const Trio& t) {
    const I d = mod(5*inverso(4));
    Pol r;
    r.c = {0, 1};
    const Pol x = r+t.a, rhs = x*x*x+7, q = r+d, A = 2*r+mod(d*t.a);
    const Pol J = r*A, T = A*A*A+d*q*q+quad(d)*q*6;
    const Pol E = J*J+4*T*q;
    const Pol psi = 3*A*E-9*A*A*A*A*q-3*r*J*A*A+r*r*T;
    const Pol eta = (4*inverso(9)-2)*r+mod(d*(t.c-t.a));
    const Pol Z = r*q*(x-t.c)*eta*E*psi;
    exigir(Z.grau() >= 1 && Z.grau() <= 13, "polinômio de exclusão degenerado");

    // Fatores lineares distintos cujas raízes dão abscissas na curva.
    auto raizes = [&](const Pol& f) {
        Pol g = mdc(f, potencia(r, p, f)-r);
        return mdc(g, potencia(rhs, (p-1)/2, f)-1);
    };
    auto elegiveis = [&](const Pol& f) {
        const Pol g = raizes(f);
        return g.grau()-mdc(g, Z).grau();
    };
    auto pares = [&](I y) {
        const Pol u = 2*y*q*q+J, v = 2*T-J*y*q;
        const Pol G = u*u*q*q*rhs-v*v;
        exigir(G.grau() >= 1 && G.grau() <= 9 && !G.c.front(), "G inválido");
        return elegiveis(G);
    };
    const int simples = elegiveis(rhs-quad(t.y));
    const int positivos = pares(t.y), negativos = pares(-t.y);
    exigir(simples <= 2 && positivos <= 8 && negativos <= 8, "cota de raízes");
    return {(t.n-1)/2, raizes(Z).grau(), 4*simples, 2*(positivos+negativos)};
}

// Controle independente da eliminação polinomial. Testa diretamente
// z1*z2=E nas quatro escolhas de y1,y2. Cada uma admite dois sinais de y3.
Conta avaliar(const Trio& t, I x, I y, I xi2, I xi3) {
    const I den = mod(xi2-2-(x-t.a));
    if (x == t.a || x == t.c || !den) return {1,1};
    const I h = mod((xi2-2)*inverso(den));
    const I a1 = mod(1-h), X = mod(2*a1+t.a*h);
    const I eta = mod(xi3*a1+t.c*h-X);
    const I L = mod(a1*X), N = mod(cubo(X)+h+6*quad(h));
    const I E = mod(quad(L)+4*N), F = mod(3*quad(X));
    const I psi = mod(3*X*E-quad(F)-mod(a1*L)*F+quad(a1)*N);
    if (!eta || !E || !psi) return {1,1};
    Conta res{1};
    for (I y1 : {t.y, p-t.y})
        for (I y2 : {y, p-y}) {
            res.uw3 += 2*(y1 == y2);
            res.uw4 += 2*(mod(mod(2*y1+L)*mod(2*y2+L)) == E);
        }
    return res;
}
struct Resultado { Conta amplo, painel, direto; std::string erro; };
Resultado ensaio(const Trio& t) {
    p = t.primo;
    exigir(p > 13 && p < (I(1)<<30) && p%12 == 7, "primo fora da bateria");
    exigir(t.n > 27 && t.n < (I(1)<<30) && t.n%2, "ordem fora da bateria");
    auto ponto = [](I x, I y) {
        return x > 0 && x < p && y > 0 && y < p && quad(y) == mod(cubo(x)+7);
    };
    exigir(ponto(t.a,t.y) && ponto(t.b,t.v) && ponto(t.c,t.w) && t.a != t.c,
           "pontos inválidos");
    const I xi2 = mod(3*inverso(4)), xi3 = mod(4*inverso(9));
    Resultado res;
    res.amplo = censo(t);
    res.painel = avaliar(t, t.b, t.v, xi2, xi3);
    exigir(!res.painel.fora, "trio original excepcional");
    if (p < (1<<18)) {
        std::vector<int> raiz(p);
        for (I y=1; y<=(p-1)/2; ++y) raiz[quad(y)] = static_cast<int>(y);
        for (I x=0; x<p; ++x) {
            const I y = raiz[mod(cubo(x)+7)];
            if (y) res.direto += avaliar(t, x, y, xi2, xi3);
        }
        exigir(res.direto == res.amplo, "divergência entre enumeração e MDC");
    }
    return res;
}
std::vector<Trio> entrada(const char* nome) {
    std::ifstream in(nome);
    std::string linha;
    exigir(std::getline(in, linha) && linha == "bits,p,n,trio,x1,y1,x2,y2,x3,y3",
           "arquivo ausente ou cabeçalho inválido");
    std::vector<Trio> trios;
    while (std::getline(in, linha)) {
        std::replace(linha.begin(), linha.end(), ',', ' ');
        std::istringstream s(linha);
        Trio t{};
        std::string extra;
        exigir((s>>t.bits>>t.primo>>t.n>>t.id>>t.a>>t.y>>t.b>>t.v>>t.c>>t.w)
               && !(s>>extra), "registro inválido");
        if (!trios.empty()) {
            const Trio& u = trios.back();
            exigir(t.primo > u.primo || (t.primo == u.primo && t.bits == u.bits
                   && t.n == u.n && t.id > u.id), "ordem dos registros");
        }
        trios.push_back(t);
    }
    exigir(!trios.empty(), "sem trios");
    return trios;
}
} // namespace

int main(int argc, char** argv) try {
    exigir(argc == 2, "uso: frequencia curvas.csv");
    const auto trios = entrada(argv[1]);
    std::vector<Resultado> dados(trios.size());
    #pragma omp parallel for schedule(dynamic,1)
    for (std::size_t i=0; i<trios.size(); ++i) {
        try { dados[i] = ensaio(trios[i]); }
        catch (const std::exception& e) { dados[i].erro = e.what(); }
    }
    for (const auto& r : dados)
        if (!r.erro.empty()) throw std::runtime_error(r.erro);
    std::cout << "bits,p,n,trios,x2_totais,excluidas,x2_validas,orientacoes,"
                 "perdas_UW3,perdas_UW4,painel_orientacoes,painel_UW3,painel_UW4,"
                 "x2_enumeradas\n";
    for (std::size_t i=0; i<trios.size();) {
        const Trio& t = trios[i];
        Conta a, b, d;
        while (i<trios.size() && trios[i].primo == t.primo) {
            a += dados[i].amplo;
            b += dados[i].painel;
            d += dados[i].direto;
            ++i;
        }
        std::cout << t.bits << ',' << t.primo << ',' << t.n << ',' << b.total
                  << ',' << a.total << ',' << a.fora << ',' << a.validas()
                  << ',' << 8*a.validas() << ',' << a.uw3 << ',' << a.uw4
                  << ',' << 8*b.validas() << ',' << b.uw3 << ',' << b.uw4
                  << ',' << d.total << '\n';
    }
    return 0;
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
