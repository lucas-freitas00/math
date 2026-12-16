"""Verifica uma obstrução de grau em três colunas com extremos sintéticos."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "etapa5"))
from series import anel, mudanca

CASOS = ((0, 1303, 0, 7, (1,2,5)), (1728, 101, 1, 0, (3,4,6)))


def abscissa(v, g, r, t):
    x = v*(1-v)**-2
    for i in range(1, len(t)):
        q = t**i
        x += i*q*(1-q)**-1*(v**i+v**(-i)-2)
    return g**2*x+r


def polinomio(p, a, b, caminhos, d):
    # Usa o dobro do limite previsto como guarda. Todos os graus são em S.
    F = anel(p, 24*d)
    S = F([0,1]+[0]*(24*d-1))
    c = (1-S)**2*pow(4, -1, p)
    x,y,z = [F(list(f)+[0]*(len(S)-len(f))) for f in caminhos]
    def curva(x):
        return x**3+c*x**2+a*S*x+S+(b-1)*S**2
    u,v,w = map(curva, (x,y,z))
    delta = (x-z)**2
    tangente = 3*y*y+2*c*y+a*S
    n = 4*v*(u+w+(2*y-x-z)*delta)-tangente**2*delta
    R = n*n-64*v*v*u*w
    assert delta[0] and v[0] and sum(R) % p
    indices = [i for i,e in enumerate(R) if e]
    return min(indices), max(indices)


def ensaio(j, p, a, b, alvos, h, movel, atraso=0):
    # Unidades prescritas em progressão geométrica, uma família móvel e uma fixa.
    k = h+3
    F = anel(p, k)
    S = F([0,1]+[0]*(k-1))
    g,r,t = mudanca((1-S,0*S,0*S,a*S,S+(b-1)*S**2),S,k)
    assert t[0] == 0 and t[1] == p-1
    caminhos, levantes = [], []
    for i,alvo in enumerate(alvos,1):
        assert pow(alvo**3+a*alvo+b,(p-1)//2,p) == 1
        V = (2+movel*S)**i
        X = abscissa(V,g,r,t)
        coefs = list(X[:h+1])+[(alvo-sum(X[:h+1])) % p]
        caminhos.append(coefs)
        meta = F(coefs+[0]*(k-h-1))
        assert sum(meta) % p == alvo
        u = V[0]
        jac = (1+u)*pow(1-u, -3, p) % p
        lift = F(u)
        for m in range(1,k+1):
            erro = meta-abscissa(lift,g,r,t)
            lift += erro[m]*pow(jac, -1, p)*S**m
        assert abscissa(lift,g,r,t) == meta and lift[:h+1] == V[:h+1]
        levantes.append(lift)
    assert len({f[0] for f in caminhos}) == 3
    erro = levantes[0]*levantes[2]-levantes[1]**2
    ordem = next(i for i,c in enumerate(erro) if c)
    d = max(2,h+1)
    inicio, grau = polinomio(p,a,b,caminhos,d)
    assert h < ordem == inicio <= grau <= 12*d
    assert ordem == h+1+atraso
    print(j,p,movel,h,d,ordem,inicio,grau,12*d,*alvos,atraso,sep=",")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Execute sem -O")
    print("j,p,movel,h,d,ordem_relacao,ordem_R,grau_R,limite,x0,x1,x2,atraso")
    for caso in CASOS:
        for movel in (0,1):
            for h in (0,1,2,3,4,5,6,7,8,9,10,11,15,23):
                ensaio(*caso,h,movel)
    # Testemunhas escolhidas por construção. Não entram no painel de 56 casos.
    for h, um, dois in [(1,(3,4,95),(6,33,29)), (3,(3,4,98),(7,94,9)),
                        (7,(3,4,65),(3,62,56))]:
        for atraso, alvos in enumerate((um, dois), 1):
            ensaio(1728,101,1,0,alvos,h,0,atraso)
