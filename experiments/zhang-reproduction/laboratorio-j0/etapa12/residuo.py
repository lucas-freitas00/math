"""Cofator do erro de separar os dois fatores na projeção da etapa 6."""
from itertools import product
from math import prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from auditoria import anterior, anel, avaliar, jato, familia_anterior, ordem_em_um

# Contraprovas selecionadas impondo Q(0) = Q'(1) = 0, com Q não nulo.
EXTRAS = {
    101: ((3,75,17),(95,68,66)),
    257: ((9,215,155),(181,91,96)),
    103: ((11,77,55),(91,90,62)),
    1303: ((1,628,1142),(1102,131,399)),
}


def grau(v):
    return max((i for i,c in enumerate(v) if c), default=-1)


def conferir(p, aa, xs, destinos, extra):
    F = anel(p, anterior.K)
    S = F([0,1]+[0]*(anterior.K-1))
    a,b,c,d,e = aa
    A,B,C,D,G = 1+(a-1)*S,b*S,c*S,d*S,S+(e-1)*S**2
    X = [u*pow(1-u,-2,p)*(1-S)+x*S for u,x in zip((2,3,4),xs)]
    delta,eta = X[1]-X[0],X[2]-X[0]
    L = [A*x+C for x in X]
    N = [x**3+B*x*x+D*x+G for x in X]
    R = eta*(eta-delta)*prod(l*l+4*n for l,n in zip(L,N))
    divisor, expressoes, _ = anterior.quociente(p,aa,xs)
    assert grau(R) <= 14 and R[0] and sum(R)%p
    for ys in destinos:
        v1,v2,v3 = [n-l*y-y*y for l,n,y in zip(L,N,ys)]
        assert all(sum(v)%p == 0 for v in (v1,v2,v3))
        q = (eta-delta)*(L[1]+2*ys[1])*v1 - eta*(L[0]+2*ys[0])*v2
        u,_,dw,udw,_ = [F(anterior.projetar(p,f,ys)) for f in expressoes]
        E = u*dw-udw
        den = sum(anterior.projetar(p,divisor,ys))%p
        assert den and E == R*q and grau(q) <= 6 and 0 <= grau(E) <= 20
        assert sum(q)%p == 0 and any(avaliar(q,x,p) for x in range(2,8))
        if extra:
            # Oito ramos, novas coordenadas. Repassa também pela contração em nós.
            (_,serie,trio), = familia_anterior(p,aa,xs,ys)
            assert serie == E*pow(den,-1,p) and trio == (0,0,0)
            assert jato(q,p) == (0,0,0)
            # Divide Q por S(S-1)^2 de forma exata, em grau crescente.
            caixa = list(q[1:7])
            resto = []
            for j in range(4):
                v = caixa[j]
                resto.append(v)
                for h,t in enumerate((1,-2,1)):
                    caixa[j+h] = (caixa[j+h]-t*v)%p
            assert not any(caixa) and any(resto)
            assert any(avaliar(q,x,p) for x in range(2,6))
        print(p,int(extra),*xs,*ys,grau(E),grau(q),ordem_em_um(q,p),
              *jato(E,p),E[1],*q[:7],sep=",")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O")
    print("p,extra,x1,x2,x3,y1,y2,y3,grau_E,grau_Q,ordem_Q_1,E1,derivada1,E0,coef1_E,q0,q1,q2,q3,q4,q5,q6")
    for p,_,aa,xs in anterior.CASOS:
        pares = [(y,(-aa[0]*x-aa[2]-y)%p) for y,x in zip(anterior.ORDENADAS[p],xs)]
        conferir(p,aa,xs,product(*pares),False)
        xs,ys = EXTRAS[p]
        conferir(p,aa,xs,[ys],True)
