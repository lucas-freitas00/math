// Determinantes confluentes em arcos formais sobre corpos pequenos.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int max_u = 22, max_k = 26, max_h = 10;
using Serie = std::array<int,max_k+1>;
using Matriz = std::array<std::array<Serie,max_u>,max_u>;
using Jato = std::array<int,max_k+max_h+1>;
using Vetor = std::array<int,3>;
struct Ponto { int x,y; };
struct Termo { int ordem, coef; };
struct Corpo {
    int p, a, b;  // y²=x³+ax+b
    int mod(int n) const { n %= p; return n<0 ? n+p : n; }
    int pot(int x, int n) const {
        int u=1;
        for (x=mod(x);n;n/=2,x=x*x%p) if (n%2) u=u*x%p;
        return u;
    }
    int inv(int x) const {
        if (!mod(x)) throw std::logic_error("divisão por zero");
        return pot(x,p-2);
    }
    std::vector<Ponto> pontos() const {
        if (p>1303 || !mod(4*a*a*a+27*b*b)) throw std::logic_error("modelo");
        std::vector<Ponto> r;
        for (int x=0;x<p;++x)
            for (int y=1;2*y<p;++y)
                if (!mod(y*y-(x*x%p)*x-a*x-b)) { r.push_back({x,y}); break; }
        return r;
    }
    // Primeiro termo do determinante ou {K+1,0} se o corte não basta.
    Termo determinante(Matriz& m, int u, int K) const {
        int k=K, num=1, den=1;
        for (int j=0;j<u;++j) {
            int d=k+1, r=j;
            for (int i=j;i<u;++i)
                for (int l=0;l<d;++l)
                    if (m[i][j][l]) { d=l; r=i; break; }
            if (d>k) return {K+1,0};
            k-=d;
            // Fator comum t^d da coluna j. O pivô passa a ser uma unidade.
            if (d) for (int i=j;i<u;++i)
                for (int l=0;l<=k;++l) m[i][j][l]=m[i][j][l+d];
            if (r!=j) { std::swap(m[j],m[r]); num=mod(-num); }
            const auto& piv=m[j][j];
            num=num*piv[0]%p;
            for (int i=j+1;i<u;++i) {
                const auto& f=m[i][j];
                if (std::all_of(f.begin(),f.begin()+k+1,[](int x){return x==0;})) continue;
                den=den*piv[0]%p;
                for (int l=j+1;l<u;++l) {
                    auto& alvo=m[i][l];
                    // Descer preserva os termos ainda usados na convolução.
                    for (int h=k;h>=0;--h) {
                        int soma=0;
                        for (int e=0;e<=h;++e)
                            soma+=piv[e]*alvo[h-e]-f[e]*m[j][l][h-e];
                        alvo[h]=mod(soma);
                    }
                }
            }
        }
        return {K-k,num*inv(den)%p};
    }
    // Coeficientes de 1, x, y, x², xy, ... em torno de um ponto com y não nulo.
    void bloco(Matriz& m,int linha,int u,Ponto pt,int v,int k) const {
        const int mult=std::abs(v), n=k+mult-1;
        if (!mult) return;
        if (n>max_k+max_h || mult>max_h+1) throw std::logic_error("jato");
        int x=pt.x, y=mod(v<0?-pt.y:pt.y);
        Jato Y{};
        Y[0]=y;
        int inverso=inv(2*y);
        for (int l=1;l<=n;++l) {
            int s=l==1?3*x*x+a:l==2?3*x:l==3?1:0;
            for (int i=1;i<l;++i) s-=Y[i]*Y[l-i];
            Y[l]=mod(s)*inverso%p;
        }
        std::array<Jato,max_u> f{};
        f[0][0]=1;
        if (u>2) f[2]=Y;
        for (int j=1;j<u;++j) {
            if (j==2) continue;
            const auto& prev=f[j==1?0:j-2];
            for (int l=0;l<=n;++l) f[j][l]=(x*prev[l]+(l?prev[l-1]:0))%p;
        }
        // [w^h]f(t+w) via Pascal, inclusive quando p divide h!.
        Jato binom{};
        binom[0]=1;
        for (int l=0;l<=n;++l) {
            for (int h=std::max(0,l-k);h<mult && h<=l;++h)
                for (int j=0;j<u;++j) m[linha+h][j][l-h]=binom[h]*f[j][l]%p;
            for (int i=std::min(l+1,mult-1);i>0;--i) binom[i]=(binom[i]+binom[i-1])%p;
        }
    }
    Termo medir(Ponto P,Ponto R,int sinal,Vetor v,int K) const {
        const auto [i,j,l]=v;
        int u=i+std::abs(j)+std::abs(l);
        if (i<=0 || !j || u>max_u || K>max_k) throw std::logic_error("limites");
        Matriz m{};
        bloco(m,0,u,P,i,0);
        bloco(m,i,u,{P.x,mod(sinal*P.y)},j,K);
        bloco(m,i+std::abs(j),u,R,l,0);
        return determinante(m,u,K);
    }
    // Converte o termo do determinante no de W para índices não negativos.
    Termo principal(Ponto P,Ponto R,Vetor v) const {
        const auto [i,j,l]=v;
        const auto [d,c]=medir(P,R,-1,v,2);
        if (!c || j<0 || l<0) throw std::logic_error("principal");
        int t=c*pot(2*P.y,i*(i-1)/2)%p*pot(-2*P.y,j*(j-1)/2)%p;
        t=t*pot(2*R.y,l*(l-1)/2)%p*inv(pot(R.x-P.x,(i+j)*l))%p;
        return {d-i*j,t};
    }
};

