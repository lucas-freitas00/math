#pragma once
// Família sintética de dois polinômios das etapas 9 e 10.
#include "series_truncadas.hpp"
#include <set>

namespace {
constexpr int total=224;

struct Caso {
    int r,f,s,t,e;
    Caso(int expoente,int grau) : r(expoente), f(grau) {
        e=f%2;
        t=(f-3*e)%4==0?2:1;
        s=(f-2*t-3*e)/4;
        exigir(r>=1 && r<=32 && !(r&(r-1)) && 8*r<=f && f<=11*r,"painel de graus");
        exigir(s>=1 && 4*s+2*t+3*e==f,"grau da segunda expressão");
    }
};

std::vector<Caso> painel_graus() {
    // Inclui os dois lados das previsões para uma e para duas saídas.
    constexpr std::array isolado{8,18,36,74,151,304};
    constexpr std::array conjunto{8,17,36,75,151,305};
    std::vector<Caso> casos;
    for (int j=0;j<=5;++j) {
        int r=1<<j;
        std::set<int> fs{8*r,9*r,10*r-1,10*r,11*r,isolado[j],isolado[j]+1,
                         conjunto[j],conjunto[j]+1};
        // Testa como os dígitos de s mudam o custo sem alterar a margem absoluta.
        for (int i=0;i<=j-2;++i) fs.insert(10*r+4*(1<<i));
        for (int f:fs) casos.emplace_back(r,f);
    }
    return casos;
}

// Solução triangular para delta(S)*w(S)=B(S) modulo S^N, delta linear.
S dividir_linear(const S& B,const S& delta,I inverso) {
    S w(N);
    w[0]=vezes(B[0],inverso);
    for (int i=1;i<N;++i)
        w[i]=vezes(menos(B[i],vezes(delta[1],w[i-1])),inverso);
    return w;
}

using Ramos=std::array<S,8>;
S projetar(Ramos& v,const std::array<Coluna,3>& c,int corte) {
    N=corte+1;
    int n=8;
    for (const auto& col:c) {
        n/=2;
        for (int j=0;j<n;++j)
            v[j]=v[2*j+1]+col.w*(v[2*j]-v[2*j+1]);
    }
    return std::move(v[0]);
}
struct Saida { S alvo,outra; I valor=0; };

I companheira(const Exemplo& a,Caso c) {
    const auto [x1,x2,x3]=a.x;
    const auto [y1,y2,y3]=a.y;
    I u=mais(vezes(mais(y1,y1),mais(y1,y2)),vezes(vezes(3,vezes(x1,x1)),menos(x2,x1)));
    I B=mais(vezes(menos(x2,x1),mais(y1,y3)),vezes(menos(x3,x1),menos(y2,y1)));
    return vezes(vezes(pot(u,c.s),pot(mais(y1,y3),c.t)),pot(B,c.e));
}
} // namespace
