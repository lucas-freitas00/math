// Contagem em caixas inteiras e traços de máquinas de brinquedo.
// As entradas são tamanhos e bits sintéticos. A aritmética cabe em 64 bits.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string_view>
#include <vector>

namespace {
using Z = std::uint64_t;
struct Caixa { Z h,u,v,w; };
struct Resumo {
    Z total{}, soma{}, atinge{}, falhaB{}, falha4{}, maior{};
};

Resumo testar(Caixa x) {
    auto [h,u,v,w]=x;
    const Z a=h*((2*h+1)*(2*h+1)+h*(1+h));
    const Z b=h*h*h*(1+h);
    const Z dupla=a*u*v+b*v*w;
    const Z comum=b*(u*v+v*w);
    const Z quarta=h*h*h*h*(u*v+v*w);
    Resumo r;
    for (Z g=0; g<=h*u; ++g)
        for (Z s=0; s<=h*v; ++s)
            for (Z n=0; n<=h*v; ++n)
                for (Z l=0; l<=h*w; ++l)
                    for (Z local=0; local<=h; ++local) {
                        const Z custo=h*((g+n+1)*(1+s+local)+n*(l+1)*(1+local));
                        if (custo>dupla || (h>=6 && custo>comum)) std::abort();
                        ++r.total;
                        r.soma+=custo;
                        r.atinge+=custo==dupla;
                        r.falhaB+=custo>comum;
                        r.falha4+=custo>quarta;
                        r.maior=std::max(r.maior,custo);
                    }
    return r;
}

void caixas() {
    std::vector<Caixa> grade;
    for (Z h=1; h<=8; ++h)
        for (Z u=1; u<=4; ++u)
            for (Z v=1; v<=u; ++v)
                for (Z w=1; w<=4; ++w) grade.push_back({h,u,v,w});
    std::vector<Resumo> linhas(grade.size());
    #pragma omp parallel for schedule(dynamic)
    for (std::size_t i=0; i<grade.size(); ++i) linhas[i]=testar(grade[i]);
    std::cout << "H,U,V,W,casos,soma,atinge_dupla,acima_B,acima_H4,maximo\n";
    for (std::size_t i=0; i<grade.size(); ++i) {
        auto [h,u,v,w]=grade[i];
        auto [q,s,t,b,f,m]=linhas[i];
        std::cout << h << ',' << u << ',' << v << ',' << w << ',' << q << ','
                  << s << ',' << t << ',' << b << ',' << f << ',' << m << '\n';
    }
}

enum class Modo { local, ler, parada, misturar };
struct Traco {
    std::array<int,24> pos{};
    unsigned usados{}, valor{};
    bool saiu{};
    void registrar(int i) {
        if (usados>=pos.size()) std::abort();
        pos[usados++]=i;
        saiu|=i>0;
    }
};

// O percurso inclui a posição do teste de parada. O controle 'ler' lê e
// descarta um bit. Em 'parada' a duração depende dele, mas a saída não.
Traco simular(Modo modo, int k, unsigned esquerda, unsigned direita) {
    Traco t;
    t.registrar(0);
    for (int i=0; i<k; ++i) {
        t.registrar(-i-1);
        t.valor^=(esquerda>>i)&1u;
    }
    for (int i=k-1; i>=0; --i) t.registrar(-i);
    if (modo!=Modo::local) {
        t.registrar(1);
        const unsigned bit=direita&1u;
        if (modo==Modo::parada && bit) t.registrar(1);
        if (modo==Modo::misturar) t.valor^=bit;
        t.registrar(0);
    }
    return t;
}

void localidade() {
    std::cout << "modo,pares,saida_distinta,duracao_distinta,enderecos_distintos,visitou_exterior\n";
    constexpr std::array nomes{"local","ler","parada","misturar"};
    for (int i=0; i<4; ++i) {
        Z pares=0, saida=0, duracao=0, end=0, ext=0;
        const auto modo=static_cast<Modo>(i);
        for (int k=1; k<=8; ++k)
            for (unsigned l=0; l<(1u<<k); ++l) {
                auto base=simular(modo,k,l,0);
                for (unsigned d=1; d<(1u<<k); ++d) {
                    auto r=simular(modo,k,l,d);
                    ++pares;
                    saida+=r.valor!=base.valor;
                    duracao+=r.usados!=base.usados;
                    end+=r.usados!=base.usados || r.pos!=base.pos;
                    ext+=r.saiu || base.saiu;
                }
            }
        std::cout << nomes[i] << ',' << pares << ',' << saida << ',' << duracao
                  << ',' << end << ',' << ext << '\n';
    }
}
} // namespace

int main(int argc, char** argv) {
    if (argc!=2) return 2;
    const std::string_view tarefa=argv[1];
    if (tarefa=="caixas") caixas();
    else if (tarefa=="localidade") localidade();
    else return 2;
}
