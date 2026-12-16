// Censo geométrico de isogenias de grau 3 sobre corpos primos até 1000.
// O programa não aceita parâmetros. Cada linha descreve um núcleo racional,
// mesmo quando seus dois pontos não triviais só existem na extensão quadrática.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr int limite = 1000;
using Inteiro = std::int64_t;

void exigir(bool condicao, const char* mensagem) {
    if (!condicao) throw std::logic_error(mensagem);
}

bool primo(int n) {
    if (n < 2) return false;
    for (int i = 2; i * i <= n; ++i) {
        if (n % i == 0) return false;
    }
    return true;
}

struct Ponto {
    int x, y;
    bool operator==(const Ponto&) const = default;
};
constexpr Ponto O{-1, -1};

struct Corpo {
    int p;
    std::vector<int> inversos, raiz;

    int mod(Inteiro x) const {
        const int r = static_cast<int>(x % p);
        return r < 0 ? r + p : r;
    }
    int cubo(int x) const { return mod(Inteiro{x} * x * x); }
    int potencia(int x, int n) const {
        int r = 1;
        for (; n; n >>= 1) {
            if (n & 1) r = mod(r * x);
            x = mod(x * x);
        }
        return r;
    }
    explicit Corpo(int primo) : p(primo), inversos(p), raiz(p, -1) {
        for (int y = 0; y < p; ++y) {
            raiz[mod(y * y)] = y;
            if (y) inversos[y] = potencia(y, p - 2);
        }
    }
    int inv(int x) const {
        const int r = mod(x);
        exigir(r != 0, "denominador nulo");
        return inversos[r];
    }
    Ponto oposto(Ponto P) const {
        return P == O ? O : Ponto{P.x, mod(-P.y)};
    }
};

struct Curva {
    const Corpo& f;
    int A, B;

    int rhs(int x) const { return f.mod(f.cubo(x) + A * x + B); }
    int j() const {
        const int v = 4 * f.cubo(A);
        return f.mod(Inteiro{1728} * v * f.inv(v + 27 * B * B));
    }
    std::vector<Ponto> listar() const {
        std::vector<Ponto> pontos{O};
        for (int x = 0; x < f.p; ++x) {
            const int y = f.raiz[rhs(x)];
            if (y < 0) continue;
            pontos.push_back({x, y});
            if (y != 0) pontos.push_back({x, f.p - y});
        }
        return pontos;
    }
    Ponto somar(Ponto P, Ponto Q) const {
        if (P == O) return Q;
        if (Q == O) return P;
        if (P.x == Q.x && f.mod(P.y + Q.y) == 0) return O;
        const int m = P.x == Q.x
            ? f.mod((3LL * P.x * P.x + A) * f.inv(2 * P.y))
            : f.mod((P.y - Q.y) * f.inv(P.x - Q.x));
        const int x = f.mod(m * m - P.x - Q.x);
        return {x, f.mod(m * (P.x - x) - P.y)};
    }
};

struct Velu {
    const Corpo& f;
    int a, d, t, u;
    Curva alvo;

    Velu(const Curva& e, int raiz)
        : f(e.f), a(raiz), d(e.rhs(a)), t(f.mod(6 * a * a)), u(f.mod(4 * d)),
          alvo{f, f.mod(-5 * t), f.mod(e.B - 7 * (u + a * t))} {
        // O ponto Q=(a,s), s²=d, não é racional pois 3 não divide #E.
        exigir(f.raiz[d] < 0, "gerador racional inesperado");
        // A tangente em Q retorna a x=a, de modo que 2Q=-Q.
        exigir(f.mod(9LL * a * a * a * a - 12 * a * d) == 0, "núcleo inválido");
    }

    // Fórmulas normalizadas para o par ±Q e denominadores em F_p.
    Ponto aplicar(Ponto P) const {
        if (P == O) return O;
        const int i = f.inv(P.x - a), i2 = f.mod(i * i), i3 = f.mod(i2 * i);
        const int x = f.mod(P.x + t * i + u * i2);
        const int y = f.mod(P.y * f.mod(1 - t * i2 - 2 * u * i3));
        return {x, y};
    }

    // Conferência pela definição de Vélu. A inclinação de P até Q é
    // m0 + m1*s. A soma com o conjugado elimina s na expansão de P+Q.
    Ponto por_conjugados(Ponto P) const {
        if (P == O) return O;
        const int m1 = f.inv(a - P.x);
        const int m0 = f.mod(-P.y * m1);
        const int x0 = f.mod(m0 * m0 + Inteiro{d} * m1 * m1 - P.x - a);
        const int x1 = f.mod(2 * m0 * m1);
        const int y0 = f.mod(m0 * (P.x - x0) - Inteiro{d} * m1 * x1 - P.y);
        return {f.mod(P.x + 2 * (x0 - a)), f.mod(P.y + 2 * y0)};
    }
};

struct Linha {
    int p, b, n, a, A, B, j, afins, iguais, distintos;
};

