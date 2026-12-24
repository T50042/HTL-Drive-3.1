"""Piscina pequena: tanque retangular de até uns 30 m² com borda branca, deck de madeira em volta, escadinha
de inox, ducha, boia vermelha e uma espreguiçadeira."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402


def construir():
    pl, pp = 0.6, 0.4                     # espelho d'água (cabe ao lado de uma casa 1×1)
    dl, dp = 1.0, 0.72                    # deck
    h, b = 0.05, 0.045                    # altura do deck e largura da borda
    px, py = -0.08, -0.04                 # centro da piscina (deck mais largo à direita, para a espreguiçadeira)
    # Deck de madeira em quatro partes em volta do tanque
    x0, x1 = px - pl / 2 - b, px + pl / 2 + b
    y0, y1 = py - pp / 2 - b, py + pp / 2 + b
    L.caixa((x0 + dl / 2, dp, h), ((-dl / 2 + x0) / 2, 0, 0), 'madeira', chanfro=0.006)
    L.caixa((dl / 2 - x1, dp, h), ((dl / 2 + x1) / 2, 0, 0), 'madeira', chanfro=0.006)
    L.caixa((x1 - x0, y0 + dp / 2, h), (px, (-dp / 2 + y0) / 2, 0), 'madeira')
    L.caixa((x1 - x0, dp / 2 - y1, h), (px, (dp / 2 + y1) / 2, 0), 'madeira')
    for i in range(4):                                                          # tábuas do deck
        L.caixa((0.008, dp, 0.003), (dl / 2 - 0.05 - i * 0.07, 0, h), 'madeira_escura')
    # Borda branca e água
    L.caixa((pl + 2 * b, b, h + 0.012), (px, y0 + b / 2, 0), 'parede')
    L.caixa((pl + 2 * b, b, h + 0.012), (px, y1 - b / 2, 0), 'parede')
    L.caixa((b, pp, h + 0.012), (x0 + b / 2, py, 0), 'parede')
    L.caixa((b, pp, h + 0.012), (x1 - b / 2, py, 0), 'parede')
    L.caixa((pl, pp, h - 0.012), (px, py, 0), 'agua')
    L.caixa((pl * 0.4, pp * 0.5, h - 0.011), (px + 0.1, py + 0.03, 0), 'agua_funda')   # parte funda
    # Escadinha de inox na borda direita
    for dy in (-0.05, 0.05):
        L.cano((x1 - 0.03, py + dy, h + 0.012), (x1 + 0.01, py + dy, h + 0.12), 0.008, 'metal', lados=4)
        L.cano((x1 - 0.03, py + dy, h + 0.012), (x1 - 0.06, py + dy, h - 0.02), 0.008, 'metal', lados=4)
    # Ducha, boia e espreguiçadeira
    L.cilindro(0.012, 0.36, (x0 - 0.06, y1 + 0.03, h), 'metal', lados=4)
    L.caixa((0.06, 0.02, 0.015), (x0 - 0.04, y1 + 0.03, h + 0.34), 'metal')
    L.anel(0.05, 0.025, 0.02, (px - 0.15, py - 0.06, h - 0.012), 'vermelho', lados=8)
    C.espreguicadeira(dl / 2 - 0.14, 0.0, h, 'parede', rot=0)
    L.cilindro(0.05, 0.08, (-dl / 2 + 0.07, -dp / 2 + 0.07, h), 'telhado_vermelho', lados=6)
    L.arbusto((-dl / 2 + 0.07, -dp / 2 + 0.07, h + 0.08), 0.07, 'verde')


L.principal(__file__, construir)
