// Três representações de (U W²)^r e um controle com corte fixo.
// Núcleo denso sobre F_p[S] / (S^(K+1)), com p de até 30 bits.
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

enum Metodo { D, DELTA, P2, FIXO };
const std::array<const char*,4> nomes={"D","delta","P2","P2_controle"};
constexpr std::array<int,4> graus={38,10,8,10};
constexpr std::array<int,6> potencias={1,2,4,8,16,32};
struct Resultado {
    I valor, lider;
    int grau;
    U marca;
    Medidas custo;
};

Resultado calcular(const Exemplo& t, int r, Metodo forma) {
    const S a1{1,p-1}, a6{0,1,6};
    const I meio=inv(2);
    const auto c1=coluna(2,t.x[0],t.y[0],a1,a6,meio);
    const auto c2=coluna(3,t.x[1],t.y[1],a1,a6,meio);
    const auto c3=coluna(4,t.x[2],t.y[2],a1,a6,meio);
    const S delta=c2.x-c1.x, eta=c3.x-c1.x;
    const S H=c2.x+2*c1.x;
    const S xquad=3*(c1.x*c1.x);
    const bool reduzida=forma==P2 || forma==FIXO;
    std::array<S,8> v;
    for (int m=0;m<8;++m) {
        const S& y1=c1.y[m&1];
        const S& y2=c2.y[(m>>1)&1];
        const S& y3=c3.y[(m>>2)&1];
        const S M=y1+y2+c2.l, M3=y1+y3+c3.l;
        const S A=xquad-a1*y1;
        const S B=delta*M3+eta*(y2-y1);
        const S B2=B*B;
        if (reduzida) {
            const S Q=M*M3+eta*(A+delta*H);
            v[m]=quadrados(Q*Q-(a1*Q)*B-H*B2,r);
        } else {
            const S U=(2*y1+c1.l)*M+delta*A;
            v[m]=quadrados(U*B2,r);
        }
    }
    // A projeção se aplica ao produto inteiro. As ordenadas finais são fixas.
    int n=8;
    for (auto col : {&c1,&c2,&c3}) {
        n/=2;
        for (int j=0;j<n;++j)
            v[j]=v[2*j+1]+col->w*(v[2*j]-v[2*j+1]);
    }
    I fator=1;
    if (forma==D) {
        S R=c1.e*c2.e*c3.e*eta*(c3.x-c2.x);
        fator=vezes(avaliar(delta),avaliar(R));
        v[0]=v[0]*quadrados(R,2*r);
    } else if (forma==DELTA) {
        fator=avaliar(delta);
    }
    I valor=avaliar(v[0]);
    if (!reduzida) valor=vezes(valor,pot(inv(fator),2*r));
    int grau=tam(v[0])-1;
    while (grau>0 && v[0][grau]==0) --grau;
    U marca=0;
    for (int i=0;i<=grau;++i) marca=marca*1000003u+v[0][i];
    return {valor,v[0][grau],grau,marca,cnt};
}