Linha testar(const Curva& e, const std::vector<Ponto>& origem, int beta, int a) {
    const Corpo& f = e.f;
    const Velu v(e, a);
    const int n = static_cast<int>(origem.size());
    const int j = v.alvo.j();
    exigir(j == (a == 0 ? 0 : f.mod(-12288000)), "j do alvo");
    std::vector<Ponto> imagens;
    int iguais = 0;
    for (Ponto P : origem) {
        const Ponto I = v.aplicar(P);
        imagens.push_back(I);
        exigir(I == v.por_conjugados(P), "soma de conjugados");
        exigir(v.aplicar(f.oposto(P)) == f.oposto(I), "sinal");
        exigir(v.aplicar(e.somar(P, P)) == v.alvo.somar(I, I), "duplicação");
        if (P == O) continue;
        exigir(f.mod(I.y * I.y) == v.alvo.rhs(I.x), "imagem fora do alvo");
        const Ponto R{f.mod(beta * P.x), P.y};
        const Ponto J = v.aplicar(R);
        const bool coincide = f.cubo(I.x) == f.cubo(J.x);
        if (coincide) ++iguais;
        if (a == 0) {
            exigir(J == Ponto{f.mod(beta * I.x), I.y}, "rotação em j=0");
        } else {
            // Para s=(x/a)³, a soma das três abscissas é 9a(4s-1)/(s-1)².
            // Verificamos a identidade sem divisão e as três comparações
            // de cubos separadamente. Cada P é o início de uma tripla ordenada.
            const Ponto K = v.aplicar({f.mod(beta * R.x), P.y});
            const int s = f.cubo(f.mod(P.x * f.inv(a)));
            const int soma = f.mod(I.x + J.x + K.x);
            exigir(s != 1 && soma != 0, "tripla degenerada");
            exigir(f.mod(Inteiro{soma} * (s-1) * (s-1) - 9LL * a * (4*s-1)) == 0,
                   "soma das três abscissas");
            const int contagem = static_cast<int>(coincide)
                               + (f.cubo(J.x) == f.cubo(K.x))
                               + (f.cubo(K.x) == f.cubo(I.x));
            exigir(contagem <= 1, "três cubos iguais");
        }
    }
    // A lei de grupo é verificada para todos os pares ordenados, inclusive O.
    for (std::size_t i = 0; i < origem.size(); ++i) {
        for (std::size_t k = 0; k < origem.size(); ++k) {
            exigir(v.aplicar(e.somar(origem[i], origem[k]))
                       == v.alvo.somar(imagens[i], imagens[k]), "adição");
        }
    }
    auto alvo = v.alvo.listar();
    const auto antes = [](Ponto P, Ponto Q) {
        return P.x == Q.x ? P.y < Q.y : P.x < Q.x;
    };
    std::sort(imagens.begin(), imagens.end(), antes);
    std::sort(alvo.begin(), alvo.end(), antes);
    exigir(imagens == alvo, "bijeção sobre os pontos racionais");
    return {f.p, e.B, n, a, v.alvo.A, v.alvo.B, j, n-1, iguais, n-1-iguais};
}

std::vector<Linha> examinar(int p) {
    const Corpo f(p);
    int beta = 2;
    while (beta < p && f.cubo(beta) != 1) ++beta;
    exigir(beta < p, "falta uma raiz cúbica");
    std::vector<bool> vista(p);
    std::vector<Linha> linhas;
    int classes = 0;
    for (int b = 1; b < p; ++b) {
        const int classe = f.potencia(b, (p - 1) / 6);
        if (vista[classe]) continue;
        vista[classe] = true;
        ++classes;
        const Curva e{f, 0, b};
        const auto pontos = e.listar();
        const int n = static_cast<int>(pontos.size());
        if (n <= 3 || n == p || !primo(n)) continue;
        // Cada raiz racional da divisão por 3 determina um par {Q,-Q}.
        for (int a = 0; a < p; ++a) {
            if (a == 0 || f.mod(f.cubo(a) + 4 * b) == 0)
                linhas.push_back(testar(e, pontos, beta, a));
        }
    }
    exigir(classes == 6, "classes sêxticas incompletas");
    return linhas;
}
}  // namespace

int main() {
    std::array<std::vector<Linha>, limite+1> dados;
    std::array<std::string, limite+1> erros;
    #pragma omp parallel for schedule(dynamic, 1)
    for (int p = 7; p <= limite; p += 6) {
        if (!primo(p)) continue;
        try {
            dados[p] = examinar(p);
        } catch (const std::exception& e) {
            erros[p] = e.what();
        }
    }
    for (int p = 7; p <= limite; ++p) {
        if (!erros[p].empty()) {
            std::cerr << "p=" << p << " " << erros[p] << '\n';
            return 1;
        }
    }
    std::cout << "p,b,n,a,A,B,j,afins,iguais,distintos\n";
    for (const auto& campo : dados) {
        for (const auto& r : campo) {
            std::cout << r.p << ',' << r.b << ',' << r.n << ',' << r.a << ','
                      << r.A << ',' << r.B << ',' << r.j << ',' << r.afins << ','
                      << r.iguais << ',' << r.distintos << '\n';
        }
    }
    return std::cout ? 0 : 1;
}
