// Auditoria geométrica fechada. Apenas modelos sintéticos menores que 2^30.
// Não recebe pontos, chaves, campos nem listas de candidatos.
#include <algorithm>
#include <array>
#include <cstdint>
#include <exception>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
#include <omp.h>

namespace {
using Z = std::int64_t;
constexpr Z minimo = Z{1} << 20, reserva = Z{1} << 26, limite = Z{1} << 30;
static_assert(4 * limite * limite == (Z{1} << 62));

void exigir(bool ok, const char* s) {
    if (!ok) throw std::logic_error(s);
}

std::vector<int> crivo() {
    std::vector<int> primos;
    std::array<bool, 32769> composto{};
    for (int i=2; i<=32768; ++i) {
        if (composto[i]) continue;
        primos.push_back(i);
        for (int j=i*i; j<=32768; j+=i) composto[j] = true;
    }
    return primos;
}

bool primo(Z x, const std::vector<int>& primos) {
    if (x < 2) return false;
    for (int q : primos) {
        if (Z(q)*q > x) break;
        if (x%q == 0) return false;
    }
    return true;
}

Z pot(Z a, Z e, Z m) {
    Z r = 1;
    for (a %= m; e; e/=2, a=a*a%m)
        if (e%2) r = r*a%m;
    return r;
}

struct Ponto {
    Z x = -1, y = 0;
    bool operator==(const Ponto&) const = default;
};

struct Curva {
    Z p;
    Z mod(Z a) const { return ((a%p)+p)%p; }
    Ponto primeiro() const {
        // Todos os primos desta bateria satisfazem p = 3 mod 4.
        for (Z x=0; x<p; ++x) {
            const Z y2 = (x*x%p*x+7)%p, y = pot(y2,(p+1)/4,p);
            if (y*y%p == y2) return {x,y};
        }
        throw std::logic_error("nenhum ponto");
    }
    Ponto somar(Ponto a, Ponto b) const {
        if (a.x < 0) return b;
        if (b.x < 0) return a;
        Z num, den;
        if (a.x == b.x) {
            if (a.y != b.y || a.y == 0) return {};
            num = 3*a.x*a.x%p;
            den = 2*a.y%p;
        } else {
            num = mod(a.y-b.y);
            den = mod(a.x-b.x);
        }
        const Z m = num*pot(den,p-2,p)%p;
        const Z x = mod(m*m-a.x-b.x);
        return {x,mod(m*(a.x-x)-a.y)};
    }
    Ponto vezes(Z k, Ponto a) const {
        Ponto q;
        for (; k > 0; k/=2) {
            if (k%2) q = somar(q,a);
            if (k > 1) a = somar(a,a);
        }
        return q;
    }
};

// Em coordenadas homogêneas basta a abscissa para distinguir as três
// rotações. Não se reduz a quantidade de iterações pela ordem do grupo.
void abscissa_repetida(Z p, Z x, Z passos, Z alvo) {
    Z X=x, Zc=1;
    for (Z i=0; i<passos; ++i) {
        const Z u=X*X%p*X%p, v=Zc*Zc%p*Zc%p;
        const Z num=(u-56*v%p+p)%p, den=4*(u+7*v)%p;
        X=X*num%p;
        Zc=Zc*den%p;
    }
    exigir(Zc != 0 && X == alvo*Zc%p, "duplicações projetivas");
}

struct Registro {
    Z p,n, r, x,y;
    int acao;
    Z passos;
};

struct Linha {
    std::array<int,2> candidatos{}, primos{};
    std::vector<Registro> registros;
    std::exception_ptr erro;
};

void examinar(Z t, const std::vector<int>& div, Linha& linha) {
    for (Z b=1; t*t+3*b*b < 4*limite; b+=2) {
        const Z p=(t*t+3*b*b)/4, n=p+1-t;
        if (p<minimo || (n-1)%192) continue;
        const Z r=(n-1)/192;
        if (std::gcd(r,Z(6)) != 1) continue;
        const int faixa = p >= reserva;
        ++linha.candidatos[faixa];
        if (!primo(n,div) || !primo(p,div)) continue;
        ++linha.primos[faixa];
        exigir(p%24==7 && n<p && n%24==1 && 2*n>p+1 && (2*n-p-1)*(2*n-p-1)>4*p,
               "hipóteses de Hasse");
        const Curva e{p};
        const Ponto a=e.primeiro();
        // n primo, a != O. Se [n]a = O, Hasse garante que n é a ordem inteira.
        if (!(e.vezes(n,a) == Ponto{})) continue;
        exigir(a.x>0 && a.y>0, "estabilizador inesperado");
        const Z gamma = pot(7,(p-1)/3,p);
        exigir(gamma != 1 && pot(gamma,3,p)==1, "rotação degenerada");
        const Ponto direta{gamma*a.x%p,a.y}, inversa{gamma*gamma%p*a.x%p,a.y};
        const Z w = pot(2,(n-1)/3,n);
        const Ponto alvo = e.vezes(w,a);
        const int acao = alvo==a ? 0 : alvo==direta ? 1 : alvo==inversa ? -1 : 9;
        exigir(acao != 9, "fora das três rotações");
        // Se 2^(3r)=1, os expoentes r e 64r dão o mesmo resíduo.
        const Z passos = (pot(2,3*r,n)==1 && w!=1) ? r : 0;
        if (passos) abscissa_repetida(p, a.x, passos, alvo.x);
        linha.registros.push_back({p,n,r,a.x,a.y,acao,passos});
    }
}
}  // namespace

int main() try {
    const auto div = crivo();
    std::vector<Z> tracos;
    for (Z t=7; t*t<4*limite; t+=24) tracos.push_back(t);
    const int total = static_cast<int>(tracos.size());
    std::vector<Linha> linhas(total);
    #pragma omp parallel for default(none) shared(tracos, total, linhas, div) schedule(dynamic,1)
    for (int i=0; i<total; ++i) {
        try { examinar(tracos[i],div,linhas[i]); }
        catch (...) { linhas[i].erro=std::current_exception(); }
    }
    std::array<int,2> candidatos{}, primos{};
    std::vector<Registro> todas;
    for (const auto& l : linhas) {
        if (l.erro) std::rethrow_exception(l.erro);
        for (int i=0; i<2; ++i) {
            candidatos[i] += l.candidatos[i];
            primos[i] += l.primos[i];
        }
        todas.insert(todas.end(),l.registros.begin(),l.registros.end());
    }
    std::sort(todas.begin(), todas.end(), [](auto a, auto b){return a.p<b.p;});
    std::cerr << "pares antes da primalidade " << candidatos[0] << ' ' << candidatos[1]
              << ", pares de primos " << primos[0] << ' ' << primos[1] << '\n';
    std::cout << "p,n,r,x,y,acao,duplicacoes_diretas\n";
    Z anterior=0;
    for (const auto& [p,n,r,x,y,acao,passos] : todas) {
        exigir(p>anterior, "campo repetido");
        anterior=p;
        std::cout << p << ',' << n << ',' << r << ',' << x << ',' << y << ',' << acao
                  << ',' << passos << '\n';
    }
} catch (const std::exception& erro) {
    std::cerr << erro.what() << '\n';
    return 1;
}
