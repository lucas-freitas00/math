// Controle das contagens polinomiais em quatro modelos sintéticos fixos.
// Percorre t no corpo inteiro. Nenhum ponto, logaritmo ou chave é entrada.
#include <cstdint>
#include <iostream>
#include <stdexcept>

using U = std::uint64_t;

// p é fixo e abaixo de 2^30, permitindo os produtos e somas em 64 bits.
template<U p> struct Controle {
    static_assert(p < (1ULL << 30) && p % 3 == 1);
    static constexpr U cubo(U v) { return v*v % p * v % p; }
    static constexpr U powmod(U b, U e) {
        U r = 1;
        for (; e; e >>= 1) {
            if (e & 1) r = r*b % p;
            b = b*b % p;
        }
        return r;
    }
    struct Fracao { U num, den; };
    // F(z) = z + 6/(z-1) + 3/(z-1)^2.
    static constexpr Fracao F(U z) {
        const U a = z + (p-1);
        const U d = a*a % p;
        return {(z*d + 6*a + 3) % p, d};
    }
    static void conferir(U n, U esperado) {
        constexpr U beta = powmod(7, (p-1)/3);
        static_assert(beta != 1 && cubo(beta) == 1);
        static_assert(powmod(p-28, (p-1)/3) == 1);
        static_assert(powmod(7, (p-1)/2) == p-1);
        U validos = 0, sem_ponto = 0, polos = 0;
        #pragma omp parallel for schedule(static) reduction(+:validos,sem_ponto,polos)
        for (U t = 0; t < p; ++t) {
            const auto a = F(t), b = F(beta*t % p);
            if (!a.den || !b.den) { ++polos; continue; }
            if (cubo(a.num*b.den % p) != cubo(b.num*a.den % p)) continue;
            // y² = 7(1-4t³). Cada resíduo quadrático não nulo dá ±y.
            const U y2 = 7*(4*p + 1 - 4*cubo(t)) % p;
            if (powmod(y2, (p-1)/2) == 1) ++validos;
            else ++sem_ponto;
        }
        if (2*validos != esperado || polos != 2)
            throw std::logic_error("Contagem diferente da previsão");
        std::cout << p << ',' << n << ',' << polos << ',' << sem_ponto << ','
                  << validos << ',' << 2*validos << ',' << esperado << '\n';
    }
};

int main() {
    std::cout << "p,n,polos,igualdades_sem_ponto,t_validos,C_observado,C_previsto\n";
    // Três controles positivos de orientação, mais o maior C previsto no arquivo.
    Controle<307149487>::conferir(307128769, 2);
    Controle<588521383>::conferir(588520897, 0);
    Controle<971116423>::conferir(971102401, 6);
    Controle<453493279>::conferir(453452737, 10);
}
