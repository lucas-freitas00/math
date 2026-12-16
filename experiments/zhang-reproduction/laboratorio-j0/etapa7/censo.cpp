// Produtos W_v W_w em dimensões pequenas. Ver as fórmulas de controle em censo.md.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using I = std::int64_t;

void exigir(bool ok, const char* motivo) {
    if (!ok) throw std::logic_error(motivo);
}

I binom(int n, int k) {
    if (n < k || k < 0) return 0;
    I r = 1;
    for (int i = 1; i <= k; ++i) r = r*(n-i+1)/i;
    return r;
}

// Vetores não nulos a menos de sinal global.
I quantidade(int d, int h) {
    I n = 0;
    for (int k = 1; k <= d; ++k)
        n += (I{1} << (k-1))*binom(d,k)*binom(h,k);
    return n;
}

I pares(I n) { return n*(n+1)/2; }

template<int d>
struct Vetor {
    std::array<int, d*(d-1)/2> ordem{};
    unsigned ativos = 0;
    int separado = 0, correcao = -1;
};

template<int d>
void gerar(std::vector<Vetor<d>>& out, std::array<int,d>& v, int i, int resta, unsigned usados) {
    if (i < d) {
        // O primeiro termo não nulo é positivo.
        for (int x = usados ? -resta : 0; x <= resta; ++x) {
            v[i] = x;
            gerar<d>(out, v, i+1, resta-std::abs(x), usados | (unsigned(x != 0) << i));
        }
        return;
    }
    if (resta || !usados) return;
    Vetor<d> f;
    int k = 0;
    for (int a = 0; a < d; ++a) for (int b = a+1; b < d; ++b, ++k) {
        const unsigned par = (1U << a) | (1U << b);
        const bool corrigir = usados == par && v[a] == v[b];
        if (corrigir) f.correcao = k;
        const int t = v[a]*v[b] - int(corrigir);
        f.ordem[k] = t;
        f.separado += std::max(t,0);
        if (t) f.ativos |= par;
    }
    out.push_back(f);
}

enum Campo {
    JA, ESTRITO, FRONTEIRA, PARCIAL, NENHUM, DUPLO, M2, M3, M4,
    CORRIGIDOS, MUDAM, MUDAM_SEM_UNIDADE, ECONOMIA, FORCADOS, JUSTOS, ERRO, FIM
};
using Contagem = std::array<I,FIM>;

void somar(Contagem& a, const Contagem& b) {
    for (int j = 0; j < FIM; ++j) a[j] += b[j];
}

int turan(int m, int r) {
    if (r == 0) return 0;
    const int q = m/(2*r);
    return q*m - r*q*(q+1);
}

template<int d>
void par(const Vetor<d>& v, const Vetor<d>& w, Contagem& c) {
    const int antes = v.separado + w.separado;
    int depois = 0, arestas = 0;
    bool fronteira = false, bruto = false;
    for (int a = 0; a < d*(d-1)/2; ++a) {
        const int x = v.ordem[a], y = w.ordem[a], t = x+y;
        depois += std::max(t,0);
        arestas += t > 0;
        fronteira |= t == 0 && x != 0;
        bruto |= t + int(a == v.correcao) + int(a == w.correcao) > 0;
    }
    const int m = std::popcount(v.ativos | w.ativos);
    const int r = int(v.ativos != 0) + int(w.ativos != 0);
    const int minimo = turan(m,r);
    c[ERRO] += arestas < minimo || depois > antes;
    c[FORCADOS] += minimo > 0;
    c[JUSTOS] += minimo > 0 && arestas == minimo;
    c[CORRIGIDOS] += v.correcao >= 0 || w.correcao >= 0;
    c[MUDAM] += bruto && !depois;
    c[MUDAM_SEM_UNIDADE] += bruto && !depois && r == 2;
    c[ECONOMIA] += antes-depois;
    if (!antes) ++c[JA];
    else if (!depois) {
        ++c[fronteira ? FRONTEIRA : ESTRITO];
        c[DUPLO] += v.separado && w.separado;
        if (m < 2 || m > 4 || r != 2) ++c[ERRO];
        else ++c[M2 + m - 2];
    } else ++c[depois < antes ? PARCIAL : NENHUM];
}

