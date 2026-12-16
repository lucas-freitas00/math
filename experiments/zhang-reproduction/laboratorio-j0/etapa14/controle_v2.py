"""Determinante de três linhas sobre a cúbica y²=x³+3 em F_11.

Sem argumento, calcula a referência e reproduz somente as expressões locais.
Com uma pasta contendo as duas fontes v2, exige seus hashes exatos e compara
as funções originais e variantes em memória com todas as linhas da tabela.
"""
import ast
from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import sys

P = 11
HASHES = {
    "famdet.py": "752fe84f849af3636fbe675078e07a2b53ed35e177abbdc8d2d86cc9ea9ab4b7",
    "theta_eval.py": "84408d61786ef2455dfb556dfd93b267788b1443fb2f79f7a213fccbe924ffa9",
}
MODOS = ("original", "divisao", "sinal", "ambos")


def exigir(ok, dado):
    if not ok:
        raise ValueError(dado)


def fonte(pasta, nome):
    b = (pasta/nome).read_bytes()
    exigir(sha256(b).hexdigest() == HASHES[nome], nome)
    return b.decode()


def funcoes(codigo, nomes, espaco):
    partes = [t for t in ast.parse(codigo).body
              if isinstance(t, (ast.FunctionDef, ast.ClassDef)) and t.name in nomes]
    exigir(len(partes) == len(nomes), nomes)
    exec(compile(ast.Module(body=partes, type_ignores=[]), "<v2>", "exec"), espaco)


def carregar(pasta):
    espaco = {}
    funcoes(fonte(pasta, "theta_eval.py"), {"S", "_c", "_one", "_zero"}, espaco)
    espaco["Sv_"] = espaco["S"]
    bruto = fonte(pasta, "famdet.py")
    funcoes(bruto, {"fam_det", "fam_W", "_det_laplace"}, espaco)
    metodos = {"fam_W": espaco["fam_W"]}
    for modo in MODOS:
        texto = bruto
        if modo in ("divisao", "ambos"):
            texto = texto.replace("b[dd]=acc*Zv*Zv.inv()*_c(sign,p,K)", "b[dd]=acc*Zv.inv()")
        if modo in ("sinal", "ambos"):
            texto = texto.replace("z=z*((-ep)*Zv).pow(h)", "z=z*(-Zv).pow(h)")
        funcoes(texto, {"fam_W3"}, espaco)
        metodos[modo] = espaco["fam_W3"]

    def executar(x, y, u, v, s, t):
        def c(a):
            return espaco["_c"](a, P, 0)
        d = dict(p=P, K=0, cols=[(x,y), (u,v)], xS=[c(x), c(u)],
                 br=[(None, None, [c(y), c(v)])],
                 A1=c(0), A2=c(0), A3=c(0), A4c=c(0), A6c=c(3))
        return {nome: f(d, 0, (2*s, t)).v[0] for nome, f in metodos.items()}
    return executar


def oraculo(x, y, u, v, s, t):
    # Resolver em F_11[w]/(w²) por enumeração. A linha repetida é a segunda.
    raizes = [b for b in range(P) if (2*s*y*b-3*x*x) % P == 0]
    exigir(len(raizes) == 1, raizes)
    rows = ((1, x, s*y), (0, 1, raizes[0]), (1, u, t*v))
    det = 0
    for a, b, c in permutations(range(3)):
        inv = (a>b)+(a>c)+(b>c)
        det += (-1)**inv*rows[0][a]*rows[1][b]*rows[2][c]
    den = (u-x)**2 if s == t else 1
    # Fórmula (3.5) para multiplicidades 2,1. Z usa a ordenada de entrada.
    return (-1)*s**8*t**3*(-s*2*y)*det*pow(den, -1, P) % P


def expressao(x, y, u, v, s, t, modo):
    z = 2*s*y
    b = 3*x*x*(pow(z, -1, P) if modo in ("divisao", "ambos") else s)
    sinal = 1 if modo in ("sinal", "ambos") else s
    det = t*v-s*y-(u-x)*b
    den_inv = pow(u-x, -2, P) if s*t > 0 else 1
    return t*sinal*z*det*den_inv % P


def ensaio(externo=None):
    pts = [(x, y) for x in range(P) for y in range(1, P) if (y*y-x**3-3) % P == 0]
    erros = Counter()
    n = 0
    print("s,t,referencia,original,divisao,sinal,ambos")
    for (x,y), (u,v) in permutations(pts, 2):
        if x == u:
            continue
        for s, t in product((1, -1), repeat=2):
            caso = (x,y,u,v,s,t)
            ref = oraculo(*caso)
            vals = {modo: expressao(*caso, modo) for modo in MODOS}
            if externo:
                medido = externo(*caso)
                exigir(medido == {"fam_W": ref, **vals}, (caso, medido, ref, vals))
            if caso[:4] == (1,2,0,5):
                print(s, t, ref, *vals.values(), sep=",")
            for modo, a in vals.items():
                erros[modo] += (a != ref)
            n += 1
    exigir(n == 320 and erros["ambos"] == 0, (n, erros))
    print(f"{n} casos, divergências por expressão")
    for modo in MODOS:
        print(modo, erros[modo])
    if externo:
        print("v2 conferida em memória, fam_W e as quatro expressões coincidem com a tabela")


if __name__ == "__main__":
    ensaio(carregar(Path(sys.argv[1])) if len(sys.argv) == 2 else None)
