// Potências de séries truncadas em duas saídas da família sintética.
#include <optional>
#include "../cpp/duas_saidas.hpp"

namespace {
constexpr std::array nomes{"binaria","janela","otima","compacta"};
constexpr std::array planos{"oito","pares","quadrado","comum","projecao"};
enum Plano { OITO, PARES, QUADRADO, COMUM, PROJECAO };
constexpr int metodos=4, variantes=5, teto=87, setores=metodos*variantes;

struct Passo {
    int a,b;
    bool soltarA,soltarB;
};
struct Cadeia {
    std::vector<Passo> passos;
    int s=0,pico=0,quadrados=0;
};
using Tabela=std::array<std::array<Cadeia,metodos>,teto+1>;

Tabela carregar_cadeias(const char* otimas,const char* outras) {
    Tabela tab{};
    for (int origem:{0,1}) {
        std::ifstream arq(origem?outras:otimas);
        std::string linha;
        std::getline(arq,linha);
        exigir(linha==(origem?"s,metodo,passos,pico,pares":"s,passos,pico,pares"),"cabeçalho");
        while (std::getline(arq,linha)) {
            for (char& x:linha) if (x==',' || x==';' || x=='+') x=' ';
            std::istringstream in(linha);
            int s=0,n=0,pico=0;
            std::string nome="otima";
            in>>s;
            if (origem) in>>nome;
            in>>n>>pico;
            auto it=std::find(nomes.begin(),nomes.end(),nome);
            exigir(in && s>=1 && s<=teto && it!=nomes.end() && n>=0 && n<=16,"linha de cadeia");
            Cadeia& c=tab[s][it-nomes.begin()];
            exigir(!c.s,"duplicata");
            c.s=s; c.pico=pico;
            std::array<int,teto+1> indice{},ultimo{};
            indice.fill(-1);
            indice[1]=0;
            int topo=1;
            for (int i=1;i<=n;++i) {
                int a,b;
                exigir(bool(in>>a>>b) && a>0 && b>0 && a<=topo && b<=topo &&
                       a+b>topo && a+b<=s && indice[a]>=0 && indice[b]>=0,"dependência");
                topo=a+b;
                indice[topo]=i;
                ultimo[indice[a]]=ultimo[indice[b]]=i;
                c.passos.push_back({indice[a],indice[b],false,false});
                c.quadrados+=a==b;
            }
            std::string lixo;
            exigir(topo==s && !(in>>lixo),"expoente");
            int vivos=1,maximo=1;
            for (int i=1;i<=n;++i) {
                Passo& p=c.passos[i-1];
                p.soltarA=p.a!=0 && ultimo[p.a]==i;
                p.soltarB=p.b!=0 && p.a!=p.b && ultimo[p.b]==i;
                maximo=std::max(maximo,++vivos);
                vivos-=p.soltarA+p.soltarB;
            }
            exigir(vivos==(n?2:1) && maximo==pico,"pico de vetores");
        }
    }
    for (int s=1;s<=teto;++s) for (const auto& c:tab[s]) exigir(c.s==s,"cadeia ausente");
    return tab;
}

// Para cada coeficiente k, cada par i<j é multiplicado uma única vez.
// A duplicação da soma usa adição em 128 bits. A diagonal entra sem dobrar.
S quadrado_simetrico(const S& a) {
    exigir(tam(a)==N,"precisão da potência");
    S z(N);
    for (int k=0;k<N;++k) {
        int pares=(k+1)/2;
        Grande v=0;
        for (int i=0;i<pares;++i) v+=U(a[i])*a[k-i];
        v+=v;
        if (!(k&1)) v+=U(a[k/2])*a[k/2];
        cnt.produtos+=k/2+1;
        cnt.somas+=pares+(k>0 && !(k&1));
        z[k]=static_cast<I>(v%p);
    }
    return z;
}

// O chamador trata s=1 por referência, sem cópia da entrada.
S potencia(const S& u,const Cadeia& c,bool simetria) {
    exigir(c.s>1,"expoente unitário");
    std::array<S,17> v;
    int n=0;
    for (auto passo:c.passos) {
        const auto& a=passo.a ? v[passo.a]:u;
        const auto& b=passo.b ? v[passo.b]:u;
        v[++n]=simetria && passo.a==passo.b ? quadrado_simetrico(a) : a*b;
        if (passo.soltarA) S{}.swap(v[passo.a]);
        if (passo.soltarB) S{}.swap(v[passo.b]);
    }
    return std::move(v[n]);
}

// Coeficientes curtos de H_j = Φ₃(M₃^j) na base (1,Y₁).
struct Curtos {
    S J,C,D,C3,D3;
    Curtos(const Coluna& a,const Coluna& b,const S& a6,I y,int maior) {
        J=b.l+S{y};
        if (maior<2) return;
        const S R=b.x*b.x*b.x+a6-y*b.l-S{vezes(y,y)};
        const S n1=a.x*a.x*a.x+a6;
        C=J*J+R+n1;
        D=2*J-a.l;
        if (maior<3) return;
        C3=C*J+D*n1+R*b.l;
        D3=C+D*(J-a.l)+2*R;
    }
    S H(const S& y1,int j) const {
        if (j==1) return y1+J;
        return j==2? C+D*y1 : C3+D3*y1;
    }
};

S projetar_quatro(Ramos& z,const std::array<Coluna,3>& c) {
    for (int i=0;i<2;++i) z[i]=z[2*i+1]+c[0].w*(z[2*i]-z[2*i+1]);
    return z[1]+c[1].w*(z[0]-z[1]);
}

struct Resultado { U produtos,pico,invs; I alvo,outra; };
struct Referencia { std::vector<I> alvo,outra; };

void executar_ramos(const Exemplo& a,Caso c,const Cadeia& cad,Plano plano,Saida& saida) {
    N=c.f+1;
    const S a1{1,p-1}, a6{0,1,6};
    const I meio=inv(2);
    std::array<Coluna,3> col;
    for (I j=0;j<3;++j) col[j]=coluna(2+j,a.x[j],a.y[j],a1,a6,meio);
    const auto& [c1,c2,c3]=col;
    const S delta=c2.x-c1.x, eta=c3.x-c1.x;
    const S xquad=3*(c1.x*c1.x);
    const I inv0=inv(delta[0]);
    Ramos v,z;
    std::optional<Curtos> curtos;
    if (plano==PROJECAO) curtos.emplace(c1,c3,a6,a.y[2],c.t+c.e);
    for (int i=0;i<2;++i) {
        const auto& y1=c1.y[i];
        S ht,hprox;
        if (curtos) {
            ht=curtos->H(y1,c.t);
            if (c.e) hprox=curtos->H(y1,c.t+1);
        }
        for (int j=0;j<2;++j) {
            const auto& y2=c2.y[j];
            const int par=i+2*j;
            S u,d,us;
            for (int k=0;k<2;++k) {
                N=c.f+1;
                const int m=par+4*k;
                if (!k || plano<COMUM) {
                    const S M=y1+y2+c2.l;
                    const S A=xquad-a1*y1;
                    d=eta*(y2-y1);
                    u=(2*y1+c1.l)*M+delta*A;
                }
                const S M3=y1+c3.y[k]+c3.l;
                const S B=delta*M3+d;
                N=8*c.r+1;
                {
                    const auto w=dividir_linear(B,delta,inv0);
                    v[m]=quadrados(u*(w*w),c.r);
                }
                N=c.f+1;
                if (c.s>1 && (!k || plano==OITO)) us=potencia(u,cad,plano>=QUADRADO);
                const S& pot=c.s==1 ? u : us;
                if (curtos) {
                    if (k==0) z[par]=c.e ? pot*(delta*hprox+d*ht) : pot*ht;
                } else {
                    z[m]=pot*M3;
                    if (c.t==2) z[m]=z[m]*M3;
                    if (c.e) z[m]=z[m]*B;
                }
                if (plano==OITO) S{}.swap(us);
                if (plano<COMUM) { S{}.swap(u); S{}.swap(d); }
            }
        }
    }
    saida.alvo=projetar(v,col,8*c.r);
    N=c.f+1;
    saida.outra=curtos ? projetar_quatro(z,col) : projetar(z,col,c.f);
}

Resultado calcular(const Exemplo& a,Caso c,const Cadeia& cad,Plano plano,Referencia* ref=nullptr) {
    exigir(cnt.atual==0 && c.s==cad.s,"início");
    cnt={};
    p=a.primo;
    Resultado res{};
    {
        Saida saida;
        executar_ramos(a,c,cad,plano,saida);
        const auto& v=saida.alvo;
        const auto& w=saida.outra;
        res={cnt.produtos,cnt.pico,cnt.inversoes,avaliar(v),avaliar(w)};
        if (ref) {
            exigir(tam(v)==8*c.r+1 && tam(w)==c.f+1 && v.back() && w.back(),"grau");
            if (ref->alvo.empty()) {
                ref->alvo.assign(v.begin(),v.end());
                ref->outra.assign(w.begin(),w.end());
            } else {
                exigir(std::equal(v.begin(),v.end(),ref->alvo.begin(),ref->alvo.end()) &&
                       std::equal(w.begin(),w.end(),ref->outra.begin(),ref->outra.end()),"coeficientes");
            }
            exigir(res.alvo==direto(a,c.r) && res.outra==companheira(a,c),"valores finais");
        }
    }
    exigir(!cnt.atual,"série pendente");
    return res;
}

U selo(U z,Resultado x) {
    return (z*1000003+x.alvo)*1000003+x.outra;
}
void verificar(const Painel& dados,const Tabela& tab) {
    std::cout<<"r,f,s,t,e,metodo,plano,passos,quadraturas,pico_vetores,trios,produtos,inversoes,pico_bytes,selo\n";
    for (Caso c:painel_graus()) {
        std::array<std::array<Resultado,setores>,total> lote{};
        int erros=0;
        #pragma omp parallel for schedule(static) reduction(+:erros)
        for (int i=0;i<total;++i) {
            try {
                Referencia ref;
                for (int pl=0;pl<variantes;++pl) for (int j=0;j<metodos;++j)
                    lote[i][pl*metodos+j]=calcular(dados[i],c,tab[c.s][j],Plano(pl),&ref);
            } catch (const std::exception&) { ++erros; }
        }
        if (erros) std::cerr<<"r="<<c.r<<" f="<<c.f<<" erros="<<erros<<'\n';
        exigir(!erros,"conferência do lote");
        for (int pl=0;pl<variantes;++pl) for (int j=0;j<metodos;++j) {
            U prod=0,invs=0,pico=0,marca=0;
            for (const auto& linha:lote) {
                const auto& v=linha[pl*metodos+j];
                prod+=v.produtos;
                invs+=v.invs;
                pico=std::max(pico,v.pico);
                marca=selo(marca,v);
            }
            const auto& cad=tab[c.s][j];
            std::cout<<c.r<<','<<c.f<<','<<c.s<<','<<c.t<<','<<c.e<<','<<nomes[j]<<','
                     <<planos[pl]<<','<<cad.passos.size()<<','<<cad.quadrados<<','<<cad.pico
                     <<','<<total<<','<<prod<<','<<invs<<','<<pico<<','<<marca<<'\n';
        }
        std::cout.flush();
    }
}

struct Bloco { Caso c; int j; Plano plano; };

void medir(const Painel& dados,const Tabela& tab,unsigned semente) {
    using Tempo=std::chrono::steady_clock;
    std::vector<Bloco> grade;
    for (int f:{256,319,320,324}) for (int j=0;j<metodos;++j) for (int pl=0;pl<variantes;++pl)
        grade.push_back({Caso(32,f),j,Plano(pl)});
    int equipe=0;
    #pragma omp parallel
    {
        #pragma omp single
        equipe=omp_get_num_threads();
    }
    std::mt19937 gerador(semente);
    std::cout<<"semente,threads,rodada,r,f,metodo,plano,trios,ns,selo\n";
    for (int rodada=0;rodada<=7;++rodada) {
        std::shuffle(grade.begin(),grade.end(),gerador);
        for (auto [c,j,pl]:grade) {
            constexpr int n=28;
            std::array<Resultado,n> valores{};
            int erros=0;
            const auto& cad=tab[c.s][j];
            auto t=Tempo::now();
            #pragma omp parallel for schedule(static) reduction(+:erros)
            for (int i=0;i<n;++i) {
                try { valores[i]=calcular(dados[i*8],c,cad,pl); }
                catch (const std::exception&) { ++erros; }
            }
            const auto fim=Tempo::now();
            exigir(!erros,"erro de medição");
            U marca=0;
            for (int i=0;i<n;++i) {
                const auto& a=dados[i*8];
                exigir(valores[i].alvo==direto(a,c.r) && valores[i].outra==companheira(a,c),"tempo");
                marca=selo(marca,valores[i]);
            }
            if (rodada) std::cout<<semente<<','<<equipe<<','<<rodada<<','<<c.r<<','<<c.f<<','
                       <<nomes[j]<<','<<planos[pl]<<','<<n<<','
                       <<std::chrono::duration_cast<std::chrono::nanoseconds>(fim-t).count()<<','<<marca<<'\n';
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
        if (argc!=4 && argc!=5) return 2;
        const auto dados=carregar(argv[1]);
        const auto cadeias=carregar_cadeias(argv[2],argv[3]);
        if (argc==4) verificar(dados,cadeias);
        else if (std::string(argv[4])=="--medir-a") medir(dados,cadeias,1000416);
        else if (std::string(argv[4])=="--medir-b") medir(dados,cadeias,1000417);
        else return 2;
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
