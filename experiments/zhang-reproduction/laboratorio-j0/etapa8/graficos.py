"""Gera SVGs autocontidos. As razões são calculadas dentro de cada largura."""
import csv
from pathlib import Path
from statistics import mean, median
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import custo, ler

AZUL, VERDE, COBRE = "#3457b0", "#007865", "#b2451d"
TINTA, MEIO, GRADE = "#142f44", "#506677", "#dbe4eb"
BITS = range(12, 31, 3)
RS = (1, 2, 4, 8, 16, 32)


def pt(x, n=1):
    return f"{x:.{n}f}".replace(".", ",").replace("-", "−")


class Grafico:
    def __init__(self, titulo, subtitulo):
        self.f = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="550" '
                  f'viewBox="0 0 1080 550" role="img" aria-label="{escape(titulo)}">',
                  f'<title>{escape(titulo)}</title>', f'<desc>{escape(subtitulo)}</desc>',
                  '<rect width="1080" height="550" fill="#fcfdff"/>',
                  '<g font-family="DejaVu Sans, Arial, sans-serif">']
        self.txt(46, 51, titulo, 28, TINTA, grifo=True)
        self.txt(47, 84, subtitulo, 17, MEIO)

    def txt(self, x, y, s, tamanho=16, cor=TINTA, ancora="start", grifo=False):
        self.f.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{tamanho}" fill="{cor}" '
                      f'text-anchor="{ancora}" font-weight="{700 if grifo else 400}">{escape(s)}</text>')

    def linha(self, coords, cor=GRADE, peso=1, tracejado=False):
        traco = ' stroke-dasharray="7 6"' if tracejado else ''
        pontos = " ".join(f"{a:.2f},{b:.2f}" for a, b in coords)
        self.f.append(f'<polyline points="{pontos}" fill="none" stroke="{cor}" '
                      f'stroke-width="{peso}" stroke-linejoin="round"{traco}/>')

    def ponto(self, x, y, cor):
        self.f.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.8" fill="{cor}" '
                      'stroke="#fcfdff" stroke-width="2"/>')

    def fim(self, destino):
        destino.write_text("\n".join([*self.f, '</g>', '</svg>', '']), encoding="utf-8")


def ganhos(pasta, pasta_saida):
    with (pasta / "resumo.csv").open(encoding="utf-8") as f:
        z = {(int(d["bits"]), int(d["r"]), d["metodo"]): d
             for d in csv.DictReader(f) if d["threads"] == "1"}

    def economia(r, m, col):
        return 100*median(1-float(z[b, r, m][col])/float(z[b, r, "delta"][col]) for b in BITS)

    g = Grafico("O corte menor explica a economia de trabalho",
                "Variação frente ao denominador mínimo δ. Acima de zero há economia. Uma thread.")
    x = lambda i: 114 + 135*i
    y = lambda v: 304 - 5.9*v
    for k in range(-20, 31, 10):
        g.linha([(88, y(k)), (803, y(k))], MEIO if k == 0 else GRADE, 1.4 if k == 0 else 1)
        g.txt(74, y(k)+5, pt(k, 0)+"%", 15, MEIO, "end")
    for i, r in enumerate(RS):
        g.txt(x(i), 474, str(r), 17, TINTA, "middle", True)
    for m, col, cor, nome, desl in [
        ("P2", "produtos_por_trio", AZUL, "Produtos · 8r", -10),
        ("P2", "mediana_ns", VERDE, "Tempo · 8r", 18),
        ("P2_controle", "produtos_por_trio", COBRE, "Produtos · 10r", 5),
    ]:
        vs = [economia(r, m, col) for r in RS]
        pts = [(x(i), y(v)) for i, v in enumerate(vs)]
        g.linha(pts, cor, 3.5, m != "P2")
        for a, b in pts:
            g.ponto(a, b, cor)
        g.txt(812, y(vs[-1])+desl, pt(vs[-1])+"%  "+nome, 16, cor, grifo=True)
    g.txt(445, 503, "Potência r da expressão", 15, MEIO, "middle")
    g.txt(46, 533, "Mediana das sete larguras. O controle em 10r conserva o corte da referência.", 15, MEIO)
    g.fim(pasta_saida / "ganhos.svg")


def limiar(pasta, pasta_saida):
    inv = {b: [] for b in BITS}
    for t in ler(pasta / "curvas.csv"):
        e = t["p"]-2
        inv[t["bits"]].append(e.bit_count()+e.bit_length()-1)

    def milhoes(m, k):
        return median(mean(custo(m, 5, b, k) for b in bs) for bs in inv.values())/1e6

    ref = milhoes("delta", 320)
    def prod(k):
        return milhoes("P2", k)

    ultimo = max(k for k in range(256, 321) if prod(k) < ref)
    g = Grafico("Com r = 32, a vantagem termina no grau 304",
                "Milhões de produtos por trio no modelo de contagem. A referência δ conserva o grau 320.")
    x = lambda k: 105 + 12*(k-256)
    y = lambda v: 452 - (v-2.5)*157
    div = x(ultimo+0.5)
    for x1, x2, fundo, rotulo, cor in [
        (105, div, "#e8f5f1", "Menos produtos", VERDE),
        (div, 873, "#fff0e7", "Mais produtos", COBRE),
    ]:
        g.f.append(f'<rect x="{x1:.1f}" y="115" width="{x2-x1:.1f}" height="337" fill="{fundo}"/>')
        g.txt((x1+x2)/2, 434, rotulo, 16, cor, "middle", True)
    for v in [2.5, 3, 3.5, 4, 4.5]:
        g.linha([(105, y(v)), (873, y(v))])
        g.txt(87, y(v)+5, pt(v), 16, MEIO, "end")
    g.linha([(div, 115), (div, 452)], MEIO, 1.5, True)
    g.linha([(105, y(ref)), (873, y(ref))], AZUL, 3, True)
    g.txt(887, y(ref)+5, "δ  ·  "+pt(ref, 2)+" mi", 16, AZUL, grifo=True)
    g.txt(887, y(prod(320))+5, "P₂  ·  "+pt(prod(320), 2)+" mi", 16, COBRE, grifo=True)
    g.txt(118, y(prod(256))-46, "P₂  ·  "+pt(prod(256), 2)+" mi", 16, VERDE, grifo=True)
    for a, b, cor in [(256, ultimo, VERDE), (ultimo+1, 320, COBRE)]:
        g.linha([(x(k), y(prod(k))) for k in range(a, b+1)], cor, 3.5)
        for k in [a, b]:
            g.ponto(x(k), y(prod(k)), cor)
    for k in range(256, 321, 8):
        g.txt(x(k), 476, str(k), 15, TINTA, "middle", k == ultimo)
    g.txt(489, 504, "Maior grau K calculado pela fórmula reduzida", 15, MEIO, "middle")
    g.txt(46, 533, "Mediana das médias por largura. O C++ conferiu os cortes 304 e 305 em todos os 224 trios.", 15, MEIO)
    g.fim(pasta_saida / "limiar.svg")


if __name__ == "__main__":
    origem, destino = map(Path, sys.argv[1:])
    destino.mkdir(parents=True, exist_ok=True)
    ganhos(origem, destino)
    limiar(origem, destino)
