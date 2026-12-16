// Uma aplicação linear sobre dados sintéticos. Sem entradas de usuário ou rede.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <span>
#include <string_view>
#include <vector>

using U = std::uint32_t;
using Z = std::uint64_t;
constexpr U p = 10007;
constexpr std::array graus{6u, 32u, 96u, 192u};
constexpr std::array lotes{1u, 13u, 128u, 1024u};
enum Modo { tabela, escalar, origem, derivada, referencia };
constexpr const char* nome[] = {"tabela","escalar","origem","derivada"};

struct Medida {
    Z valor = 0, extra = 0, referenciaD = 0, bytes = 0, preparo = 0, bases = 0, saidas = 0;
};
struct Esperados {
    std::array<U,1024> valor, origem, derivada;
};
template<bool contar> struct Campo {
    Z n = 0;
    U mul(U x, U y) {
        if constexpr (contar) ++n;
        return x*y % p;
    }
    U inv(U x) {
        if (x == 0) std::abort();
        U r = 1;
        for (U b=p-2; b; b >>= 1) {
            if (b & 1) r = mul(r,x);
            if (b > 1) x = mul(x,x);
        }
        return r;
    }
};
static U soma(U a, U b) { return a+b >= p ? a+b-p : a+b; }
static U sub(U a, U b) { return a >= b ? a-b : a+p-b; }
static U dado(U i, U j) {
    // Qualquer coluna de N amostras define um polinômio de grau < N.
    U z = i*2654435761u + j*2246822519u;
    z = (z ^ (z>>16))*3266489917u;
    return (z ^ (z>>13)) % p;
}

template<bool contar>
static Medida executar(U k, U m, Modo modo, Esperados* teste=nullptr) {
    const U l=k+1, n=2*k+3;
    const bool inteira = modo == tabela || modo == referencia;
    const bool comD = modo == derivada || modo == referencia;
    const bool comExtra = modo == origem || comD;
    Campo<contar> c;
    // Uma alocação. Os vetores de preparação são reutilizados como área de trabalho.
    std::vector<U> bloco(5*l + (comD ? l : 0) + (inteira ? l*m : m) + (comExtra ? m : 0));
    std::span<U> resto(bloco);
    auto reservar = [&](U q) {
        auto a=resto.first(q);
        resto=resto.subspan(q);
        return a;
    };
    auto P=reservar(l), t=reservar(l), w=reservar(l), aux=reservar(l), mu=reservar(l);
    auto dm=reservar(comD ? l : 0), A=reservar(inteira ? l*m : m);
    auto B=reservar(comExtra ? m : 0);
    if (!resto.empty()) std::abort();
    Medida out;
    out.bytes=bloco.size()*sizeof(U);
    P[0]=1;
    for (U x=1; x<=n; ++x) {
        for (U a=k; a>0; --a) P[a]=sub(P[a-1],c.mul(x,P[a]));
        P[0]=sub(0,c.mul(x,P[0]));
    }
    for (U a=0; a<=k; ++a) {
        w[a]=dado(23,a);
        t[a]=a==0 ? 0 : (a==1 ? p-1 : dado(97,a));
    }
    const U w0=w[0];
    // w guarda W(S)t(S)^a recortado. D(1)=1 nesta família sintética.
    for (U a=0; a<=k; ++a) {
        for (U i=0; i<=k; ++i) {
            mu[a]=soma(mu[a],w[i]);
            if (comD) dm[a]=soma(dm[a],c.mul(i,w[i]));
        }
        if (a==k) break;
        std::fill(aux.begin(),aux.end(),0u);
        for (U i=a; i<k; ++i)
            for (U j=1; j<=k-i; ++j)
                aux[i+j]=soma(aux[i+j],c.mul(w[i],t[j]));
        std::swap(w,aux);
    }
    out.preparo=c.n;
    auto L=aux;
    for (U x=1; x<=n; ++x) {
        Z antes=c.n;
        U den=1;
        for (U y=1; y<=n; ++y) if (x!=y) den=c.mul(den,sub(x,y));
        const U ix=c.inv(x), id=c.inv(den);
        U anterior=0;
        for (U a=0; a<=k; ++a) {
            anterior=c.mul(sub(anterior,P[a]),ix);
            L[a]=c.mul(anterior,id);
        }
        out.bases+=c.n-antes;
        U psi=0, psi2=0;
        if (!inteira) {
            for (U a=0; a<=k; ++a) {
                psi=soma(psi,c.mul(mu[a],L[a]));
                if (comD) psi2=soma(psi2,c.mul(dm[a],L[a]));
            }
            if (modo==origem) psi2=c.mul(w0,L[0]);
        }
        for (U j=0; j<m; ++j) {
            const U h=dado(x,j);
            if (inteira) {
                for (U a=0; a<=k; ++a)
                    A[j*l+a]=soma(A[j*l+a],c.mul(L[a],h));
            } else {
                A[j]=soma(A[j],c.mul(psi,h));
                if (comExtra) B[j]=soma(B[j],c.mul(psi2,h));
            }
        }
    }
    for (U j=0; j<m; ++j) {
        U y=0, dy=0, inicio=0;
        if (inteira) {
            for (U a=0; a<=k; ++a) {
                y=soma(y,c.mul(mu[a],A[j*l+a]));
                if (comD) dy=soma(dy,c.mul(dm[a],A[j*l+a]));
            }
            if (modo==referencia) inicio=c.mul(w0,A[j*l]);
        } else {
            y=A[j];
            if (modo==derivada) dy=B[j];
            if (modo==origem) inicio=B[j];
        }
        if constexpr (contar) {
            if (modo == referencia) {
                teste->valor[j]=y;
                teste->origem[j]=inicio;
                teste->derivada[j]=dy;
            } else if (teste->valor[j]!=y || (modo==origem && teste->origem[j]!=inicio) ||
                       (modo==derivada && teste->derivada[j]!=dy)) {
                std::abort();
            }
        }
        out.valor=out.valor*1000003+y;
        out.extra=out.extra*1000003+(modo==origem || modo==referencia ? inicio : dy);
        if (modo==referencia) B[j]=dy;
    }
    if (modo==referencia) {
        for (U z : B) out.referenciaD=out.referenciaD*1000003+z;
    }
    out.saidas=c.n-out.preparo-out.bases;
    return out;
}

