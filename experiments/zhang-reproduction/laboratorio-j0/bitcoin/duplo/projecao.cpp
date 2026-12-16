// Duplicação em seis modelos pequenos selecionados em ../registros/ciclos.csv.
// Não usa ordens multiplicativas nem períodos previstos.
#include <array>
#include <cstdint>
#include <exception>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using i64 = std::int64_t;
struct Modelo { int p, n; };
constexpr std::array<Modelo, 6> modelos{{
    {96079, 96001}, {428863, 428137}, {435103, 434689},
    {594511, 593449}, {765823, 764089}, {907999, 907393}
}};

void exigir(bool ok, const char* motivo) {
    if (!ok) throw std::logic_error(motivo);
}

struct Medida {
    int periodo = 0, ciclos = 0, inversoes = 0;
};

class Mapa {
    std::vector<int> proximo;
    std::vector<std::uint8_t> fibra;

public:
    explicit Mapa(int tamanho) : proximo(tamanho, -1), fibra(tamanho) {}

    void ligar(int a, int b) {
        exigir(proximo[a] == -1 || proximo[a] == b, "projeção não unívoca");
        exigir(fibra[a] < 6, "fibra excessiva");
        proximo[a] = b;
        ++fibra[a];
    }

    Medida medir(int tamanho_fibra, int afins, int periodo_x = 0) const {
        std::vector<bool> visto(proximo.size());
        std::vector<int> ciclo;
        Medida m;
        for (int i = 0; i < static_cast<int>(proximo.size()); ++i) {
            if (visto[i] || proximo[i] == -1) continue;
            ciclo.clear();
            int j = i;
            do {
                // Uma colisão entre valores distintos criaria uma cauda ou
                // faria um percurso entrar em ciclo visitado anteriormente.
                exigir(!visto[j] && proximo[j] >= 0, "colisão ou imagem ausente");
                exigir(fibra[j] == tamanho_fibra, "fibra incompleta");
                visto[j] = true;
                ciclo.push_back(j);
                j = proximo[j];
            } while (j != i);
            const int passos = static_cast<int>(ciclo.size());
            exigir(m.periodo == 0 || m.periodo == passos, "período não uniforme");
            m.periodo = passos;
            ++m.ciclos;
            if (periodo_x) {
                // No mapa completo o bit baixo distingue y de -y, pois p é ímpar.
                // Conferir o retorno de cada ponto, não só do início do ciclo.
                for (int k = 0; k < passos; ++k) {
                    const int volta = ciclo[(k + periodo_x) % passos];
                    exigir(volta / 2 == ciclo[k] / 2, "abscissa não retornou");
                    m.inversoes += volta == (ciclo[k] ^ 1);
                }
            }
        }
        exigir(i64(m.periodo)*m.ciclos*tamanho_fibra == afins, "cobertura");
        return m;
    }
};

std::string medir_modelo(Modelo modelo) {
    const auto [p, n] = modelo;
    const auto mod = [p](i64 a) {
        const int r = static_cast<int>(a % p);
        return r < 0 ? r+p : r;
    };
    const auto cubo = [mod](int a) { return mod(i64(mod(i64(a)*a))*a); };
    std::vector<int> raiz(p, -1), inv(p);
    for (int y = 0; y <= p/2; ++y) raiz[mod(i64(y)*y)] = y;
    inv[1] = 1;
    for (int a = 2; a < p; ++a) {
        inv[a] = mod(-i64(p/a)*inv[p%a]);
        exigir(mod(i64(inv[a])*a) == 1, "inverso incorreto");
    }
    Mapa pontos(2*p), abscissas(p), cubos(p);
    int afins = 0;
    for (int x = 0; x < p; ++x) {
        const int u = cubo(x);
        const int r = mod(u+7);
        const int y0 = raiz[r];
        if (y0 < 0) continue;
        exigir(x != 0 && y0 != 0, "ponto excepcional");
        const int dx = mod(4*r), du = mod(64*cubo(r));
        exigir(dx != 0 && du != 0, "polo da projeção");
        // Fórmulas racionais para x e u independentes entre si.
        const int xd = mod(i64(mod(i64(x)*(u-56)))*inv[dx]);
        const int ud = mod(i64(mod(i64(u)*cubo(u-56)))*inv[du]);
        for (int y : {y0, p-y0}) {
            exigir(mod(i64(y)*y) == r, "raiz incorreta");
            const int m = mod(i64(mod(3LL*x*x))*inv[mod(2*y)]);
            const int a = mod(i64(m)*m-2*x);
            const int b = mod(i64(m)*(x-a)-y);
            exigir(a != 0 && b != 0 && mod(i64(b)*b) == mod(cubo(a)+7),
                   "tangente fora do domínio");
            exigir(xd == a && ud == cubo(a), "divergência entre tangente e projeção");
            pontos.ligar(2*x + y%2, 2*a + b%2);
            abscissas.ligar(x, xd);
            cubos.ligar(u, ud);
            ++afins;
        }
    }
    exigir(afins == n-1, "ordem incorreta");
    const Medida x = abscissas.medir(2, afins);
    const Medida u = cubos.medir(6, afins);
    const Medida q = pontos.medir(1, afins, x.periodo);
    exigir(q.inversoes == 0 || q.inversoes == afins, "inversão não uniforme");
    std::ostringstream linha;
    linha << p << ',' << n << ',' << afins << ',' << q.periodo << ',' << q.ciclos
          << ',' << x.periodo << ',' << x.ciclos << ',' << u.periodo << ',' << u.ciclos
          << ',' << (q.inversoes == afins);
    return linha.str();
}
}  // namespace

int main() try {
    constexpr int total = static_cast<int>(modelos.size());
    std::array<std::string, total> linhas;
    std::array<std::exception_ptr, total> erros{};
    #pragma omp parallel for schedule(dynamic,1) default(none) shared(linhas, erros, modelos)
    for (int i = total-1; i >= 0; --i) {
        try {
            linhas[i] = medir_modelo(modelos[i]);
        } catch (...) {
            erros[i] = std::current_exception();
        }
    }
    for (int i = 0; i < total; ++i) {
        if (erros[i]) {
            std::cerr << "p=" << modelos[i].p << ' ';
            std::rethrow_exception(erros[i]);
        }
    }
    std::cout << "p,n,afins,periodo_ponto,ciclos_ponto,periodo_x,ciclos_x,periodo_x3,ciclos_x3,inversao\n";
    for (const auto& linha : linhas) std::cout << linha << '\n';
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
