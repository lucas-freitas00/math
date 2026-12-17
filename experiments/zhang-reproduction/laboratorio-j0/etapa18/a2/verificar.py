"""Ensaios de séries e polinômios sobre Q, Q x Q e os números duais."""
from fractions import Fraction as F
from math import factorial

# Os coeficientes estão em ordem crescente de grau.
def produto(*fatores):
    p = [1]
    for f in fatores:
        r = [0] * (len(p) + len(f) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(f):
                r[i+j] += x*y
        p = r
    return p


def avaliar(p, x):
    v = 0
    for c in reversed(p):
        v = v*x + c
    return v


def interpolar(valores, ordem=0):
    """Newton em 1,...,n, dividindo por t^ordem antes de interpolar."""
    f = [F(y, x**ordem) for x, y in enumerate(valores, start=1)]
    p = [0] * (ordem + len(f))
    base = [0]*ordem + [1]
    for k in range(len(f)):
        for i, c in enumerate(base):
            p[i] += c*f[0]/F(factorial(k))
        base = produto(base, [-k-1, 1])
        f = [b-a for a, b in zip(f, f[1:])]
    return p


def ramo(a, k=3):
    inverso = [a**i for i in range(k+1)]
    return produto([0, 1, 0, 1], [1, -a], inverso, inverso)


def amostras(a, n):
    # Valores do representante sem recorrer aos coeficientes expandidos.
    return [(x+x**3)*(1-a*x)*(1+a*x+(a*x)**2+(a*x)**3)**2
            for x in range(1, n+1)]


def traco(ramos, inicio=2):
    return tuple(sum(p[i] for p in ramos) for i in (inicio, inicio+1))


def exemplo():
    originais = [ramo(a) for a in (1, 2)]
    assert all(len(p) == 11 and p[10] and p[0] == 0 for p in originais)
    assert [amostras(a, 1)[0] for a in (1, 2)] == [0, -450]
    # Referência independente para (t+t³)/(1-at), até grau 3.
    alvo = [[0, 1, a, a*a+1] for a in (1, 2)]
    for n, ordem in ((11, 0), (10, 1)):
        ramos = [interpolar(amostras(a, n), ordem) for a in (1, 2)]
        assert ramos == originais and [p[:4] for p in ramos] == alvo
        assert traco(ramos) == (3, 7)
        print(f'OK {n} nós, ordem conhecida {ordem}, traço (3, 7)')
    curtos = [interpolar(amostras(a, 4)) for a in (1, 2)]
    erro = traco(curtos)
    assert erro == (129694800, -22425850)
    print('CONTROLE 4 nós, traço', tuple(map(int, erro)))
    assert [ramo(a, 2)[:4] for a in (1, 2)] == alvo
    assert traco([ramo(a, 1) for a in (1, 2)]) == (3, -3)
    assert traco([p[:3]+[0] for p in originais]) == (3, 0)
    assert traco(originais, 3) == (7, 12)
    assert traco([p[:4]+[0] for p in originais], 3) == (7, 0)
    print('CONTROLES bases até 1 (3, -3), produto até 2 (3, 0), polo (7, 12) → (7, 0)')


def fibra_dupla():
    # a = 1 + e, e² = 0. A coordenada de e é a derivada em a = 1.
    derivadas = []
    for x in range(1, 12):
        r = 1 + x + x*x + x**3
        dr = x + 2*x*x + 3*x**3
        derivadas.append((x+x**3)*(-x*r*r + 2*(1-x)*r*dr))
    valores = amostras(1, 11)
    assert (valores[0], derivadas[0]) == (0, -32)
    p, dp = interpolar(valores), interpolar(derivadas)
    assert list(zip(p[:4], dp[:4])) == [(0, 0), (1, 0), (1, 1), (2, 2)]
    # Matriz de multiplicação por u+ve na base 1,e.
    def matriz(u, v):
        return ((u, 0), (v, u))
    bloco = [matriz(p[i], dp[i]) for i in (2, 3)]
    assert tuple(m[0][0]+m[1][1] for m in bloco) == (2, 4)
    assert tuple(p[2:4]) == (1, 2)
    print('OK fibra dupla, primeiro valor −32ε, traço (2, 4), ponto simples (1, 2)')


def colisao():
    # h = t*(t-1)...(t-9). Certificado inteiro de 7! h no espaço
    # gerado pelos 16 produtos com deslocamentos 1,3 e a = 1,...,8.
    h = produto([0, 1], *([-x, 1] for x in range(1, 10)))
    nos = range(1, 9)
    esquerda, direita = [0]*11, [0]*11
    for deslocamento in (1, 3):
        # Usamos o deslocamento 1 para graus 1..8 e o 3 para 9..10.
        momentos = [(1 if i < 4 else -1)*h[i+deslocamento]
                    if deslocamento == 1 or i >= 6 else 0 for i in range(8)]
        for a in nos:
            numerador = produto(*([-b, 1] for b in nos if b != a))
            denominador = avaliar(numerador, a)
            assert factorial(7) % denominador == 0
            peso = (factorial(7)//denominador)*sum(
                u*v for u, v in zip(numerador, momentos))
            inverso = [1, a, a*a, a**3]
            p = produto([0]*deslocamento+[1], [1, -a], inverso, inverso)
            for i, c in enumerate(p):
                esquerda[i] += (1 + max(peso, 0))*c
                direita[i] += (1 + max(-peso, 0))*c
    assert all(p[0] == 0 and p[1] > 0 and p[10] < 0 for p in (esquerda, direita))
    assert all(avaliar(esquerda, x) == avaliar(direita, x) for x in range(1, 10))
    assert all(esquerda[i] != direita[i] for i in (2, 3))
    certificado = [u-v for u, v in zip(esquerda, direita)]
    assert certificado == [factorial(7)*c for c in h]
    assert all(avaliar(h, x) == 0 for x in range(1, 10))
    assert avaliar(h, 10) == factorial(10) and all(h[1:])
    assert h[2:4] == [1026576, -1172700]
    print('CONTROLE h e zero coincidem em 1…9, coeficientes de h em 2 e 3', tuple(h[2:4]))
    print('OK 7! h é a diferença de duas somas de 16 produtos com pesos inteiros positivos')


def grade():
    # Coeficientes binomiais generalizados contra interpolação dos produtos.
    total = 0
    for k in range(1, 5):
        for a in (-1, F(1, 2), 1, 2):
            for q in range(-2, 3):
                j = 3
                grau = 1 + q+j + k*j
                valores = []
                for x in range(1, grau+2):
                    inverso = sum((a*x)**i for i in range(k+1))
                    valores.append(x*(1-a*x)**(q+j)*inverso**j)
                p = interpolar(valores)
                referencia = [0, 1]
                for i in range(1, k):
                    referencia.append(referencia[-1]*(-a)*F(q-i+1, i))
                assert p[:k+1] == referencia, (k, a, q)
                total += 1
    print(f'OK {total} casos com expoentes de -2 a 2 e ordens de 1 a 4')


if __name__ == '__main__':
    exemplo()
    fibra_dupla()
    colisao()
    grade()