static void conferir(const Medida& a, const Medida& ref, Modo modo) {
    if (a.valor!=ref.valor || (modo==origem && a.extra!=ref.extra) ||
        (modo==derivada && a.extra!=ref.referenciaD)) std::abort();
}

int main(int argc, char** argv) {
    if (argc==1) {
        std::array<Medida,64> dados{};
        #pragma omp parallel for schedule(dynamic)
        for (int i=0; i<16; ++i) {
            U k=graus[i/4], m=lotes[i%4];
            Esperados esperados{};
            auto ref=executar<true>(k,m,referencia,&esperados);
            for (int j=0; j<4; ++j) {
                auto& a=dados[4*i+j];
                a=executar<true>(k,m,Modo(j),&esperados);
                conferir(a,ref,Modo(j));
            }
        }
        std::cout << "K,M,metodo,preparo,bases,saidas,bytes,digest,controle\n";
        for (int i=0; i<64; ++i) {
            const auto& a=dados[i];
            std::cout << graus[i/16] << ',' << lotes[(i/4)%4] << ',' << nome[i%4] << ','
                      << a.preparo << ',' << a.bases << ',' << a.saidas << ',' << a.bytes
                      << ',' << a.valor << ',' << a.extra << '\n';
        }
        return 0;
    }
    if (argc!=2 || std::string_view(argv[1])!="--medir") return 2;
    using namespace std::chrono;
    std::cout << "K,M,rodada,posicao,metodo,repeticoes,total_ns\n";
    for (U k : graus) for (U m : lotes) {
        U vezes=std::clamp(500000u/(k*k*k/6+(2*k+3)*(k+m)),1u,400u);
        auto ref=executar<false>(k,m,referencia);
        for (int i=0; i<4; ++i) conferir(executar<false>(k,m,Modo(i)),ref,Modo(i));
        for (int r=0; r<12; ++r) for (int i=0; i<4; ++i) {
            Modo modo=Modo((r+(r/4==1 ? 4-i : i))%4);
            auto t0=steady_clock::now();
            for (U z=0; z<vezes; ++z) conferir(executar<false>(k,m,modo),ref,modo);
            auto ns=duration_cast<nanoseconds>(steady_clock::now()-t0).count();
            std::cout << k << ',' << m << ',' << r+1 << ',' << i+1 << ',' << nome[modo]
                      << ',' << vezes << ',' << ns << '\n';
        }
    }
}
