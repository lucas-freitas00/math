#pragma once

#include <cstdlib>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace lab {

struct Lado {
    int n, d, orbitas_2, orbitas_3, orbitas_6, cegos, previsao;
};

struct Linha {
    int p, t, beta, a, b;
    Lado base, torcao;
};

inline bool primo(int n) {
    if (n < 2 || n % 2 == 0) return n == 2;
    for (int d = 3; d <= n / d; d += 2)
        if (n % d == 0) return false;
    return true;
}

inline int potencia(int x, int e, int p) {
    int r = 1;
    for (; e > 0; e /= 2, x = x * x % p)
        if (e % 2) r = r * x % p;
    return r;
}

// A torção por um não quadrado w troca c por c w³. Em p = 1 mod 12,
// trocar apenas o sinal preservaria a própria classe de isomorfismo.
inline int constante_torcao(int p, int c) {
    if (p % 4 == 3) return p - c;
    int w = 2;
    while (w < p && potencia(w, (p - 1) / 2, p) != p - 1) ++w;
    if (w == p) throw std::logic_error("não quadrado ausente");
    return c * potencia(w, 3, p) % p;
}

inline Linha calcular(int p, int c = 7) {
    if (p < 131 || p > 8191 || p % 3 != 1 || !primo(p) || c < 1 || c >= p)
        throw std::invalid_argument("campo fora da bateria: p=" + std::to_string(p));
    const int ct = constante_torcao(p, c);
    const auto exigir = [p](bool ok, const char* teste) {
        if (!ok) throw std::logic_error("p=" + std::to_string(p) + ": " + teste);
    };

    // Tabelas locais ao campo. Cada quadrado tem uma única raiz em [0, (p-1)/2].
    const int m = (p - 1) / 2;
    std::vector<int> raiz(p, -1), inverso(p);
    for (int y = 0; y <= m; ++y) raiz[y * y % p] = y;
    inverso[1] = 1;
    for (int i = 2; i < p; ++i)
        inverso[i] = p - (p / i) * inverso[p % i] % p;

    // Coeficiente de x^(p-1) em (x³ + c)^m, sem contar pontos.
    int t = 1;
    for (int i = 1; i <= (p - 1) / 6; ++i)
        t = t * (m + 1 - i) % p * inverso[i] % p * c % p;
    if (t > m) t -= p;
    exigir(t != 0 && t * t <= 4 * p, "Hasse e ordinariedade");

    int beta = 2;
    while (beta < p && (beta * beta + beta + 1) % p != 0) ++beta;
    exigir(beta < p, "raiz cúbica da unidade");
    const int beta2 = beta * beta % p;
    const int delta = 4 * p - t * t;
    int b = 0;
    while (3 * b * b < delta) ++b;
    exigir(3 * b * b == delta && (t + b) % 2 == 0, "discriminante");
    const bool positivo = ((t + b) / 2 + b * beta) % p == 0;
    const bool negativo = ((t - b) / 2 - b * beta) % p == 0;
    exigir(positivo != negativo, "orientação pelo diferencial");
    if (negativo) b = -b;
    const int a = (t + b) / 2;
    exigir(2 * a - b == t && a * a - a * b + b * b == p, "traço e norma");

    struct Ponto {
        int x = -1, y = 0;  // Ponto{} representa o infinito.
        bool operator==(const Ponto&) const = default;
    };
    const auto oposto = [p](Ponto q) -> Ponto {
        return {q.x, q.y == 0 ? 0 : p - q.y};
    };
    const auto phi = [p](Ponto q, int fator) -> Ponto {
        return q.x < 0 ? q : Ponto{fator * q.x % p, q.y};
    };
    const auto mod = [p](int z) {
        const int r = z % p;
        return r < 0 ? r + p : r;
    };
    const auto somar = [&](Ponto u, Ponto v) -> Ponto {
        if (u.x < 0) return v;
        if (v.x < 0) return u;
        int incl;
        if (u.x == v.x) {
            if (u.y != v.y || u.y == 0) return {};
            const int den = 2 * u.y;
            incl = 3 * u.x * u.x % p * inverso[den >= p ? den - p : den] % p;
        } else {
            const int den = v.x - u.x;
            incl = mod((v.y - u.y) * inverso[den < 0 ? den + p : den]);
        }
        const int x = mod(incl * incl - u.x - v.x);
        return {x, mod(incl * (u.x - x) - u.y)};
    };

    const auto verificar_ponto = [&](Ponto q, int sinal) {
        const Ponto r = phi(q, beta), s = phi(r, beta);
        exigir(phi(s, beta) == q, "phi³");
        exigir(somar(r, s) == oposto(q), "1 + phi + phi²");

        // Os três múltiplos usam a mesma sequência P, 2P, 4P, ...
        Ponto pa, pb, pm, dobro = q;
        for (int bit = 1; bit <= p - 1; bit *= 2) {
            if (std::abs(a) & bit) pa = somar(pa, dobro);
            if (std::abs(b) & bit) pb = somar(pb, dobro);
            if ((p - 1) & bit) pm = somar(pm, dobro);
            if (bit <= m) dobro = somar(dobro, dobro);
        }
        if (a < 0) pa = oposto(pa);
        if (b < 0) pb = oposto(pb);
        const Ponto esperado = sinal == 1 ? q : oposto(q);
        exigir(somar(pa, phi(pb, beta)) == esperado, "Frobenius orientado");
        const bool cego = somar(pa, phi(pb, beta2)) == esperado;
        exigir(cego == (pm == Ponto{}), "critério de coincidência");
        return cego;
    };

    const auto verificar_lado = [&](int sinal) {
        Lado lado{};
        lado.n = 1;  // O infinito só entra na ordem.
        std::vector<unsigned char> visitada(p);
        const auto ordenada = [&](int x) {
            return raiz[(x * x % p * x + (sinal == 1 ? c : ct)) % p];
        };
        for (int x = 0; x < p; ++x) {
            const int y = ordenada(x);
            if (y < 0) continue;

            // A órbita inclui os dois sinais de y. Basta marcar suas abscissas.
            if (!visitada[x]) {
                visitada[x] = 1;
                if (x == 0) {
                    exigir(y != 0, "origem singular");
                    ++lado.orbitas_2;
                } else {
                    for (int z : {beta * x % p, beta2 * x % p}) {
                        exigir(!visitada[z] && ordenada(z) == y, "partição das órbitas");
                        visitada[z] = 1;
                    }
                    if (y == 0) ++lado.orbitas_3;
                    else ++lado.orbitas_6;
                }
            }
            lado.cegos += verificar_ponto({x, y}, sinal);
            ++lado.n;
            if (y != 0) {
                lado.cegos += verificar_ponto({x, p - y}, sinal);
                ++lado.n;
            }
        }
        exigir(lado.n == p + 1 - sinal * t, "contagem de pontos");
        exigir(2 * lado.orbitas_2 + 3 * lado.orbitas_3 + 6 * lado.orbitas_6 == lado.n - 1,
               "cobertura das órbitas");
        const int u = a - sinal;
        exigir(u * u - u * b + b * b == lado.n, "norma de pi - sinal");
        lado.d = std::gcd(u, b);
        exigir(lado.d > 0 && lado.n % (lado.d * lado.d) == 0, "divisores elementares");
        lado.previsao = std::gcd(lado.d, p - 1) * std::gcd(lado.n / lado.d, p - 1) - 1;
        exigir(lado.cegos == lado.previsao, "previsão de Smith");
        return lado;
    };

    const Lado base = verificar_lado(1);
    if (base.n < p && p % 24 == 7 && base.n % 24 == 1 && primo(base.n))
        exigir(6 * base.orbitas_6 == base.n - 1, "órbitas livres no perfil estrito");
    return {p, t, beta, a, b, base, verificar_lado(-1)};
}

}  // namespace lab
