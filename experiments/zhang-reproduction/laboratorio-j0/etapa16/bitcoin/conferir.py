"""Verificação separada pelo código dos BIPs. Recebe apenas a saída pública do teste local."""
from hashlib import sha1
from io import BytesIO
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys


def exigir(ok):
    if not ok:
        raise ValueError("Divergência na conferência do BIP 340")


def executar(binario, referencia):
    dados = Path(referencia).read_bytes()
    exigir(sha1(b"blob " + str(len(dados)).encode() + b"\0" + dados).hexdigest()
            == "bf8f16203ac2ec96390da2eb19f0cfd6a14a42cd")
    verificar = run_path(referencia)["schnorr_verify"]
    canal = BytesIO(check_output([binario]))
    tamanhos = [0, 1, 17, 32, 33, 64, 100, 255]*4
    originais = []
    trocadas = []
    for n in tamanhos:
        casos = []
        for i in range(4):
            status, largura = canal.read(2)
            pk, sig, msg = canal.read(32), canal.read(64), canal.read(largura)
            exigir(len(msg) == largura and status == (i == 0))
            exigir(verificar(msg, pk, sig) == bool(status))
            casos.append((pk, sig, msg))
        pk, sig, msg = casos[0]
        exigir(len(msg) == n)
        exigir(casos[1] == (pk, sig, bytes([msg[0]^1])+msg[1:] if msg else b'\x01'))
        exigir(casos[2] == (pk, sig[:-1]+bytes([sig[-1]^1]), msg))
        exigir(casos[3][1:] == (sig, msg))
        originais.append(pk)
        trocadas.append(casos[3][0])
    exigir(not canal.read() and len(set(originais)) == len(tamanhos))
    exigir(trocadas == originais[1:]+originais[:1])
    print("32 chaves efêmeras distintas, 8 tamanhos de mensagem, 128 decisões por implementação")
    print("32 aceitas, 32 mensagens alteradas, 32 assinaturas alteradas e 32 chaves trocadas rejeitadas")
    print("Divergências entre libsecp256k1 e a referência BIP 340 = 0")


if __name__ == "__main__":
    executar(*sys.argv[1:])
