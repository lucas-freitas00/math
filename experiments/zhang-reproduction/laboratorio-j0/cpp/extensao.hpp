#ifndef LABORATORIO_J0_EXTENSAO_HPP
#define LABORATORIO_J0_EXTENSAO_HPP

#include <cstdint>
#include <stdexcept>
#include <vector>

namespace lab {

// Conta E(F_{p²}) para y² = x³ + 7 sem recorrer ao traço ou à lei de grupo.
inline std::int64_t ordem_extensao(int p) {
    using i64 = std::int64_t;
    constexpr i64 limite = 8191;
    if (p < 131 || p > limite || p % 12 != 7) {
        throw std::invalid_argument("extensão exige 131 <= p <= 8191 e p % 12 = 7");
    }
    for (i64 d = 3; d * d <= p; d += 2) {
        if (p % d == 0) {
            throw std::invalid_argument("extensão exige p primo");
        }
    }

    // O cubo chega a 549353259000. Com v² já reduzido, 42*u*v² vale
    // no máximo 2817196200. Todos os produtos começam em 64 bits.
    constexpr i64 m = limite - 1;
    static_assert(m * m * m < (i64{1} << 39));
    static_assert(42 * m * m + 14 * m * m + 49 + m < (i64{1} << 32));
    static_assert(2 * limite * limite + 1 < (i64{1} << 27));

    const i64 q = p;
    std::vector<std::int8_t> chi(q, -1);
    std::vector<i64> quadrados(q / 2 + 1), cubos(q);
    chi[0] = 0;
    for (i64 v = 1; v <= q / 2; ++v) {
        quadrados[v] = v * v % q;
        chi[quadrados[v]] = 1;
    }
    for (i64 x = 0; x < q; ++x) {
        cubos[x] = x * x * x % q;
    }

    // Os três u não nulos com o mesmo cubo dão somas iguais. Multiplicar
    // u + iv por uma raiz cúbica da unidade permuta os v e preserva x³.
    // Em cada linha, os conjugados v e -v têm a mesma norma.
    std::vector<bool> visto(q);
    i64 abscissas = 0;
    i64 total = q * q + 1;  // Parcela fixa de 1 + χ(N) por x, mais o infinito.
    for (i64 u = 0; u < q; ++u) {
        if (visto[cubos[u]]) {
            continue;
        }
        visto[cubos[u]] = true;
        const i64 peso_u = u == 0 ? 1 : 3;
        const i64 u2 = u * u % q;
        const i64 c = 14 * u * u2 + 49;
        const i64 k = 42 * u;
        for (i64 v = 0; v <= q / 2; ++v) {
            // i² = -1. N(x³ + 7) = (u² + v²)³ + 14u(u² - 3v²) + 49.
            const i64 v2 = quadrados[v];
            const i64 soma = u2 + v2;
            const i64 cubo = cubos[soma >= q ? soma - q : soma];
            const i64 resto = (cubo + c - k * v2) % q;
            const i64 peso = peso_u * (v == 0 ? 1 : 2);
            total += peso * chi[resto < 0 ? resto + q : resto];
            abscissas += peso;
        }
    }
    if (abscissas != q * q) {
        throw std::logic_error("cobertura incorreta da extensão quadrática");
    }
    return total;
}

}  // namespace lab

#endif
