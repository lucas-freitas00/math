// Experimento finito de interpolação. Nenhuma entrada de curvas ou de rede.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <span>
#include <string_view>
#include <vector>

namespace {
using U = std::uint32_t;
using Z = std::uint64_t;
constexpr U p = 10007;

struct Caso { U k, n, m; };
struct Resultado {
    Z preparo{}, bases{}, amostras{}, saidas{}, bytes{}, digest{};
    std::vector<U> valores;  // Somente para conferência fora do cronômetro.
};

std::vector<Caso> casos() {
    std::vector<Caso> v;
    for (U k : {8u,16u,32u,64u,128u,256u}) {
        for (U n : {k+1,2*k+3,4*k+1}) {
            for (U m : {1u,13u,k}) v.push_back({k,n,m});
            if (k<=32) v.push_back({k,n,k*k});
        }
    }
    v.push_back({8,17,4096});
    v.push_back({8,18,4096});
    v.push_back({192,387,1024});
    return v;
}

U soma(U a, U b) { return a+b < p ? a+b : a+b-p; }
U menos(U a, U b) { return a>=b ? a-b : a+p-b; }

// Coeficientes não nulos gerados sob demanda. O transbordamento sem sinal
// módulo 2^32 faz parte da definição. Cada coluna tem grau exatamente N-1.
U coef(U j, U r) {
    U x = (j+11u)*2654435761u + (r+7u)*2246822519u;
    x = (x ^ (x>>16))*3266489917u;
    return 1u + (x ^ (x>>13)) % (p-1);
}

template<bool contar>
struct Campo {
    Z custo{};
    U mul(U a, U b) {
        if constexpr (contar) ++custo;
        return a*b%p;
    }
    U inv(U a) {
        if (a==0) std::abort();
        U y=1;
        for (U e=p-2; e; e>>=1) {
            if (e&1) y=mul(y,a);
            if (e>1) a=mul(a,a);
        }
        return y;
    }
};

template<bool contar, bool projecao>
Resultado executar(Caso caso) {
    auto [k,n,m] = caso;
    if (n<=k || n>=p || !k || !m) std::abort();
    Campo<contar> f;
    Resultado r;
    const U l=k+1;
    std::vector<U> bloco(5*l+(projecao ? m : l*m));
    r.bytes=bloco.size()*sizeof(U);
    std::span<U> area(bloco);
    auto vetor=[&](U i) { return area.subspan(i*l,l); };
    auto P=vetor(0), W=vetor(1), t=vetor(2), mu=vetor(3), aux=vetor(4);
    auto A=area.subspan(5*l);
    P[0]=1;
    for (U x=1; x<=n; ++x) {
        for (U i=k; i; --i) P[i]=menos(P[i-1],f.mul(x,P[i]));
        P[0]=menos(0,f.mul(x,P[0]));
    }
    // W=(1-S)^(-2), t=S W. A referência em Python usa coeficientes binomiais.
    for (U i=0; i<l; ++i) { W[i]=i+1; t[i]=i; }
    for (U a=0; a<l; ++a) {
        for (U v : W) mu[a]=soma(mu[a],v);
        if (a==k) break;
        std::fill(aux.begin(),aux.end(),0);
        for (U i=a; i<k; ++i)
            for (U b=1; b<=k-i; ++b)
                aux[i+b]=soma(aux[i+b],f.mul(W[i],t[b]));
        std::swap(W,aux);
    }
    r.preparo=f.custo;
    auto L=aux;
    for (U x=1; x<=n; ++x) {
        const Z ini=f.custo;
        U den=1;
        for (U y=1; y<=n; ++y) if (x!=y) den=f.mul(den,menos(x,y));
        const U ix=f.inv(x), id=f.inv(den);
        U v=0;
        for (U a=0; a<l; ++a) {
            v=f.mul(menos(v,P[a]),ix);
            L[a]=f.mul(v,id);
        }
        r.bases+=f.custo-ini;
        U peso=0;
        if constexpr (projecao)
            for (U a=0; a<l; ++a) peso=soma(peso,f.mul(mu[a],L[a]));
        for (U j=0; j<m; ++j) {
            // O custo do polinômio de entrada é idêntico nas duas rotas.
            const Z antes=f.custo;
            U y=coef(j,n-1);
            for (U i=n-1; i; --i) y=soma(f.mul(y,x),coef(j,i-1));
            r.amostras+=f.custo-antes;
            if constexpr (projecao) A[j]=soma(A[j],f.mul(peso,y));
            else for (U a=0; a<l; ++a) A[j*l+a]=soma(A[j*l+a],f.mul(L[a],y));
        }
    }
    for (U j=0; j<m; ++j) {
        U y=0;
        if constexpr (projecao) y=A[j];
        else for (U a=0; a<l; ++a) y=soma(y,f.mul(A[j*l+a],mu[a]));
        if constexpr (contar) r.valores.push_back(y);
        r.digest=1000003*r.digest+y;
    }
    r.saidas=f.custo-r.preparo-r.bases-r.amostras;
    return r;
}

void conferir() {
    const auto grade=casos();
    std::vector<std::array<Resultado,2>> linhas(grade.size());
    #pragma omp parallel for schedule(dynamic)
    for (std::size_t i=0; i<grade.size(); ++i) {
        auto& par=linhas[i];
        par[0]=executar<true,false>(grade[i]);
        par[1]=executar<true,true>(grade[i]);
        if (par[0].valores!=par[1].valores) std::abort();
    }
    std::cout << "K,N,M,rota,preparo,bases,amostras,saidas,bytes,digest,valores\n";
    for (std::size_t i=0; i<grade.size(); ++i) {
        auto [k,n,m]=grade[i];
        for (U s=0; s<2; ++s) {
            const auto& r=linhas[i][s];
            std::cout << k << ',' << n << ',' << m << ',' << (s?"escalar":"tabela")
                      << ',' << r.preparo << ',' << r.bases << ',' << r.amostras
                      << ',' << r.saidas << ',' << r.bytes << ',' << r.digest << ',';
            for (U j=0; j<m; ++j) std::cout << (j?" ":"") << r.valores[j];
            std::cout << '\n';
        }
    }
}

void medir() {
    using namespace std::chrono;
    std::cout << "K,N,M,rodada,posicao,rota,repeticoes,total_ns,digest\n";
    for (Caso c : std::array<Caso,5>{{{32,67,13},{128,259,1},{128,259,13},
                                      {128,259,128},{192,387,1024}}}) {
        auto [k,n,m]=c;
        const U reps=k==32 ? 40 : (m<=13 ? 3 : 1);
        const Z esperado=executar<false,false>(c).digest;
        if (esperado!=executar<false,true>(c).digest) std::abort();
        for (U r=0; r<10; ++r) for (U i=0; i<2; ++i) {
            const bool escalar=(r+i)%2==1;
            const auto t0=steady_clock::now();
            for (U j=0; j<reps; ++j) {
                Z y=escalar ? executar<false,true>(c).digest : executar<false,false>(c).digest;
                if (y!=esperado) std::abort();
            }
            auto dt=duration_cast<nanoseconds>(steady_clock::now()-t0).count();
            std::cout << k << ',' << n << ',' << m << ',' << r+1 << ',' << i+1 << ','
                      << (escalar?"escalar":"tabela") << ',' << reps << ',' << dt << ',' << esperado << '\n';
        }
    }
}
} // namespace

int main(int argc, char** argv) {
    if (argc==1) conferir();
    else if (argc==2 && std::string_view(argv[1])=="--medir") medir();
    else return 2;
}