// Contagem por distribuições das ordens em um par fixo, sem gerar vetores.
std::array<I,3> marginal(int d, int h) {
    const int maximo = h*h/4;
    std::vector<I> menos(maximo+1);
    for (int a = 1; a < h; ++a) for (int b = 1; a+b <= h; ++b)
        menos[a*b] += 1 + 2*quantidade(d-2,h-a-b);
    auto mais = menos;
    for (int m = 1; 2*m <= h; ++m) {
        --mais[m*m];
        ++mais[m*m-1];
    }
    I economia = 0, totais = 0, mudam = 0;
    for (int x = 1; x <= maximo; ++x) {
        for (int y = 1; y <= maximo; ++y) {
            economia += mais[x]*menos[y]*std::min(x,y);
            if (x <= y) totais += mais[x]*menos[y];
        }
        if (d == 2) {
            for (int m = 2; 2*m <= h; ++m)
                if (x == m*m-1) mudam += menos[x];
        }
    }
    return {economia,totais,mudam};
}

int mdc(int a, int b) {
    while (b) {
        const int r = a%b;
        a = b;
        b = r;
    }
    return a;
}

// Quatro raios de duas retas ortogonais, todos ocupados.
I quatro(int h) {
    I n = 0;
    for (int a = 1; 2*a < h; ++a) for (int b = 1; 2*(a+b) <= h; ++b)
        if (mdc(a,b) == 1)
            for (int t = 2; t <= h; ++t) for (int u = 2; u <= h; ++u)
                if (a*t+b*u <= h && b*t+a*u <= h) n += 3*(t-1)*(u-1);
    return n;
}

void conferir(int d, int h, I n, const Contagem& c) {
    const I a = binom(d,2);
    const I regulares = d*h+a*(binom(h,2)+int(h>=2));
    const I corrigiveis = a*(h/2);
    const I unidades = a*int(h>=2);
    const I muda_unidade = unidades*(regulares-binom(h,2)) - binom(int(unidades),2);
    const auto dois = marginal(2,h);
    exigir(!c[ERRO] && n == quantidade(d,h), "contagem de vetores e limites");
    exigir(c[JA] == pares(regulares), "fatores regulares");
    exigir(c[JA]+c[ESTRITO]+c[FRONTEIRA]+c[PARCIAL]+c[NENHUM] == pares(n), "partição");
    exigir(c[ESTRITO]+c[FRONTEIRA] == c[M2]+c[M3]+c[M4], "colunas ativas");
    exigir(c[M2] == a*dois[1], "dois índices");
    exigir(c[M4] == binom(d,4)*quatro(h), "quatro índices");
    exigir(c[CORRIGIDOS] == pares(n)-pares(n-corrigiveis), "correção");
    exigir(c[MUDAM_SEM_UNIDADE] == a*dois[2], "mudança sem unidade");
    exigir(c[MUDAM] == a*dois[2]+muda_unidade, "mudança com unidade");
    exigir(c[ECONOMIA] == a*marginal(d,h)[0], "ordem total cancelada");
}

template<int d, int H>
void censo() {
    static_assert(3 <= d && d <= 6 && H <= 16);
    std::vector<Vetor<d>> lista;
    std::array<int,d> v{};
    std::array<int,H+1> fim{};
    for (int h = 1; h <= H; ++h) {
        gerar<d>(lista,v,0,h,0);
        fim[h] = int(lista.size());
    }
    // Para cada nova norma do segundo fator, incluir todos os anteriores e ele mesmo.
    Contagem total{};
    for (int h = 1; h <= H; ++h) {
        Contagem faixa{};
        #pragma omp parallel if(fim[h] > 200)
        {
            Contagem local{};
            #pragma omp for schedule(dynamic,16)
            for (int j = fim[h-1]; j < fim[h]; ++j)
                for (int i = 0; i <= j; ++i) par(lista[i],lista[j],local);
            #pragma omp critical
            somar(faixa,local);
        }
        somar(total,faixa);
        conferir(d,h,fim[h],total);
        if (h == 1 || (h > 3 && h%2)) continue;
        std::cout << d << ',' << h << ',' << fim[h] << ',' << pares(fim[h]);
        for (int j = 0; j < ERRO; ++j) std::cout << ',' << total[j];
        std::cout << '\n';
    }
}
} // namespace

int main() {
    std::cout << "dimensao,H,vetores,produtos,ja_regulares,estritos,fronteira,parciais,"
                 "nenhum,duplo,m2,m3,m4,corrigidos,mudam,mudam_sem_unidade,"
                 "ordens_canceladas,forcados,justos\n";
    censo<3,16>();
    censo<4,12>();
    censo<5,8>();
    censo<6,6>();
}
