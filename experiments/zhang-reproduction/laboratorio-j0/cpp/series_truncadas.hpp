#pragma once
// Aritmética densa e painel compartilhados pelas rodadas 8 e 9.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <memory>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <omp.h>
#include <sys/resource.h>

namespace {
using I = std::uint32_t;
using U = std::uint64_t;
using Grande = __uint128_t;
struct Medidas {
    U produtos=0, somas=0, inversoes=0, densos=0, pares=0;
    U atual=0, pico=0;
};
thread_local Medidas cnt;
thread_local I p;
thread_local int N;
void exigir(bool ok, const char* razao) {
    if (!ok) throw std::runtime_error(razao);
}

// Somente bytes efetivamente solicitados ao alocador das séries.
template<class T> struct Memoria {
    using value_type = T;
    Memoria() = default;
    template<class X> Memoria(const Memoria<X>&) {}
    T* allocate(std::size_t n) {
        auto x=std::allocator<T>{}.allocate(n);
        cnt.atual+=n*sizeof(T);
        cnt.pico=std::max(cnt.pico,cnt.atual);
        return x;
    }
    void deallocate(T* x,std::size_t n) noexcept {
        cnt.atual-=n*sizeof(T);
        std::allocator<T>{}.deallocate(x,n);
    }
    bool operator==(const Memoria&) const { return true; }
};
using S = std::vector<I,Memoria<I>>;

I mais(I x,I y) { ++cnt.somas; I v=x+y; return v<p?v:v-p; }
I menos(I x,I y) { ++cnt.somas; return (x<y?x+p:x)-y; }
I vezes(I x,I y) { ++cnt.produtos; return U(x)*y%p; }
I pot(I x,I k) {
    I z=1;
    while(k) {
        if (k&1) z=vezes(z,x);
        if ((k>>=1)) x=vezes(x,x);
    }
    return z;
}
I inv(I x) {
    exigir(x!=0,"elemento não invertível");
    ++cnt.inversoes;
    return pot(x,p-2);
}
int tam(const S& a) { return static_cast<int>(a.size()); }
I ler(const S& a,int i) { return i<tam(a)?a[i]:0; }
S operator+(const S& a,const S& b) {
    S r(std::max(tam(a),tam(b)));
    for (int i=0;i<tam(r);++i) r[i]=mais(ler(a,i),ler(b,i));
    return r;
}
S operator-(const S& a,const S& b) {
    S r(std::max(tam(a),tam(b)));
    for (int i=0;i<tam(r);++i) r[i]=menos(ler(a,i),ler(b,i));
    return r;
}
S operator*(I a,const S& b) {
    S r(tam(b));
    for (int i=0;i<tam(r);++i) r[i]=vezes(a,b[i]);
    return r;
}

// Há no máximo 1217 produtos de dois resíduos de 30 bits por coeficiente.
// A redução tardia não altera a contagem algébrica de somas e produtos.
I ponto(const S& a,const S& b,int k,int lo,int hi) {
    if (hi<lo) return 0;
    Grande v=0;
    cnt.produtos+=hi-lo+1;
    cnt.somas+=hi-lo;
    for (int j=lo;j<=hi;++j) v+=U(a[j])*b[k-j];
    return static_cast<I>(v%p);
}
S operator*(const S& a,const S& b) {
    S r(std::min(N,tam(a)+tam(b)-1));
    const bool denso=tam(a)==N && tam(b)==N;
    const U inicio=cnt.produtos;
    for (int k=0;k<tam(r);++k)
        r[k]=ponto(a,b,k,std::max(0,k+1-tam(b)),std::min(k,tam(a)-1));
    if (denso) {
        ++cnt.densos;
        cnt.pares+=cnt.produtos-inicio;
    }
    return r;
}
S quadrados(S a,int r) {
    exigir(r>0 && !(r&(r-1)),"potência fora do painel");
    for (;r>1;r/=2) a=a*a;
    return a;
}
I avaliar(const S& s) {
    I v=s[0];
    for (int i=1;i<tam(s);++i) v=mais(v,s[i]);
    return v;
}
S raiz(const S& e,I z0) {
    S z(N);
    z[0]=z0;
    const I u=inv(mais(z0,z0));
    for (int i=1;i<N;++i)
        z[i]=vezes(u,menos(ler(e,i),ponto(z,z,i,1,i-1)));
    return z;
}
S dividir(const S& a,const S& b) {
    S q(N);
    I u=inv(b[0]);
    for (int i=0;i<N;++i)
        q[i]=vezes(u,menos(ler(a,i),ponto(q,b,i,0,i-1)));
    return q;
}

struct Exemplo {
    int bits;
    I primo;
    int id;
    std::array<I,3> x,y;
};
struct Coluna {
    S x,l,e,w;
    std::array<S,2> y;
};
Coluna coluna(I u,I x,I y,const S& a1,const S& a6,I meio) {
    I v=inv(menos(1,u));
    I xi=vezes(u,vezes(v,v));
    I z0=vezes(vezes(xi,mais(1,u)),v);
    Coluna c;
    c.x={xi,menos(x,xi)};
    c.l=a1*c.x;
    c.e=c.l*c.l+4*(c.x*c.x*c.x+a6);
    S z=raiz(c.e,z0);
    c.y[0]=meio*(z-c.l);
    c.y[1]=S{0}-c.l-c.y[0];
    c.w=dividir(S{y}-c.y[1],z);
    return c;
}

// Conferência em S=1, sem levantar séries e sem usar o cancelamento.
I direto(const Exemplo& t,int r) {
    p=t.primo;
    const auto [x1,x2,x3]=t.x;
    const auto [y1,y2,y3]=t.y;
    I a=menos(x2,x1), b=menos(x3,x1);
    I u=mais(vezes(mais(y1,y1),mais(y2,y1)),vezes(3,vezes(vezes(x1,x1),a)));
    I w=mais(mais(y1,y3),vezes(vezes(b,menos(y2,y1)),inv(a)));
    return pot(vezes(u,vezes(w,w)),r);
}

std::vector<Exemplo> carregar(const char* arquivo) {
    std::ifstream in(arquivo);
    std::string s;
    std::getline(in,s);
    exigir(s=="bits,p,n,trio,x1,y1,x2,y2,x3,y3","cabeçalho inesperado");
    std::vector<Exemplo> painel;
    while (std::getline(in,s)) {
        std::replace(s.begin(),s.end(),',',' ');
        std::istringstream linha(s);
        I n;
        Exemplo t{};
        exigir(bool(linha>>t.bits>>t.primo>>n>>t.id) && t.primo>5 && t.primo<(1u<<30),"campo");
        p=t.primo;
        for (int i=0;i<3;++i) {
            I &x=t.x[i], &y=t.y[i];
            exigir(bool(linha>>x>>y) && x<p && y && y<p,"coordenadas");
            exigir(vezes(y,y)==mais(vezes(vezes(x,x),x),7),"ponto fora da curva");
        }
        exigir(t.bits==12+3*static_cast<int>(painel.size()/32),"painel fora de ordem");
        painel.push_back(t);
    }
    exigir(painel.size()==224,"quantidade de casos");
    return painel;
}

using Painel=std::vector<Exemplo>;
} // namespace
