"""Clube (2×2): sede social com varanda e telhado de telha, piscina adulta e infantil com deck, espreguiçadeiras
e guarda-sóis, quadra poliesportiva descoberta com alambrado, quiosque com churrasqueira e gramado arborizado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def guarda_sol(x, y, z, cor):
    L.cano((x, y, z), (x, y, z + 0.42), 0.012, 'parede', lados=3)
    L.cilindro(0.2, 0.09, (x, y, z + 0.36), cor, lados=6, r_topo=0)


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    z = 0.08

    # Sede social no fundo à esquerda: corpo creme, varanda com pilares e telhado de quatro águas
    sx, sy, sw, sd, sh = -0.95, 1.4, 1.8, 0.95, 0.6
    L.caixa((sw + 0.2, sd + 0.45, 0.06), (sx, sy - 0.2, z), 'piso')
    L.caixa((sw, sd, sh), (sx, sy, z + 0.06), 'creme', chanfro=0.02)
    L.caixa((sw + 0.03, sd + 0.03, 0.08), (sx, sy, z + 0.06), 'madeira')               # rodapé
    L.telhado4(sw, sd + 0.4, 0.38, (sx, sy - 0.2, z + 0.66), 'telhado_vermelho', beiral=0.06)
    for x in (sx - 0.8, sx - 0.27, sx + 0.27, sx + 0.8):
        L.caixa((0.06, 0.06, 0.6), (x, sy - sd / 2 - 0.34, z + 0.06), 'parede')        # pilares da varanda
    L.placa(0.3, 0.4, (sx, sy - sd / 2, z + 0.06 + 0.2), 'madeira_escura', 'frente')
    L.janelas('frente', sy - sd / 2, z + 0.38, sx - 0.85, sx - 0.25, 2, 0.22, 0.2, 'vidro', moldura='parede')
    L.janelas('frente', sy - sd / 2, z + 0.38, sx + 0.25, sx + 0.85, 2, 0.22, 0.2, 'vidro', moldura='parede')
    L.janelas('tras', sy + sd / 2, z + 0.38, sx - 0.6, sx + 0.6, 3, 0.22, 0.2, 'vidro')
    L.janelas('direita', sx + sw / 2, z + 0.38, sy - 0.25, sy + 0.25, 2, 0.2, 0.2, 'vidro', moldura='parede')

    # Piscinas com deck (frente à esquerda)
    px, py = -1.0, -0.75
    L.caixa((1.9, 1.75, 0.04), (px, py, z), 'areia')                                    # deck
    L.tanque(1.4, 0.85, 0.09, (px + 0.1, py + 0.25, z + 0.04), 'agua', 'parede', parede=0.06, nivel=0.03)
    for k in range(3):                                                                    # raias
        L.caixa((1.24, 0.015, 0.006), (px + 0.1, py + 0.08 + k * 0.17, z + 0.1), 'parede')
    L.tanque_redondo(0.28, 0.08, (px + 0.55, py - 0.5, z + 0.04), 'agua', 'parede', lados=10, borda=0.05,
                     nivel=0.02)
    for x in (px - 0.6, px - 0.3):                                                        # espreguiçadeiras
        L.caixa((0.14, 0.32, 0.04), (x, py - 0.5, z + 0.04), 'parede')
        L.caixa((0.14, 0.1, 0.03), (x, py - 0.36, z + 0.1), 'parede', rot=(-35, 0, 0))
    guarda_sol(px - 0.45, py - 0.68, z + 0.04, 'vermelho')
    guarda_sol(px + 0.95, py + 0.62, z + 0.04, 'amarelo')
    L.cano((px + 0.7, py + 0.65, z + 0.04), (px + 0.7, py + 0.65, z + 0.25), 0.012, 'metal', lados=3)  # escadinha

    # Quadra poliesportiva descoberta com alambrado (direita, ao fundo)
    qx, qy, qw, qd = 1.05, 0.85, 1.6, 2.1
    L.caixa((qw, qd, 0.03), (qx, qy, z), 'telhado_azul')
    L.caixa((qw - 0.3, qd - 0.4, 0.004), (qx, qy, z + 0.03), 'telhado_verde')
    for dy in (-(qd - 0.4) / 2, 0, (qd - 0.4) / 2):
        L.caixa((qw - 0.3, 0.02, 0.006), (qx, qy + dy, z + 0.034), 'parede')
    for dx in (-(qw - 0.3) / 2, (qw - 0.3) / 2):
        L.caixa((0.02, qd - 0.4, 0.006), (qx + dx, qy, z + 0.034), 'parede')
    L.anel(0.18, 0.16, 0.006, (qx, qy, z + 0.034), 'parede', lados=8)
    for s in (-1, 1):                                                                     # traves com tabela
        yy = qy + s * (qd / 2 - 0.22)
        L.cano((qx - 0.18, yy, z + 0.03), (qx - 0.18, yy, z + 0.25), 0.012, 'parede', lados=3)
        L.cano((qx + 0.18, yy, z + 0.03), (qx + 0.18, yy, z + 0.25), 0.012, 'parede', lados=3)
        L.cano((qx - 0.18, yy, z + 0.25), (qx + 0.18, yy, z + 0.25), 0.012, 'parede', lados=3)
        L.caixa((0.04, 0.04, 0.55), (qx, yy + s * 0.12, z + 0.03), 'metal_escuro')
        L.caixa((0.26, 0.03, 0.16), (qx, yy + s * 0.1, z + 0.5), 'parede')
        L.caixa((0.08, 0.01, 0.05), (qx, yy + s * 0.08, z + 0.52), 'vermelho')
    L.cerca(qx - qw / 2, qy - qd / 2, qx + qw / 2, qy + qd / 2, alt=0.32, cor='metal')

    # Quiosque com churrasqueira (frente à direita)
    kx, ky = 1.05, -1.25
    L.caixa((1.15, 0.95, 0.05), (kx, ky, z), 'piso')
    for (dx, dy) in ((-0.45, -0.35), (0.45, -0.35), (-0.45, 0.35), (0.45, 0.35)):
        L.caixa((0.06, 0.06, 0.5), (kx + dx, ky + dy, z + 0.05), 'madeira_escura')
    L.telhado4(1.0, 0.8, 0.32, (kx, ky, z + 0.55), 'telhado_vermelho', beiral=0.1)
    L.caixa((0.42, 0.2, 0.28), (kx + 0.15, ky + 0.3, z + 0.05), 'telhado_vermelho')     # churrasqueira de tijolo
    L.placa(0.24, 0.1, (kx + 0.15, ky + 0.2, z + 0.25), 'escuro', 'frente')
    L.caixa((0.12, 0.1, 0.62), (kx + 0.25, ky + 0.33, z + 0.33), 'telhado_vermelho')      # chaminé
    L.caixa((0.5, 0.24, 0.04), (kx - 0.1, ky - 0.1, z + 0.2), 'madeira')                 # mesa
    L.caixa((0.06, 0.06, 0.15), (kx - 0.1, ky - 0.1, z + 0.05), 'madeira_escura')
    for dy in (-0.25, 0.05):
        L.caixa((0.5, 0.08, 0.1), (kx - 0.1, ky + dy, z + 0.05), 'madeira')

    # Gramado: caminho da entrada, árvores e arbustos
    L.caixa((0.35, 1.0, 0.02), (0.15, -1.5, z), 'piso')
    L.caixa((0.06, 0.06, 0.4), (-0.06, -1.95, z), 'parede')
    L.caixa((0.06, 0.06, 0.4), (0.36, -1.95, z), 'parede')
    L.caixa((0.5, 0.08, 0.06), (0.15, -1.95, z + 0.4), 'telhado_verde')
    for (x, y, h, c) in ((-1.75, 0.45, 0.75, 'verde'), (1.75, -0.35, 0.7, 'verde_escuro'),
                         (-0.2, 0.55, 0.65, 'folha'), (-1.75, -1.8, 0.6, 'verde')):
        L.arvore((x, y, z), h, c)
    for (x, y) in ((0.55, -1.85), (-0.35, -1.85)):
        L.arbusto((x, y, z), 0.13, 'verde_escuro')


L.principal(__file__, construir)
