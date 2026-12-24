"""Rodoviária (2×2): terminal com saguão branco de fachada de vidro e faixa laranja, plataforma de embarque
coberta por uma marquise em dente de serra com vidros sobre pilares, dois ônibus estacionados de frente para a
plataforma e uma vaga livre, totem laranja sem letreiro, bancos e pracinha com árvore na lateral."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _transporte as T  # noqa: E402

PISO = 0.08
Z_PLAT = 0.18
Y_PLAT = (-0.15, 0.65)       # plataforma (beirada do lado dos ônibus em -0.15)
Z_MARQ = 0.84                # base da marquise


def construir():
    L.caixa((4, 4, PISO), (0, 0, 0), 'concreto', chanfro=0.02)
    # Pátio dos ônibus e vagas
    pa, pb = -1.95, Y_PLAT[0]
    L.caixa((3.9, pb - pa, 0.01), (0, (pa + pb) / 2, PISO), 'asfalto')
    za = PISO + 0.01
    for x in (-1.8, -0.6, 0.6, 1.8):
        L.caixa((0.03, 0.9, 0.003), (x, -0.62, za), 'parede')
    L.caixa((3.6, 0.03, 0.003), (0, -1.07, za), 'amarelo')
    for ang in (35, -35):                                                       # vaga livre: X amarelo
        L.caixa((0.6, 0.03, 0.003), (1.2, -0.62, za), 'amarelo', rot=(0, 0, ang))
    # Plataforma com faixa amarela
    a, b = Y_PLAT
    L.caixa((3.9, b - a, Z_PLAT - PISO), (0, (a + b) / 2, PISO), 'piso')
    L.caixa((3.9, 0.05, 0.003), (0, a + 0.05, Z_PLAT), 'amarelo')
    # Ônibus de frente para a plataforma
    T.onibus(-1.2, -1.0, 180, 'verde', z0=za)
    T.onibus(0.0, -1.0, 180, 'telhado_azul', z0=za)
    # Saguão
    x0, x1, y0, y1, h = -1.9, 1.45, 0.65, 1.9, 1.0
    bx, by, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    L.caixa((w, d, h), (bx, by, PISO), 'parede', chanfro=0.015)
    L.caixa((w - 0.2, 0.02, 0.36), (bx, y0 - 0.01, Z_PLAT + 0.02), 'vidro')         # fachada de vidro
    for i in range(7):
        L.caixa((0.03, 0.025, 0.36), (x0 + 0.1 + (w - 0.2) * i / 6, y0 - 0.015, Z_PLAT + 0.02), 'metal_escuro')
    L.caixa((w - 0.2, 0.02, 0.1), (bx, y0 - 0.01, PISO + 0.84), 'vidro')             # janelas altas
    L.janelas('tras', y1, PISO + 0.62, x0 + 0.1, x1 - 0.1, 6, 0.3, 0.2)
    L.janelas('tras', y1, PISO + 0.25, x0 + 0.1, x1 - 0.6, 5, 0.3, 0.2)
    L.caixa((w + 0.06, d + 0.06, 0.07), (bx, by, PISO + h - 0.1), 'laranja')        # faixa
    L.caixa((w + 0.1, d + 0.1, 0.05), (bx, by, PISO + h), 'concreto', chanfro=0.01)  # laje
    L.caixa((0.6, 0.4, 0.14), (-0.9, 1.4, PISO + h + 0.05), 'metal', chanfro=0.01)  # casa de máquinas
    L.caixa((0.02, 0.5, 0.34), (x1 + 0.01, 1.25, PISO), 'vidro_escuro')               # porta lateral
    L.janelas('direita', x1, PISO + 0.36, 0.72, 1.0, 1, 0.22, 0.22)
    L.janelas('direita', x1, PISO + 0.72, 0.72, 1.82, 3, 0.22, 0.2)
    L.janelas('direita', x1, PISO + 0.36, 1.55, 1.82, 1, 0.22, 0.22)
    # Marquise em dente de serra: laje e quatro dentes com vidro na face vertical
    L.caixa((3.9, 1.2, 0.04), (0, 0.05, Z_MARQ), 'parede')
    zt = Z_MARQ + 0.04
    for i in range(4):
        xa = -1.95 + i * 0.975
        L.prisma([(xa, 0), (xa + 0.975, 0), (xa, 0.22)], 1.2, (0, 0.05, zt), 'telhado_azul', eixo='Y')
        L.caixa((0.02, 1.16, 0.18), (xa + 0.012, 0.05, zt), 'vidro')
    for x in (-1.8, -0.6, 0.6, 1.8):
        L.cilindro(0.035, Z_MARQ - za, (x, -0.45, za), 'metal_escuro', lados=6)
        L.cilindro(0.035, Z_MARQ - Z_PLAT, (x, 0.55, Z_PLAT), 'metal_escuro', lados=6)
    # Bancos, totem e pracinha lateral
    for x in (-1.2, 0.0, 1.2):
        L.caixa((0.34, 0.09, 0.07), (x, 0.4, Z_PLAT), 'madeira')
    L.caixa((0.16, 0.08, 1.05), (1.8, 0.35, Z_PLAT), 'laranja', chanfro=0.01)
    L.caixa((0.12, 0.085, 0.12), (1.8, 0.35, Z_PLAT + 0.8), 'parede')
    L.caixa((0.42, 0.42, 0.05), (1.73, 1.4, PISO), 'grama')
    L.arvore((1.73, 1.4, PISO + 0.05), 0.75, 'verde')


L.principal(__file__, construir)
