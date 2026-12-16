"""Enumera os empates da etapa 10 e gera entradas públicas e código C de teste."""
import csv
import hashlib
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
P = (1 << 256) - (1 << 32) - 977
E = (P + 1) // 4
OFICIAL = (1, 2, 3, 6, 9, 11, 22, 44, 88, 176, 220, 223)
CSV_SHA = "01c8cabba63b4c9b2f44c975902990086a4fe56eee9d265b187d1e2c1d98ccfb"


def exigir(ok, motivo):
    if not ok:
        raise ValueError(motivo)


def empates(c=(1,)):
    a = c[-1]
    if a == 223:
        exigir(len(c) == 12, c)
        yield c
        return
    faltam = 12 - len(c)
    if not faltam or a << faltam < 223:
        return
    teto = 22 if a < 22 else 223
    for b in c:
        if a + b <= teto:
            yield from empates(c + (a + b,))


def modelo(c):
    """Um acumulador e os blocos que ainda serão lidos, incluindo R1 para o teste."""
    saltos = [v - u for u, v in zip(c, c[1:])]
    expoentes = {1: 1}
    ocupacao = []
    for i, d in enumerate(saltos):
        antes = set(c[:i+1])
        manter = {1, 2, 22} | set(saltos[i:])
        ocupacao.append(1 + len(antes & manter))
        expoentes[c[i+1]] = (expoentes[c[i]] << d) + expoentes[d]
        exigir(expoentes[c[i+1]] == (1 << c[i+1]) - 1, c)
    e = (expoentes[223] << 23) + expoentes[22]
    e = ((e << 6) + expoentes[2]) << 2
    exigir(e == E and sum(saltos) + 31 == 253 and len(saltos) + 2 == 13, c)
    return max(ocupacao), sum(n * (d + 1) for n, d in zip(ocupacao, saltos)), ocupacao


def selecionar(saida):
    dados = sorted((modelo(c)[:2], c) for c in empates())
    melhores = [c for custo, c in dados if custo == dados[0][0]]
    exigir(len(dados) == len({c for _, c in dados}) == 268, "família de cadeias")
    exigir(len(melhores) == 4 and any(c == OFICIAL for _, c in dados), "controle")
    ids = {c: f"alt{i}" for i, c in enumerate(melhores, 1)}
    ids[OFICIAL] = "oficial"
    with (saida / "cadeias.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "pico", "soma_ponderada", "comprimentos", "ocupacao"])
        for (pico, soma), c in dados:
            writer.writerow([ids.get(c, ""), pico, soma, " ".join(map(str, c)),
                             " ".join(map(str, modelo(c)[2]))])
    return [OFICIAL] + melhores


def emitir(nome, c):
    # Mesmo molde para a cadeia de controle e as quatro alternativas.
    linhas = [f"static int {nome}(secp256k1_fe *r, const secp256k1_fe *a) {{",
              "    secp256k1_fe " + ", ".join(f"x{d}" for d in c[1:]) + ", t;",
              "    int j;"]
    for u, v in zip(c, c[1:]):
        d = v - u
        base = "a" if u == 1 else f"&x{u}"
        outro = "a" if d == 1 else f"&x{d}"
        if d == 1:
            linhas.append(f"    secp256k1_fe_sqr(&x{v}, {base});")
        else:
            linhas += [f"    x{v} = x{u};",
                       f"    for (j = 0; j < {d}; ++j) secp256k1_fe_sqr(&x{v}, &x{v});"]
        linhas.append(f"    secp256k1_fe_mul(&x{v}, &x{v}, {outro});")
    linhas += ["    t = x223;"]
    for n, k in [(23, 22), (6, 2)]:
        linhas += [f"    for (j = 0; j < {n}; ++j) secp256k1_fe_sqr(&t, &t);",
                   f"    secp256k1_fe_mul(&t, &t, &x{k});"]
    linhas += ["    secp256k1_fe_sqr(&t, &t);", "    secp256k1_fe_sqr(r, &t);",
               "    secp256k1_fe_sqr(&t, r);", "    return secp256k1_fe_equal(&t, a);", "}"]
    return "\n".join(linhas)


def literal(dado):
    return "{" + ",".join(map(str, dado or b"\0")) + "}"


def gerar(saida):
    saida.mkdir(exist_ok=True, parents=True)
    ensaios = selecionar(saida)
    codigo = [emitir("controle" if i == 0 else f"alt{i}", c) for i, c in enumerate(ensaios)]
    codigo.append(f'static const char bits[] = "{bin(E)[3:]}";')
    (saida / "potencias.h").write_text("\n\n".join(codigo) + "\n")
    dados = (BASE.parent / "etapa8" / "bip0340.csv").read_bytes()
    exigir(hashlib.sha256(dados).hexdigest() == CSV_SHA, "CSV do BIP 340")
    vetores = list(csv.DictReader(dados.decode("ascii").splitlines()))
    exigir([int(v["index"]) for v in vetores] == list(range(19)), "índices")
    entradas = []
    with (saida / "publicos.h").open("w") as f:
        print("static const struct vetor bip[] = {", file=f)
        for i, v in enumerate(vetores):
            x, sig, msg = [bytes.fromhex(v[k]) for k in ("public key", "signature", "message")]
            exigir(len(x) == 32 and len(sig) == 64 and len(msg) <= 100, i)
            ok = int(v["verification result"] == "TRUE")
            if i < 5:
                exigir(ok and len(msg) == 32, i)
            abscissa = int.from_bytes(x, "big")
            ponto = 0
            if abscissa < P:
                c = (abscissa**3 + 7) % P
                entradas.append(c)
                ponto = int(pow(c, 2*E, P) == c)
            print(f"    {{{literal(x)}, {literal(sig)}, {literal(msg)}, {len(msg)}, "
                  f"{ponto}, {ok}}},", file=f)
        print("};", file=f)
    exigir(len(entradas) == 18, "abscissas no corpo")
    entradas.extend([0, 1, P-1])
    for i in range(256):
        h = hashlib.sha256(f"etapa11/campo/{i}".encode()).digest()
        entradas.append(int.from_bytes(h, "big") % P)
    with (saida / "campo.h").open("w") as f:
        print("static const struct caso amostras[] = {", file=f)
        for c in entradas:
            y = pow(c, E, P)
            print(f"    {{{literal(c.to_bytes(32, 'big'))}, {literal(y.to_bytes(32, 'big'))}, "
                  f"{int(y*y % P == c)}}},", file=f)
        print("};", file=f)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: cadeias.py DIRETORIO_DE_SAIDA")
    gerar(Path(sys.argv[1]))