Resultado rodar(const Exemplo& t,int r,Metodo forma) {
    exigir(cnt.atual==0,"série pendente");
    p=t.primo;
    N=graus[forma]*r+1;
    cnt={};
    auto z=calcular(t,r,forma);
    exigir(cnt.atual==0 && cnt.pares==cnt.densos*N*(N+1)/2,"contagem densa");
    return z;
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
using Lote=std::array<Resultado,32>;
Lote processar(const Painel& dados,int bloco,int r,Metodo f,int repeticoes) {
    Lote lote{};
    int erros=0;
    #pragma omp parallel for schedule(static) reduction(+:erros)
    for (int i=0;i<32;++i) {
        try {
            for (int j=0;j<repeticoes;++j) lote[i]=rodar(dados[32*bloco+i],r,f);
        } catch (const std::exception&) { ++erros; }
    }
    exigir(erros==0,"falha nas séries");
    return lote;
}

void verificar(const Painel& dados) {
    std::cout<<"bits,r,metodo,K,grau,casos,produtos,somas,inversoes,densas,pares,pico_bytes,selo_final,selo_serie,selo_lider\n";
    for (int b=0;b<7;++b) for (int r:potencias) {
        std::array<U,32> marcas{};
        for (Metodo f : {D,DELTA,P2,FIXO}) {
            auto lote=processar(dados,b,r,f,1);
            U saida=0, serie=0, lider=0, pico=0, mul=0, soma=0, invs=0, densas=0, pares=0;
            const int grau=(f==FIXO?8:graus[f])*r;
            for (int i=0;i<32;++i) {
                const auto& z=lote[i];
                exigir(z.grau==grau && z.valor==direto(dados[32*b+i],r),"grau ou valor incorreto");
                if (f==P2) marcas[i]=z.marca;
                if (f==FIXO) exigir(marcas[i]==z.marca,"corte de controle");
                const auto& m=z.custo;
                saida=saida*1000003u+z.valor;
                serie=serie*1000003u+z.marca;
                lider=lider*1000003u+z.lider;
                pico=std::max(pico,m.pico);
                mul+=m.produtos;
                soma+=m.somas;
                invs+=m.inversoes;
                densas+=m.densos;
                pares+=m.pares;
            }
            std::cout<<dados[b*32].bits<<','<<r<<','<<nomes[f]<<','<<graus[f]*r<<','<<grau
                     <<",32,"<<mul<<','<<soma<<','<<invs<<','<<densas<<','<<pares<<','<<pico
                     <<','<<saida<<','<<serie<<','<<lider<<'\n';
        }
    }
}

struct Celula { int b,r; Metodo f; };
void medir(const Painel& dados,int rodadas) {
    using Relogio=std::chrono::steady_clock;
    int equipe=0;
    #pragma omp parallel
    {
        #pragma omp single
        equipe=omp_get_num_threads();
    }
    std::vector<Celula> grade;
    for (int b=0;b<7;++b) for (int r:potencias)
        for (Metodo f:{D,DELTA,P2,FIXO}) grade.push_back({b,r,f});
    std::mt19937 gen(827663u);
    std::cout<<"threads,rodada,bits,r,metodo,lotes,ns,selo_final\n";
    for (int rodada=0;rodada<=rodadas;++rodada) {
        std::shuffle(grade.begin(),grade.end(),gen);
        for (auto [b,r,f] : grade) {
            // A rodada zero é aquecimento. Em lotes curtos há repetição interna.
            const int lotes=std::max(1,256/(graus[f]*r));
            auto inicio=Relogio::now();
            const auto lote=processar(dados,b,r,f,lotes);
            auto fim=Relogio::now();
            U marca=0;
            for (int i=0;i<32;++i) {
                exigir(lote[i].valor==direto(dados[b*32+i],r),"medição inválida");
                marca=marca*1000003u+lote[i].valor;
            }
            if (rodada) {
                auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(fim-inicio).count();
                std::cout<<equipe<<','<<rodada<<','<<dados[b*32].bits<<','<<r<<','<<nomes[f]
                         <<','<<lotes<<','<<ns<<','<<marca<<'\n';
            }
        }
    }
}

// Cada limite é uma previsão do modelo em modelo.md. A verificação instrumental
// abaixo não usa a fórmula de custo, só solicita os cortes vizinhos a calcular().
void limiares(const Painel& dados) {
    constexpr std::array<int,6> limites={8,18,36,74,151,304};
    std::cout<<"bits,r,ultimo_K,casos,economia_min,economia_max,excesso_min,excesso_max\n";
    for (int b=0;b<7;++b) for (int h=0;h<6;++h) {
        const int r=potencias[h], k=limites[h];
        std::array<U,32> economia{}, excesso{};
        int erros=0;
        #pragma omp parallel for schedule(static) reduction(+:erros)
        for (int i=0;i<32;++i) {
            try {
                const auto& t=dados[32*b+i];
                const auto ref=rodar(t,r,DELTA);
                const auto base=rodar(t,r,P2);
                exigir(ref.valor==direto(t,r),"referência do limiar");
                for (int j=0;j<=1;++j) {
                    N=k+1+j;
                    cnt={};
                    const auto z=calcular(t,r,FIXO);
                    exigir(cnt.atual==0 && z.grau==8*r && z.marca==base.marca &&
                            z.valor==ref.valor,"série do limiar");
                    const U antes=ref.custo.produtos, agora=z.custo.produtos;
                    if (j==0) {
                        exigir(antes>agora,"limite inferior");
                        economia[i]=antes-agora;
                    } else {
                        exigir(agora>antes,"limite superior");
                        excesso[i]=agora-antes;
                    }
                }
            } catch (const std::exception&) { ++erros; }
        }
        exigir(erros==0,"falha no teste do limiar");
        std::cout<<dados[b*32].bits<<','<<r<<','<<k<<",32";
        for (const auto& v : {economia,excesso}) {
            const auto [min,max]=std::minmax_element(v.begin(),v.end());
            std::cout<<','<<*min<<','<<*max;
        }
        std::cout<<'\n';
    }
}
} // namespace

int main(int argc,char** argv) {
    if (argc<2 || argc>3) return 2;
    try {
        const auto dados=carregar(argv[1]);
        if (argc==2) verificar(dados);
        else if (std::string(argv[2])=="--limiares") limiares(dados);
        else {
            int r=std::stoi(argv[2]);
            exigir(r>=1 && r<=21,"rodadas entre 1 e 21");
            medir(dados,r);
            struct rusage uso{};
            exigir(!getrusage(RUSAGE_SELF,&uso),"getrusage");
            std::cerr<<"ru_maxrss_kib="<<uso.ru_maxrss<<'\n';
        }
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
