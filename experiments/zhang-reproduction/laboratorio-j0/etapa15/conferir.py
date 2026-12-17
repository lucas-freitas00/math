"""Parâmetros públicos, cotas e testes de precisão em anéis de inteiros."""
from csv import DictReader
from hashlib import sha1
from math import factorial, gcd, isqrt, prod
from pathlib import Path
import re
from runpy import run_path
import sys

AQUI = Path(__file__).resolve().parent
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
L = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


def exigir(ok, *msg):
    if not ok:
        raise ValueError(msg)


def fontes(raiz):
    arquivos = {}
    with (AQUI / "fontes.csv").open(encoding="ascii", newline="") as f:
        for linha in DictReader(f):
            repo, nome = linha["repo"], linha["path"]
            arquivo = raiz / repo / nome
            b = arquivo.read_bytes()
            h = sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
            exigir(h == linha["blob"], "blob divergente", repo, nome, h)
            arquivos[repo, nome] = b.decode("utf-8").splitlines()
            print(repo, nome, h)
    bib = "bitcoin/bips"
    sec = "bitcoin-core/secp256k1"
    core = "bitcoin/bitcoin"
    spec = arquivos[bib, "bip-0340.mediawiki"]
    exigir(f"0x{P:X}" in spec[97] and f"0x{L:X}" in spec[98], "p e n")
    exigir("x<sup>3</sup> + 7" in spec[99] and "y mod 2 = 0" in spec[118], "curva")
    exigir("key path spending" in arquivos[bib, "bip-0341.mediawiki"][63], "BIP 341")
    limbs = arquivos[sec, "src/scalar_4x64_impl.h"][15:19]
    ordem = sum(int(re.search("0x([A-F0-9]+)ULL", linha)[1], 16) << (64*i)
                for i, linha in enumerate(limbs))
    exigir(ordem == L, "ordem em quatro palavras")
    for tab in (arquivos[sec, "src/group_impl.h"], arquivos[core, "src/secp256k1/src/group_impl.h"]):
        exigir("SECP256K1_B 7" in tab[72] and "cofactor 1" in tab[984], "parâmetros")
    extra = arquivos[sec, "src/modules/extrakeys/main_impl.h"]
    exigir("ge_set_xo_var(&pk, &x, 0)" in extra[40] and "correct_subgroup" in extra[43], "ponto")
    chave = arquivos[core, "src/pubkey.cpp"]
    exigir("xonly_pubkey_parse" in chave[239] and "schnorrsig_verify" in chave[240], "Schnorr")
    exigir("CheckSchnorrSignature" in arquivos[core, "src/script/interpreter.cpp"][1984], "Core")
    print("Oito blobs e trechos conferidos. A checagem de código é estática.")


def cotas():
    # Reutilizar somente a conferência dos certificados de primalidade anteriores.
    pasta = AQUI.parent / "bitcoin"
    conhecidos = run_path(str(pasta / "conferir.py"))["certificados"](pasta / "pratt.csv")
    exigir(P in conhecidos and L in conhecidos and P != L and L > 3, "hipóteses")
    exigir(L.bit_length() == P.bit_length() == 256, "tamanhos")
    print("p e ordem primos distintos, ambos com 256 bits. Certificados:", len(conhecidos))
    # Definições exatas do fonte fourfold.tex §§1.3, 2 e 5.3.
    n = 3+(L-1).bit_length()
    a = isqrt(n-1)+1
    lam = (n-1).bit_length()
    d = isqrt((4*n-1)//lam)+1
    g = (a+d-1)//d
    b = (1 << (2*((n+2*a-1)//(2*a))))+1
    y = b**g
    exigir((d-1)**2*lam < 4*n <= d*d*lam and y**d >= b**a > 2**n, "tetos")
    termo2 = y**4*n**d
    exigir(2**216 < termo2 < 2**218, "parcela")
    print("n a ceil(log2 n) d g B Y:", n, a, lam, d, g, b, y)
    print("Parcela sem D_*: 2^108 < Y^2 n^(d/2) < 2^109")
    delta = factorial(4)*4**4
    j = 4*(delta+49+4+5)
    m = factorial(4)*j**4 + 1  # limite aritmético, sem pressupor que seja primo
    inferior = (m**8-m**7)**8
    produto = prod(m**8-m**i for i in range(8))
    exigir(2**4030 < inferior < produto < 2**4031, "bases")
    print("delta Jmax m_min:", delta, j, m)
    print("Piso para o número de marcações:", inferior.bit_length(), "bits,", len(str(inferior)), "dígitos")
    det = 51*(51*51-1) - (51-1) + (1-51)
    r = 4**12 * det**4
    exigir(det == 50**2*53 and 2**184 < r*r < 2**185, "menor")
    print("Ordens dos menores:", 8**8, r)
    print("Entradas de um menor denso de ordem maior:", r*r)


def precisao():
    # Em Z, dois fatores D = v p^e. Testar as classes e perturbar a
    # representação intermediária por múltiplos da precisão permitida.
    ensaios = 0
    for p in (2, 3, 5, 7, 11):
        for e in range(5):
            for v in range(1, 9):
                if gcd(p, v) != 1:
                    continue
                h = p**e
                alto, meio = p*h*h, p*h
                exigir(((v*h)**2) % (alto//p) == 0 and ((v*h)**2) % alto != 0, p, e, v)
                for x in range(-2*p, 2*p+1):
                    z = ((v*h)**2*x) % alto
                    y = (z//h * pow(v, -1, meio)) % meio
                    for k in (-2, -1, 0, 1, 2):
                        t = y+k*meio
                        exigir(z % h == t % h == 0, "divisão não exata")
                        exigir((t//h * pow(v, -1, p)) % p == x % p, "precisão")
                        ensaios += 1
    print("Combinações de precisão e representantes em Z:", ensaios)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        cotas()
        precisao()
    elif len(sys.argv) == 2:
        fontes(Path(sys.argv[1]))
    else:
        raise SystemExit("python3 -IBS conferir.py [diretório com repositórios nos commits de fontes.csv]")