void testar(Corpo f) {
    auto pts=f.pontos();
    constexpr int amostras=12;
    if (pts.size()<2*amostras) throw std::logic_error("amostra");
    std::vector<Vetor> vetores;
    for (int i=1;i<=4;++i) for (int j=-4;j<=4;++j) if (j)
        for (int l=-4;l<=4;++l) vetores.push_back({i,j,l});
    for (int sinal : {-1,1}) {
        int maior=0, falhas=0;
        #pragma omp parallel for reduction(+:maior,falhas) schedule(dynamic,4)
        for (std::size_t id=0;id<vetores.size();++id) {
            const auto [i,j,l]=vetores[id];
            const int previsto=std::max(0,sinal*i*j)+(l==0 && i+sinal*j==0);
            int minimo=max_k+1;
            for (int h=0;h<amostras;++h) {
                const auto d=f.medir(pts[h],pts[h+amostras],sinal,vetores[id],previsto+1).ordem;
                minimo=std::min(minimo,d);
                if (d>previsto) ++maior;
            }
            if (minimo!=previsto) ++falhas;
        }
        if (falhas) throw std::logic_error("mínimo divergente");
        std::cout << "p=" << f.p << " sinal=" << sinal << " indices=" << vetores.size()
                  << " arcos=" << amostras*vetores.size() << " ordem_maior=" << maior
                  << " minimos_divergentes=" << falhas << '\n';
    }
    int total=0;
    for (int Y : {5,7,9,11}) for (int h=0;h<amostras;++h) {
        const auto P=pts[h], R=pts[h+amostras];
        const auto [i,a]=f.principal(P,R,{Y,Y,0});
        const auto [j,b]=f.principal(P,R,{6,5,1});
        const auto [l,c]=f.principal(P,R,{2,1,0});
        int m=Y*Y+33;
        int esperado=Y*f.pot(2*P.y,m)%f.p*f.inv(f.pot(P.x-R.x,5))%f.p;
        if (i+j+2*l!=-m || a*b%f.p*c%f.p*c%f.p!=esperado)
            throw std::logic_error("coeficiente principal na antidiagonal");
        ++total;
    }
    std::cout << "p=" << f.p << " polos_e_coeficientes=" << total << " OK\n";
}

void caracteristica_cinco(Corpo f, int esperado) {
    const auto pts=f.pontos();
    if (pts.empty()) throw std::logic_error("ordem em F5");
    for (auto P : pts) {
        const auto d=f.medir(P,P,-1,{5,5,0},26);
        if (d.ordem!=esperado) throw std::logic_error("multiplicidade em F5");
    }
    std::cout << "p=5 a=" << f.a << " b=" << f.b << " arcos=" << pts.size()
              << " ordem_det=" << esperado << " polo_W_55=" << 25-esperado << '\n';
}
} // namespace

int main() {
    for (Corpo f : {Corpo{101,1,1}, {103,0,7}, {257,2,3}, {1303,0,7}}) testar(f);
    caracteristica_cinco({5,1,1},5);
    caracteristica_cinco({5,0,1},25);
}
