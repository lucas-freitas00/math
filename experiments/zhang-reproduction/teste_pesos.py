"""Verificação finita das identidades de Zhang, restrita a duas curvas de brinquedo.

Veja a seção 4 da primeira publicação e a proposição 3.2 da segunda.
A soma dos pesos aqui é direta. O código não implementa a rotina assintótica.
Usa somente a biblioteca padrão de Python. Nenhum dado externo é aceito.
"""
from functools import cache
from itertools import accumulate, product
from math import prod
from collections import Counter
import json

# y² + (r*x + a)*y = x³ + s*x², com base (0,0).
# p, r, s, a, cadeia de índices, cardinalidade e período esperados (só para controle).
EXEMPLOS = (
    (47, 44, 33, 28, (0, 3, 28, 53), 53, 53),
    (127, 70, 3, 1, (0, 1, 2, 37, 86, 135), 135, 45),
)


def exigir(teste, motivo):
    if not teste:
        raise AssertionError(motivo)


def avaliar_caso(dados):
    exigir(dados in EXEMPLOS, 'Somente as duas instâncias fixas são aceitas')
    p, r, s, a, cortes, tamanho, periodo_esperado = dados
    b2, b4, b6, b8 = r*r + 4*s, r*a, a*a, s*a*a
    delta = (-b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6) % p
    exigir(delta != 0, 'Curva singular')
    pontos = [(x, y) for x, y in product(range(p), repeat=2)
              if (y*y + (r*x + a)*y - (x+s)*x*x) % p == 0] + [None]
    exigir(len(pontos) == tamanho, 'Cardinalidade divergente')
    P = (0, 0)
    oposto = (0, -a % p)

    # Controle geométrico, separado da rede. A reta pela origem tem inclinação y/x.
    def avancar(U):
        if U is None:
            return P
        if U == oposto:
            return None
        x, y = U
        k = y*pow(x, -1, p) % p if x else 0
        u = (k*k + r*k - s - x) % p
        return u, (-(k+r)*u - a) % p

    def referencia():
        tabelado, U = {}, None
        for i in range(tamanho):
            exigir(U not in tabelado and U in pontos, 'Órbita inválida')
            tabelado[U] = i
            U = avancar(U)
            if U is None:
                return tabelado
        raise AssertionError('A base não retornou ao infinito')

    def ordem_do_alvo(Q):
        # Cálculo separado da ordem de Q pelo método geométrico.
        if Q is None:
            return 1
        x, y = Q
        u, v = Q
        for j in range(2, tamanho+1):
            if u == x:
                if (y + v + r*x + a) % p == 0:
                    return j
                k = (3*x*x+2*s*x-r*y)*pow(2*y+r*x+a, -1, p) % p
            else:
                k = (v-y)*pow(u-x, -1, p) % p
            u = (k*k + r*k - s - x - u) % p
            v = (-y - k*(u-x) - r*u - a) % p
        raise AssertionError('Falha na verificação da ordem de Q')

    # A rede recebe apenas as coordenadas de Q e os dados da curva.
    # Os valores de referência dos logaritmos são produzidos só depois dos testes.
    def montar_rede(Q):
        x, y = Q
        uma = (0, 1, a, s*a*a, a**4*(r*s-a))
        duas = (a*(-y-r*x-a), -x, 1, 1, a*y*pow(x*x, -1, p))

        @cache
        def W(i, j):
            if j < 0 or (j == 0 and i < 0):
                return -W(-i, -j) % p
            if j == 0 and i <= 4:
                return uma[i] % p
            if j == 1 and abs(i) <= 2:
                return duas[i+2] % p
            # Polarização de Ward com diferença pertencente às linhas iniciais.
            h = (j+1)//2
            if j % 2:
                k = i//2 if i >= 0 else -((-i)//2)
            else:
                k = (i+1)//2 if i % 2 else i//2+1
            u, v = i-k, j-h
            numerador = (W(k+1,h)*W(k-1,h)*W(u,v)**2
                         - W(u+1,v)*W(u-1,v)*W(k,h)**2)
            return numerador*pow(W(k-u, h-v), -1, p) % p

        # Avaliação homogênea dos polinômios de divisão. Não divide por W.
        # Para Z=0, os termos de maior grau dão o valor regularizado.
        def pequeno(b, i, j):
            X = -W(i+1,j)*W(i-1,j) % p
            Z = W(i,j)**2 % p
            F = (4*X**3+b2*X*X*Z+2*b4*X*Z**2+b6*Z**3) % p
            H3 = (3*X**4+b2*X**3*Z+3*b4*X**2*Z**2+3*b6*X*Z**3+b8*Z**4) % p
            H4 = (2*X**6+b2*X**5*Z+5*b4*X**4*Z**2+10*b6*X**3*Z**3
                  +10*b8*X**2*Z**4+(b2*b8-b4*b6)*X*Z**5+(b4*b8-b6*b6)*Z**6) % p
            H5 = (F**2*H4-H3**3) % p
            H7 = (H5*H3**3-F**2*H4**3) % p
            return {1: 1, 3: H3, 5: H5, 7: H7}[b]

        def peso(i, j):
            quadrados = [W(t*i+1, t*j)**2 % p for t in cortes]
            soma = 0
            for h, (u, v) in enumerate(zip(cortes, cortes[1:])):
                # Composição C_bc(w) = C_b(cw) C_c(w).
                fatores = {1:(1,),3:(3,),25:(5,5),35:(5,7),49:(7,7)}[v-u]
                C, z = 1, 1
                for fator in fatores:
                    C = C*pequeno(fator,z*i,z*j) % p
                    z *= fator
                exigir((W(i,j)*C - W(z*i,z*j)) % p == 0, 'Falha de composição')
                termo = C*W((u+v)*i+2,(u+v)*j)*prod(quadrados[:h]+quadrados[h+2:])
                soma = (soma+termo) % p
            return soma
        return peso

    alvos = [q for q in pontos if q not in (None, P, oposto)]
    pesos_periodo = montar_rede(alvos[0])
    retornos = [i for i in range(1, cortes[-1]+1) if pesos_periodo(i,0)]
    exigir(retornos, 'Sem período')
    periodo = retornos[0]
    exigir(retornos == list(range(periodo, cortes[-1]+1, periodo)), 'Retornos incorretos')

    # Avaliar os prefixos diretamente torna o custo linear no período, por alvo.
    # A etapa rápida dos artigos não é chamada neste teste finito.
    observados = {}
    amostra = {}
    for Q in alvos:
        peso = montar_rede(Q)
        linha = [peso(i,-1) for i in range(periodo)]
        pref = list(accumulate(linha, lambda a,b:(a+b)%p, initial=0))
        if p == 47 and Q == (26,43):
            amostra = dict(Q=Q, w17=linha[17], S17=pref[17], S18=pref[18])
        if pref[-1] == 0:
            resposta = None
        else:
            inicio, fim = 0, periodo
            while fim-inicio > 1:
                meio = (inicio+fim)//2
                if pref[meio]:
                    fim = meio
                else:
                    inicio = meio
            resposta = inicio
        observados[Q] = (resposta, [i for i,w in enumerate(linha) if w])
    tabela = referencia()
    exigir(len(tabela) == periodo == periodo_esperado, 'Ordem diferente da referência')
    for Q, (resposta, suporte) in observados.items():
        x = tabela.get(Q)
        exigir(resposta == x and suporte == ([] if x is None else [x]), (p,Q,resposta,x))
    especiais = {None:0, P:1, oposto:periodo-1}
    exigir(all(tabela[Q] == valor for Q,valor in especiais.items()), 'Casos especiais')
    ordens = {Q: ordem_do_alvo(Q) for Q in pontos}
    exigir(all(cortes[-1] % t == 0 for t in ordens.values()), 'Aniquilador inválido')
    fora = Counter(ordens[Q] for Q in pontos if Q not in tabela)
    if p == 47:
        exigir(amostra == dict(Q=(26,43), w17=9, S17=0, S18=9), 'Exemplo F47')
    if p == 127:
        exigir(fora == {45:48, 15:24, 9:12, 3:6}, 'Ordens de controle')
        exigir(ordens[(4,19)] == periodo and observados[(4,19)] == (None, []),
               'Exemplo de mesma ordem e subgrupo diferente')
        amostra = dict(Q=(4,19), ordem_Q=ordens[(4,19)], solucao=None)
    return dict(p=p, pontos=len(pontos), discriminante=delta, periodo=periodo,
                retornos=retornos, especiais=len(especiais), alvos_rede=len(alvos),
                pesos_de_alvo=len(alvos)*periodo,
                ordens_fora_do_subgrupo=dict(sorted(fora.items())),
                mesma_ordem_fora_do_subgrupo=fora[periodo],
                com_solucao_rede=sum(x is not None for x,_ in observados.values()),
                sem_solucao_rede=sum(x is None for x,_ in observados.values()),
                divergencias=0, **amostra)


if __name__ == '__main__':
    print(json.dumps([avaliar_caso(t) for t in EXEMPLOS], indent=2))
