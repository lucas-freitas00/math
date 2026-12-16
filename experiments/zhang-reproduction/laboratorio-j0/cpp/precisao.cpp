#include "extensao.hpp"

#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using i64 = std::int64_t;

// Em C++20, a conversão conserva os 32 bits baixos e interpreta o sinal.
// Cada multiplicação ocorre em 64 bits antes de simular a perda de precisão.
i64 truncar32(i64 valor) {
    return static_cast<std::int32_t>(valor);
}

void conferir(int p, i64 ordem_esperada) {
    const i64 q = p;
    std::vector<int> chi(q, -1);
    chi[0] = 0;
    for (i64 y = 1; y < q; ++y) {
        chi[y * y % q] = 1;
    }
    const auto reduzir = [q](i64 n) {
        const i64 r = n % q;
        return r < 0 ? r + q : r;
    };

    i64 visitadas = 0;
    i64 direta = q * q + 1;
    i64 total_cubo = direta, total_produto = direta;
    i64 erros_cubo = 0, erros_produto = 0;
    for (i64 u = 0; u < q; ++u) {
        const i64 u2 = u * u % q;
        const i64 c = 14 * u * u2 + 49;
        for (i64 v = 0; v < q; ++v) {
            // Norma por partes real e imaginária de (u + iv)³ + 7.
            const i64 v2 = v * v % q;
            const i64 real = (u * (u2 - 3 * v2) + 7) % q;
            const i64 imag = v * (3 * u2 - v2) % q;
            const i64 norma = (real * real + imag * imag) % q;

            // Conferir o resíduo inteiro detecta também erros que preservam χ.
            const i64 z = (u2 + v2) % q;
            const i64 cubo = z * z * z;
            const i64 produto = 42 * u * v2;
            if (norma != reduzir(cubo + c - produto)) {
                throw std::logic_error("normas distintas em p=" + std::to_string(p)
                    + " u=" + std::to_string(u) + " v=" + std::to_string(v));
            }
            const int exato = chi[norma];
            const int com_cubo = chi[reduzir(truncar32(cubo) + c - produto)];
            const int com_produto = chi[reduzir(cubo + c - truncar32(produto))];
            ++visitadas;
            direta += exato;
            total_cubo += com_cubo;
            total_produto += com_produto;
            erros_cubo += com_cubo != exato;
            erros_produto += com_produto != exato;
        }
    }

    const i64 simetrias = lab::ordem_extensao(p);
    if (visitadas != q * q || direta != ordem_esperada || direta != simetrias) {
        throw std::logic_error("contagem incorreta em p=" + std::to_string(p));
    }
    // Em 1303 o produto cabe em 32 bits com sinal. Em 8191 ele pode excedê-los.
    const bool falha_produto = p == 8191;
    if (erros_cubo == 0 || total_cubo == direta ||
        (erros_produto != 0) != falha_produto || (total_produto != direta) != falha_produto) {
        throw std::logic_error("controle de truncamento falhou em p=" + std::to_string(p));
    }
    std::cout << "p=" << p << " abscissas=" << visitadas << " normas divergentes=0"
              << " ordem direta=" << direta << " ordem com simetrias=" << simetrias << '\n'
              << "  Cubo em 32 bits     total=" << total_cubo
              << " caracteres divergentes=" << erros_cubo << '\n'
              << "  Produto em 32 bits  total=" << total_produto
              << " caracteres divergentes=" << erros_produto << '\n';
}
}  // namespace

int main() {
    try {
        // Ordens de referência obtidas na curva de base e na torção.
        conferir(1303, 1249 * 1359);
        conferir(8191, 8011 * 8373);
    } catch (const std::exception& erro) {
        std::cerr << "Falha de precisão em " << erro.what() << '\n';
        return 1;
    }
}
