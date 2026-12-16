"""Conformidade com os 19 vetores públicos fixos do BIP 340.

Teste didático de tempo variável. Nenhum segredo ou arquivo de entrada do usuário.
"""
import csv
from hashlib import sha256
from pathlib import Path
import sys


def exigir(condicao, motivo):
    if not condicao:
        raise ValueError(motivo)


def verificar_vetores():
    exigir(len(sys.argv) == 1, "O teste não recebe parâmetros.")
    dados = Path(__file__).with_name("bip0340.csv").read_bytes()
    lf = dados.replace(b"\r\n", b"\n")
    exigir(sha256(lf).hexdigest() ==
           "01c8cabba63b4c9b2f44c975902990086a4fe56eee9d265b187d1e2c1d98ccfb",
           "Arquivo de teste diferente dos vetores oficiais fixados.")
    exigir(sha256(lf.replace(b"\n", b"\r\n")).hexdigest() ==
           "34c9d1d9c3a88d524bc80778540dc43f8306ec249a7485293063c376db851c2d",
           "Falha ao reconstituir o arquivo original.")
    casos = list(csv.DictReader(lf.decode("ascii").splitlines()))
    exigir([int(c["index"]) for c in casos] == list(range(19)), "Índices inesperados.")

    # Constantes do BIP 340. None representa o ponto no infinito.
    p = 2**256 - 2**32 - 977
    n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
         0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)

    def soma(A, B):
        if A is None or B is None:
            return B if A is None else A
        x, y = A
        u, v = B
        if u == x:
            if (y+v) % p == 0:
                return None
            slope = 3*x*x*pow(2*y, -1, p) % p
        else:
            slope = (v-y)*pow(u-x, -1, p) % p
        X = (slope*slope-x-u) % p
        return X, (slope*(x-X)-y) % p

    def multiplo(k, A):
        T = None
        for bit in bin(k)[2:]:
            T = soma(T, T)
            if bit == "1":
                T = soma(T, A)
        return T

    def palavra(x):
        return x.to_bytes(32, "big")

    def hash_rotulado(nome, dados):
        rotulo = sha256(b"BIP0340/"+nome).digest()
        return int.from_bytes(sha256(rotulo+rotulo+dados).digest(), "big")

    def validar():
        # A verificação usa apenas pk, mensagem e assinatura da linha corrente.
        x = int.from_bytes(pk, "big")
        if x >= p:
            return "x_fora_do_corpo"
        c = (x**3+7) % p
        y = pow(c, (p+1)//4, p)
        if y*y % p != c:
            return "chave_fora_da_curva"
        P = (x, y if y % 2 == 0 else p-y)
        r, s = int.from_bytes(sig[:32], "big"), int.from_bytes(sig[32:], "big")
        if r >= p:
            return "r_fora_do_corpo"
        if s >= n:
            return "s_fora_da_ordem"
        e = hash_rotulado(b"challenge", sig[:32]+pk+msg) % n
        R = soma(multiplo(s, G), multiplo((-e) % n, P))
        if R is None:
            return "infinito"
        if R[1] % 2:
            return "ordenada_impar"
        return "aceita" if R[0] == r else "abscissa_divergente"

    exigir((G[1]**2-G[0]**3-7) % p == 0 and multiplo(n, G) is None,
           "Parâmetros da curva inconsistentes.")
    aceitas = identicas = 0
    for i, linha in enumerate(casos):
        pk, msg, sig = (bytes.fromhex(linha[k]) for k in ("public key", "message", "signature"))
        exigir(len(pk) == 32 and len(sig) == 64, f"Tamanho inválido no vetor {i}.")
        motivo = validar()
        ok = motivo == "aceita"
        exigir(ok == (linha["verification result"] == "TRUE"), f"Verificação divergiu em {i}.")
        aceitas += ok
        repetido = "-"
        if linha["secret key"]:
            # Apenas as constantes de teste públicas. Não há geração de segredo.
            d = int(linha["secret key"], 16)
            aux = bytes.fromhex(linha["aux_rand"])
            exigir(0 < d < n and len(aux) == 32, f"Entradas inválidas no vetor {i}.")
            P = multiplo(d, G)
            exigir(P is not None and palavra(P[0]) == pk, f"Chave divergente no vetor {i}.")
            if P[1] % 2:
                d = n-d
            t = palavra(d ^ hash_rotulado(b"aux", aux))
            k = hash_rotulado(b"nonce", t+pk+msg) % n
            R = multiplo(k, G)
            exigir(R is not None, f"Nonce nulo no vetor {i}.")
            if R[1] % 2:
                k = n-k
            r = palavra(R[0])
            e = hash_rotulado(b"challenge", r+pk+msg) % n
            exigir(r+palavra((k+d*e) % n) == sig, f"Assinatura divergente no vetor {i}.")
            identicas += 1
            repetido = "ok"
        print(f"vetor={i:02d} bytes={len(msg)} verificacao={motivo} chave_assinatura={repetido}")
    exigir((aceitas, identicas) == (9, 8), "Totais inesperados.")
    print(f"vetores={len(casos)} aceitas={aceitas} rejeitadas={len(casos)-aceitas} "
          f"chaves_e_assinaturas_identicas={identicas}")


if __name__ == "__main__":
    verificar_vetores()
