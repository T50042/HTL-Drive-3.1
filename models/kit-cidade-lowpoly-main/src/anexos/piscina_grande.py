"""Piscina grande: piscina retangular de raia, com mais de 70 m², borda branca, duas cordas de raia, deck de
madeira em volta, três espreguiçadeiras, dois guarda-sóis, escadinhas de inox e casa de máquinas com a bomba."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402


def construir():
    pl, pp = 1.45, 0.56                     # espelho d'água
    dl, dp = 2.0, 1.4                       # deck
    h, b = 0.05, 0.05
    px, py = -0.12, 0.08                    # centro da piscina (deck largo na frente e à direita)
    x0, x1 = px - pl / 2 - b, px + pl / 2 + b
    y0, y1 = py - pp / 2 - b, py + pp / 2 + b
    # Deck em quatro partes
    L.caixa((x0 + dl / 2, dp, h), ((-dl / 2 + x0) / 2, 0, 0), 'madeira', chanfro=0.006)
    L.caixa((dl / 2 - x1, dp, h), ((dl / 2 + x1) / 2, 0, 0), 'madeira', chanfro=0.006)
    L.caixa((x1 - x0, y0 + dp / 2, h), (px, (-dp / 2 + y0) / 2, 0), 'madeira')
    L.caixa((x1 - x0, dp / 2 - y1, h), (px, (dp / 2 + y1) / 2, 0), 'madeira')
    for i in range(5):                                                         # tábuas da frente
        L.caixa((x1 - x0, 0.008, 0.003), (px, -dp / 2 + 0.06 + i * 0.07, h), 'madeira_escura')
    # Borda, água, faixas do fundo e cordas de raia
    L.caixa((pl + 2 * b, b, h + 0.012), (px, y0 + b / 2, 0), 'parede')
    L.caixa((pl + 2 * b, b, h + 0.012), (px, y1 - b / 2, 0), 'parede')
    L.caixa((b, pp, h + 0.012), (x0 + b / 2, py, 0), 'parede')
    L.caixa((b, pp, h + 0.012), (x1 - b / 2, py, 0), 'parede')
    L.caixa((pl, pp, h - 0.014), (px, py, 0), 'agua')
    for k in range(3):
        y = py - pp / 2 + pp * (k + 0.5) / 3
        L.caixa((pl - 0.2, 0.025, 0.001), (px, y, h - 0.014), 'agua_funda')             # faixa do fundo
    for k in (1, 2):
        y = py - pp / 2 + pp * k / 3
        L.caixa((pl, 0.014, 0.01), (px, y, h - 0.016), 'vermelho')                     # corda de raia
        for i in range(6):
            L.caixa((0.06, 0.016, 0.012), (px - pl / 2 + 0.12 + i * 0.24, y, h - 0.016), 'parede')
    # Escadinhas de inox nas duas pontas
    for xe, s in ((x0, -1), (x1, 1)):
        for dy in (-0.05, 0.05):
            yy = py - pp / 2 + 0.12 + dy
            L.cano((xe - s * 0.03, yy, h + 0.012), (xe + s * 0.01, yy, h + 0.13), 0.008, 'metal', lados=4)
            L.cano((xe - s * 0.03, yy, h + 0.012), (xe - s * 0.06, yy, h - 0.02), 0.008, 'metal', lados=4)
    # Espreguiçadeiras e guarda-sóis no deck da frente
    for x in (-0.65, -0.35, 0.3):
        C.espreguicadeira(x, -0.47, h, 'parede', rot=180)
    C.guarda_sol(-0.5, -0.5, h, r=0.26, alt=0.5, cor='telhado_azul')
    C.guarda_sol(0.5, -0.48, h, r=0.26, alt=0.5, cor='laranja')
    L.cilindro(0.05, 0.1, (0.05, -0.46, h), 'parede', lados=8)                              # mesinha
    L.caixa((0.1, 0.16, 0.004), (-0.05, -0.2, h), 'flor_rosa')                              # toalha
    # Casa de máquinas no deck da direita: caixa com porta, grade, telhadinho e o cano da bomba
    mx, my = 0.82, 0.32
    L.caixa((0.3, 0.34, 0.28), (mx, my, h), 'parede', chanfro=0.008)
    L.caixa((0.36, 0.42, 0.025), (mx, my + 0.01, h + 0.28), 'concreto_escuro', rot=(-5, 0, 0))
    L.placa(0.14, 0.22, (mx - 0.15, my - 0.04, h + 0.12), 'metal_escuro', 'esquerda', espessura=0.012)
    L.placa(0.12, 0.06, (mx, my - 0.17, h + 0.22), 'escuro', 'frente', espessura=0.012)    # veneziana
    L.cano((mx - 0.15, my + 0.1, h + 0.05), (x1 - 0.02, my + 0.1, h + 0.05), 0.014, 'cano', lados=5)
    # Vasos com palmeirinha e arbustos
    for (x, y) in ((-0.92, -0.6), (0.92, -0.08)):
        L.cilindro(0.06, 0.1, (x, y, h), 'telhado_vermelho', lados=6)
        L.arbusto((x, y, h + 0.1), 0.08, 'verde')
    L.arbusto((-0.92, 0.5, h), 0.09, 'verde_escuro')


L.principal(__file__, construir)
