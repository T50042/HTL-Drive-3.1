"""Aeroporto regional (4×4): pista de asfalto com eixo tracejado e cabeceiras brancas no fundo, pista de táxi até
o pátio de concreto com um bimotor turboélice estacionado, terminal térreo de vidro com faixa azul e marquise,
torre de controle com cabine envidraçada, hangar de teto em arco, biruta laranja e estacionamento na frente."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

PISO = 0.06
ZP = PISO + 0.015          # topo dos pavimentos


def aviao(px, py, z):
    """Bimotor turboélice de asa alta, nariz para -Y, centro da fuselagem em (px, py)."""
    zc = z + 0.12                                  # base da fuselagem
    L.caixa((0.2, 0.8, 0.2), (px, py, zc), 'parede', chanfro=0.03)
    L.caixa((0.205, 0.78, 0.035), (px, py, zc + 0.07), 'telhado_azul')        # faixa
    L.cilindro(0.1, 0.18, (px, py - 0.4, zc + 0.1), 'parede', lados=6, r_topo=0.045, rot=(90, 0, 0))
    L.cilindro(0.1, 0.38, (px, py + 0.4, zc + 0.1), 'parede', lados=6, r_topo=0.035, rot=(-90, 0, 0))
    L.caixa((0.14, 0.08, 0.05), (px, py - 0.4, zc + 0.13), 'vidro_escuro', rot=(-25, 0, 0))   # para-brisa
    # Asa alta, motores e hélices
    L.caixa((1.5, 0.22, 0.025), (px, py - 0.08, zc + 0.2), 'parede')
    for s in (-1, 1):
        L.caixa((0.12, 0.225, 0.027), (px + s * 0.69, py - 0.08, zc + 0.2), 'telhado_azul')
        L.cilindro(0.05, 0.3, (px + s * 0.36, py + 0.07, zc + 0.17), 'parede', lados=6, rot=(90, 0, 0))
        L.caixa((0.3, 0.012, 0.03), (px + s * 0.36, py - 0.245, zc + 0.155), 'escuro')
        L.caixa((0.03, 0.012, 0.3), (px + s * 0.36, py - 0.245, zc + 0.02), 'escuro')
    # Empenagem
    L.caixa((0.5, 0.12, 0.02), (px, py + 0.72, zc + 0.13), 'parede')
    L.prisma([(0.58, 0.1), (0.8, 0.1), (0.8, 0.38)], 0.025, (px, py, zc), 'telhado_azul', eixo='X')
    # Trem de pouso
    for (dx, dy) in ((0, -0.32), (-0.12, 0.05), (0.12, 0.05)):
        L.cilindro(0.04, 0.03, (px + dx - 0.015, py + dy, z + 0.04), 'escuro', lados=6, rot=(0, 90, 0))
        L.caixa((0.02, 0.02, 0.1), (px + dx, py + dy, z + 0.04), 'metal_escuro')


def construir():
    L.caixa((8, 8, PISO), (0, 0, 0), 'grama', chanfro=0.03)
    # Pista de pouso no fundo: eixo tracejado e cabeceiras
    L.caixa((7.6, 1.0, 0.015), (0, 2.8, PISO), 'asfalto')
    for i in range(5):
        L.caixa((0.5, 0.045, 0.004), (-2.4 + i * 1.2, 2.8, ZP), 'parede')
    for s in (-1, 1):
        for k in range(3):
            L.caixa((0.36, 0.08, 0.004), (s * 3.52, 2.5 + k * 0.3, ZP), 'parede')
    # Pista de táxi e pátio
    L.caixa((0.5, 1.1, 0.015), (0.05, 1.75, PISO), 'asfalto')
    L.caixa((0.035, 1.1, 0.004), (0.05, 1.75, ZP), 'amarelo')
    L.caixa((6.8, 0.6, 0.016), (0.4, 0.9, PISO), 'concreto')
    L.caixa((4.8, 1.0, 0.015), (-0.6, 0.1, PISO), 'concreto')
    L.caixa((0.035, 1.2, 0.004), (-1.6, 0.5, ZP + 0.001), 'amarelo')                 # guia da vaga
    aviao(-1.6, 0.42, ZP)
    # Terminal
    x0, x1, y0, y1, h = -3.6, -0.6, -1.7, -0.4, 0.55
    bx, by, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    L.caixa((w, d, h), (bx, by, PISO), 'parede')
    for (yy, face) in ((y1, 'tras'), (y0, 'frente')):
        L.caixa((w - 0.3, 0.02, 0.26), (bx, yy, PISO + 0.1), 'vidro')
        for i in range(5):
            L.caixa((0.03, 0.03, 0.26), (x0 + 0.15 + (w - 0.3) * i / 4, yy, PISO + 0.1), 'metal_escuro')
    L.janelas('direita', x1, PISO + 0.24, y0 + 0.25, y1 - 0.25, 2, 0.3, 0.24)
    L.caixa((w + 0.08, d + 0.08, 0.08), (bx, by, PISO + h - 0.08), 'telhado_azul')
    L.caixa((w + 0.12, d + 0.12, 0.04), (bx, by, PISO + h), 'concreto')
    L.caixa((1.4, 0.4, 0.03), (bx, y0 - 0.2, PISO + 0.4), 'concreto')                  # marquise da entrada
    for x in (bx - 0.6, bx + 0.6):
        L.cilindro(0.025, 0.34, (x, y0 - 0.34, PISO), 'metal_escuro', lados=5)
    L.caixa((1.6, 0.5, 0.01), (bx, y0 - 0.25, PISO), 'piso')
    # Torre de controle
    tx, ty = 0.6, -1.2
    L.caixa((0.5, 0.5, 0.25), (tx, ty, PISO), 'parede')
    L.cilindro(0.13, 1.25, (tx, ty, PISO + 0.25), 'parede', lados=8)
    L.cilindro(0.2, 0.05, (tx, ty, PISO + 1.5), 'concreto', lados=8)
    L.cilindro(0.2, 0.2, (tx, ty, PISO + 1.55), 'vidro_escuro', lados=8, r_topo=0.25)
    L.cilindro(0.28, 0.05, (tx, ty, PISO + 1.75), 'telhado_azul', lados=8)
    L.cano((tx, ty, PISO + 1.8), (tx, ty, PISO + 2.05), 0.012, 'metal_escuro', lados=4)
    L.esfera(0.025, (tx, ty, PISO + 2.06), 'vermelho', sub=1)
    # Hangar de teto em arco (porta para o pátio, em +Y)
    hx, hy0, hy1, r = 3.05, -1.6, 0.6, 0.72
    arco = [(hx + r * math.cos(math.radians(a)), 0.85 * r * math.sin(math.radians(a))) for a in range(0, 181, 20)]
    L.prisma(arco, hy1 - hy0, (0, (hy0 + hy1) / 2, PISO), 'metal', eixo='Y')
    L.prisma([(x, z * 0.8) for (x, z) in arco[1:-1]] + [(hx - r * 0.75, 0), (hx + r * 0.75, 0)][::-1],
             0.02, (0, hy1 + 0.01, PISO), 'escuro', eixo='Y')                       # porta aberta (escuro)
    L.caixa((0.25, 0.02, 0.3), (hx, hy0 - 0.01, PISO), 'telhado_azul')                 # porta dos fundos
    L.janelas('frente', hy0, PISO + 0.38, hx - 0.5, hx + 0.5, 2, 0.16, 0.1)
    # Biruta
    L.cano((3.5, 1.9, PISO), (3.5, 1.9, PISO + 0.55), 0.012, 'metal_escuro', lados=4)
    L.cilindro(0.05, 0.22, (3.5, 1.9, PISO + 0.52), 'laranja', lados=6, r_topo=0.03, rot=(0, 80, 0))
    # Estacionamento na frente, à esquerda
    L.caixa((3.4, 1.4, 0.012), (-2.1, -3.15, PISO), 'asfalto')
    for i in range(7):
        L.caixa((0.025, 0.45, 0.003), (-3.6 + i * 0.5, -3.55, PISO + 0.012), 'parede')
    L.caixa((0.6, 0.25, 0.012), (-2.1, -2.325, PISO), 'asfalto')                         # acesso ao terminal
    # Árvores e arbustos
    for (x, y, cor) in ((0.6, -3.3, 'verde'), (1.6, -3.5, 'verde_escuro'), (2.7, -3.2, 'verde'),
                        (3.5, -2.6, 'verde_escuro')):
        L.arvore((x, y, PISO), 0.8, cor)
    for (x, y) in ((0.3, -2.4), (2.0, -2.6), (-0.3, -3.6)):
        L.arbusto((x, y, PISO), 0.12, 'folha')


L.principal(__file__, construir)
