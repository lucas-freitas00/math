"""Comparação dos cortes para r=32. Os círculos identificam os testes em C++."""
from pathlib import Path
import sys
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import custo, exigir, inversao, ler

AZUL, VERDE, TEXTO, CINZA, LINHA = "#3457ae", "#007964", "#132f45", "#49637a", "#d9e2ec"


def desenhar(curvas, operacoes, destino):
    r = 32
    bs = [inversao(t["p"]) for t in ler(curvas)]
    b = mean(bs)  # Todos os custos são afins em b.
    tabela = {(d["f"], d["rota"], d["plano"]): d["produtos"]
              for d in ler(operacoes) if d["r"] == r}
    medidos = sorted({k[0] for k in tabela})
    for (f, rota, plano), valor in tabela.items():
        exigir(abs(custo(r, f, b, rota, plano)*len(bs)-valor) < 1e-4, (f, rota, plano))

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="570" viewBox="0 0 1080 570" role="img">',
           '<title>Economia de multiplicações por trio em relação a delta</title>',
           '<desc>Os dois planos locais preservam economia acima do grau 320. Com o mesmo corte para as duas saídas, a vantagem desaparece.</desc>',
           '<rect width="1080" height="570" fill="#fcfdff"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def txt(u, v, s, tamanho=16, cor=TEXTO, ancora="start", negrito=False):
        svg.append(f'<text x="{u:.2f}" y="{v:.2f}" font-size="{tamanho}" fill="{cor}" '
                   f'text-anchor="{ancora}" font-weight="{700 if negrito else 400}">{s}</text>')

    def linha(pontos, cor=LINHA, largura=1, tracejada=False):
        estilo = ' stroke-dasharray="7 5"' if tracejada else ''
        pts = " ".join(f"{a:.2f},{b:.2f}" for a, b in pontos)
        svg.append(f'<polyline points="{pts}" stroke="{cor}" fill="none" '
                   f'stroke-linejoin="round" stroke-width="{largura}"{estilo}/>')

    def x(f):
        return 90+7.55*(f-256)

    def y(milhoes):
        return 378-75*milhoes

    txt(44, 47, "O segundo polinômio precisa de mais coeficientes", 28, negrito=True)
    txt(45, 79, "Economia em milhões de multiplicações por trio com r = 32. Cada curva usa a referência δ do mesmo plano.", 16, CINZA)
    svg.append(f'<rect fill="#e8f3f1" x="{x(320):.2f}" y="105" width="{x(352)-x(320):.2f}" height="365"/>')
    for v in range(-1, 4):
        linha([(x(256), y(v)), (x(352), y(v))], CINZA if v == 0 else LINHA, 1.5 if v == 0 else 1)
        txt(72, y(v)+5, str(v).replace("-", "−"), 16, CINZA, "end")
    linha([(x(320), 105), (x(320), 470)], CINZA, 1, True)
    txt(x(336), 134, "A partir do grau 320", 15, VERDE, "middle", True)
    txt(x(336), 181, "A economia local", 16, TEXTO, "middle")
    txt(x(336), 203, "permanece constante", 16, TEXTO, "middle")
    for f in (256, 272, 288, 304, 320, 336, 352):
        txt(x(f), 493, str(f), 16, TEXTO, "middle", f == 320)

    for rota, plano, titulo, cor, offset in [
        ("P2", "uniforme", "P₂ · corte único", AZUL, 5),
        ("serie", "uniforme", "Divisão · corte único", VERDE, 5),
        ("P2", "local", "P₂ · cortes próprios", AZUL, 6),
        ("serie", "local", "Divisão · cortes próprios", VERDE, 5)
    ]:
        def economia(f):
            return (custo(r, f, b, "delta", plano)-custo(r, f, b, rota, plano))/1e6
        pontos = [(x(f), y(economia(f))) for f in range(256, 353)]
        linha(pontos, cor, 3, plano == "uniforme")
        for f in medidos:
            svg.append(f'<circle cx="{x(f):.2f}" cy="{y(economia(f)):.2f}" r="3.6" '
                       f'stroke="{cor}" stroke-width="2" fill="{"white" if plano=="uniforme" else cor}"/>')
        txt(833, pontos[-1][1]+offset, titulo, 15, cor, negrito=True)
    txt(450, 522, "Grau f do segundo polinômio", 16, CINZA, "middle")
    txt(45, 551, "Linhas calculadas pelo modelo. Os círculos marcam as contagens em C++. Abaixo de zero há custo extra.", 15, CINZA)
    svg.extend(["</g>", "</svg>"])
    Path(destino).write_text("\n".join(svg)+"\n", encoding="utf-8")


if __name__ == "__main__":
    desenhar(*sys.argv[1:])
