// Pares de polinômios sobre o painel sintético da etapa 8.
#include "../cpp/series_truncadas.hpp"
#include <bit>
#include <set>

namespace {
enum Rota { DELTA, P2, SERIE };
enum Plano { UNIFORME, LOCAL, SEPARADO };
constexpr std::array rotas{DELTA,P2,SERIE};
constexpr std::array planos{UNIFORME,LOCAL,SEPARADO};
constexpr std::array nomeR{"delta","P2","serie"};
constexpr std::array nomeP{"uniforme","local","separado"};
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

S potencia(const S& a,int s) {
    S v=a;
    for (int i=int(std::bit_width(unsigned(s)))-2;i>=0;--i) {
        v=v*v;
        if (s&(1<<i)) v=v*a;
    }
    return v;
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

// Qualquer produto de séries usa no máximo os N primeiros coeficientes.
// Vetores de entrada mais longos podem ser lidos sem copiar o prefixo.
void calcular(const Exemplo& a,Caso c,Rota rota,int ka,int kc,Saida& saida) {
    const bool alvo=ka>=0, outra=kc>=0;
    const int K=std::max(ka,kc);
    N=K+1;
    const S a1{1,p-1}, a6{0,1,6};
    const I meio=inv(2);
    std::array<Coluna,3> col;
    for (I j=0;j<3;++j) col[j]=coluna(2+j,a.x[j],a.y[j],a1,a6,meio);
    const auto& [c1,c2,c3]=col;
    const S delta=c2.x-c1.x, eta=c3.x-c1.x;
    const S H=alvo && rota==P2 ? c2.x+2*c1.x : S{};
    const S xquad=3*(c1.x*c1.x);
    const I inv0=alvo && rota==SERIE ? inv(delta[0]) : 0;
    Ramos v,z;
    for (int m=0;m<8;++m) {
        N=K+1;
        const S& y1=c1.y[m&1];
        const S& y2=c2.y[(m>>1)&1];
        const S& y3=c3.y[(m>>2)&1];
        const S M=y1+y2+c2.l, M3=y1+y3+c3.l;
        const S A=xquad-a1*y1;
        // No bloco conjunto, A,B,U ficam disponíveis até o maior grau.
        const S B=alvo || c.e ? delta*M3+eta*(y2-y1) : S{};
        const S u=outra || rota!=P2 ? (2*y1+c1.l)*M+delta*A : S{};
        if (alvo) {
            N=ka+1;
            if (rota==P2) {
                const S Q=M*M3+eta*(A+delta*H);
                v[m]=quadrados(Q*Q-(a1*Q)*B-H*(B*B),c.r);
            } else if (rota==SERIE) {
                const S w=dividir_linear(B,delta,inv0);
                v[m]=quadrados(u*(w*w),c.r);
            } else {
                v[m]=quadrados(u*(B*B),c.r);
            }
        }
        if (outra) {
            N=kc+1;
            z[m]=potencia(u,c.s)*M3;
            if (c.t==2) z[m]=z[m]*M3;
            if (c.e) z[m]=z[m]*B;
        }
    }
    if (alvo) {
        saida.alvo=projetar(v,col,ka);
        saida.valor=avaliar(saida.alvo);
        if (rota==DELTA)
            saida.valor=vezes(saida.valor,pot(inv(avaliar(delta)),2*c.r));
    }
    if (outra) saida.outra=projetar(z,col,kc);
}

struct Medicao {
    U prod,somas,inversoes,pico;
    I valor,segundo;
};
struct Coef { std::vector<I> alvo,outra; };

void copiar(const S& a,int grau,std::vector<I>& v) {
    exigir(tam(a)>grau && a[grau]!=0,"grau inferior à previsão");
    exigir(std::all_of(a.begin()+grau+1,a.end(),[](I x){return x==0;}),"excesso de grau");
    v.assign(a.begin(),a.begin()+grau+1);
}

Medicao executar(const Exemplo& a,Caso c,Rota rota,Plano plano,Coef* conferir=nullptr) {
    exigir(cnt.atual==0,"série pendente");
    cnt={};
    p=a.primo;
    Medicao dados{};
    {
        Saida v;
        const int g=(rota==DELTA?10:8)*c.r;
        const int k=std::max(g,c.f);
        if (plano==SEPARADO) {
            calcular(a,c,rota,g,-1,v);
            calcular(a,c,rota,-1,c.f,v);
        } else if (plano==LOCAL) calcular(a,c,rota,g,c.f,v);
        else calcular(a,c,rota,k,k,v);
        const I segundo=avaliar(v.outra);
        dados={cnt.produtos,cnt.somas,cnt.inversoes,cnt.pico,v.valor,segundo};
        if (conferir) {
            copiar(v.alvo,g,conferir->alvo);
            copiar(v.outra,c.f,conferir->outra);
        }
    }
    exigir(!cnt.atual,"alocação pendente");
    return dados;
}

I avaliar_em(const std::vector<I>& f,I x) {
    I v=0;
    for (auto i=f.rbegin();i!=f.rend();++i) v=mais(vezes(v,x),*i);
    return v;
}

// Identidade nas listas completas de coeficientes, sem o truncamento do ensaio.
void conferir_par(const Exemplo& a,Caso c,const Coef& bruto,const Coef& simples) {
    p=a.primo;
    const I d0=menos(vezes(3,inv(4)),2);
    const I d1=menos(menos(a.x[1],a.x[0]),d0);
    exigir(d0 && d1,"delta degenerada");
    auto q=simples.alvo;
    for (int j=0;j<2*c.r;++j) {
        q.push_back(0);
        for (int i=int(q.size())-1;i>0;--i)
            q[i]=mais(vezes(q[i],d0),vezes(q[i-1],d1));
        q[0]=vezes(q[0],d0);
    }
    exigir(q==bruto.alvo,"identidade de polinômios");
}

I companheira(const Exemplo& a,Caso c) {
    const auto [x1,x2,x3]=a.x;
    const auto [y1,y2,y3]=a.y;
    I u=mais(vezes(mais(y1,y1),mais(y1,y2)),vezes(vezes(3,vezes(x1,x1)),menos(x2,x1)));
    I B=mais(vezes(menos(x2,x1),mais(y1,y3)),vezes(menos(x3,x1),menos(y2,y1)));
    return vezes(vezes(pot(u,c.s),pot(mais(y1,y3),c.t)),pot(B,c.e));
}

struct Controle {
    std::array<Medicao,9> med;
    I amostra1,amostra2;
};

Controle testar(const Exemplo& a,Caso c) {
    Controle out{};
    Coef bruto,simples;
    for (auto r:rotas) for (auto plano:planos) {
        Coef atual;
        const auto v=executar(a,c,r,plano,&atual);
        exigir(v.valor==direto(a,c.r) && v.segundo==companheira(a,c),"valor em S=1");
        out.med[3*r+plano]=v;
        if (r==DELTA && plano==UNIFORME) bruto=atual;
        if (r==P2 && plano==UNIFORME) simples=atual;
        exigir(atual.outra==bruto.outra,"segunda saída diverge");
        exigir(atual.alvo==(r==DELTA?bruto:simples).alvo,"primeira saída diverge");
    }
    conferir_par(a,c,bruto,simples);
    // Ponto suplementar, em geral sem ordenadas no corpo de base.
    I x=2+(a.x[0]+a.x[2])%(p-2);
    out.amostra1=avaliar_em(bruto.alvo,x);
    out.amostra2=avaliar_em(bruto.outra,x);
    return out;
}

void verificar(const Painel& painel) {
    std::cout<<"r,f,s,t,e,rota,plano,trios,produtos,somas,inversoes,pico_bytes,selo_numerador,selo_companheira\n";
    for (Caso c:painel_graus()) {
        std::array<Controle,total> lote{};
        int erros=0;
        #pragma omp parallel for schedule(static) reduction(+:erros)
        for (int i=0;i<total;++i) {
            try { lote[i]=testar(painel[i],c); }
            catch (const std::exception&) { ++erros; }
        }
        exigir(!erros,"falha no bloco de conferência");
        for (Rota r:rotas) for (Plano pl:planos) {
            U prod=0,soma=0,invs=0,pico=0,s1=0,s2=0;
            for (const auto& l:lote) {
                const auto& v=l.med[3*r+pl];
                prod+=v.prod;
                soma+=v.somas;
                invs+=v.inversoes;
                pico=std::max(pico,v.pico);
                s1=s1*1000003+l.amostra1;
                s2=s2*1000003+l.amostra2;
            }
            std::cout<<c.r<<','<<c.f<<','<<c.s<<','<<c.t<<','<<c.e<<','<<nomeR[r]<<','
                     <<nomeP[pl]<<','<<total<<','<<prod<<','<<soma<<','<<invs<<','<<pico
                     <<','<<s1<<','<<s2<<'\n';
        }
        std::cout.flush();
    }
}

struct Item { Caso c; Rota r; Plano pl; };

void medir(const Painel& painel) {
    using Tempo=std::chrono::steady_clock;
    std::vector<Item> grade;
    for (int f:{256,305,320,352}) for (Rota r:rotas) for (Plano pl:planos)
        grade.push_back({Caso(32,f),r,pl});
    int equipe=0;
    #pragma omp parallel
    {
        #pragma omp single
        equipe=omp_get_num_threads();
    }
    std::mt19937 gerador(900416);
    std::cout<<"threads,rodada,r,f,rota,plano,trios,ns,selo\n";
    for (int j=0;j<=7;++j) {
        std::shuffle(grade.begin(),grade.end(),gerador);
        for (auto [c,r,pl]:grade) {
            // Os primeiros dois trios de cada um dos 28 campos.
            constexpr int n=56;
            std::array<Medicao,n> tab{};
            int erros=0;
            auto inicio=Tempo::now();
            #pragma omp parallel for schedule(static) reduction(+:erros)
            for (int i=0;i<n;++i) {
                try { tab[i]=executar(painel[8*(i/2)+(i%2)],c,r,pl); }
                catch (const std::exception&) { ++erros; }
            }
            auto fim=Tempo::now();
            exigir(!erros,"falha nas medições");
            U selo=0;
            for (int i=0;i<n;++i) {
                const auto& a=painel[8*(i/2)+(i%2)];
                exigir(tab[i].valor==direto(a,c.r) && tab[i].segundo==companheira(a,c),"medição");
                selo=(selo*1000003+tab[i].valor)*1000003+tab[i].segundo;
            }
            if (j) std::cout<<equipe<<','<<j<<','<<c.r<<','<<c.f<<','<<nomeR[r]<<','
                            <<nomeP[pl]<<','<<n<<','
                            <<std::chrono::duration_cast<std::chrono::nanoseconds>(fim-inicio).count()
                            <<','<<selo<<'\n';
        }
        std::cout.flush();
    }
    struct rusage uso{};
    exigir(!getrusage(RUSAGE_SELF,&uso),"getrusage");
    std::cerr<<"ru_maxrss_kib="<<uso.ru_maxrss<<'\n';
}
} // namespace

int main(int argc,char** argv) {
    try {
        if (argc<2 || argc>3) return 2;
        const auto dados=carregar(argv[1]);
        if (argc==2) verificar(dados);
        else if (std::string(argv[2])=="--medir") medir(dados);
        else return 2;
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
