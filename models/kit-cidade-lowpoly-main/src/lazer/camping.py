"""Camping (2×2): clareira com barracas coloridas em lotes de terra, trailer com toldo na estradinha de cascalho,
fogueira com troncos de sentar, mesas de piquenique, banheiro coletivo com caixa d'água e pinheiros em volta."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def barraca(x, y, z, cor, giro=0.0, larg=0.5, alt=0.34, comp=0.6):
    """Barraca canadense: prisma triangular com a porta escura virada para a frente local (-Y)."""
    L.caixa((larg + 0.25, comp + 0.25, 0.012), (x, y, z), 'terra', rot=(0, 0, giro))
    L.prisma([(-larg / 2, 0), (larg / 2, 0), (0, alt)], comp, (x, y, z + 0.012), cor, eixo='Y', rot=(0, 0, giro))
    a = math.radians(giro)
    dx, dy = math.sin(a) * (comp / 2 + 0.005), -math.cos(a) * (comp / 2 + 0.005)
    L.prisma([(-0.1, 0), (0.1, 0), (0, alt * 0.7)], 0.02, (x + dx, y + dy, z + 0.012), 'escuro', eixo='Y',
             rot=(0, 0, giro))


def mesa(x, y, z, giro=0):
    """Mesa de piquenique de madeira com dois bancos."""
    L.caixa((0.5, 0.24, 0.03), (x, y, z + 0.17), 'madeira', rot=(0, 0, giro))
    L.caixa((0.06, 0.2, 0.17), (x, y, z), 'madeira_escura', rot=(0, 0, giro))
    for d in (-0.22, 0.22):
        L.caixa((0.5, 0.09, 0.09), (x, y + d, z), 'madeira', rot=(0, 0, giro))


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    z = 0.08
    # Estradinha de cascalho: entra pela frente, faz a curva e leva ao banheiro
    L.caixa((0.6, 2.7, 0.015), (1.25, -0.65, z), 'areia')
    L.caixa((1.6, 0.5, 0.015), (0.65, 0.85, z), 'areia', rot=(0, 0, 8))
    z1 = z + 0.015

    # Portal de madeira da entrada
    for x in (0.9, 1.6):
        L.caixa((0.07, 0.07, 0.55), (x, -1.85, z), 'madeira_escura')
    L.caixa((0.85, 0.1, 0.08), (1.25, -1.85, z + 0.55), 'madeira')

    # Barracas coloridas nos lotes de terra
    for (x, y, cor, g) in ((-1.45, 1.35, 'laranja', 15), (-0.55, 1.5, 'telhado_azul', -10), (-1.38, 0.3, 'verde', 70),
                           (-1.35, -0.85, 'vermelho', 30), (-0.35, -1.45, 'amarelo', -20), (0.25, -0.95, 'roxo', -20)):
        barraca(x, y, z, cor, g)

    # Fogueira: anel de pedras, troncos em pirâmide, chamas e troncos de sentar em volta
    fx, fy = -0.45, 0.2
    L.anel(0.2, 0.13, 0.06, (fx, fy, z), 'pedra', lados=8)
    L.cilindro(0.13, 0.01, (fx, fy, z), 'escuro', lados=8)
    for (dx, dy) in ((0.1, 0), (-0.05, 0.09), (-0.05, -0.09)):
        L.cano((fx + dx, fy + dy, z + 0.01), (fx, fy, z + 0.2), 0.02, 'madeira_escura', lados=4)
    L.cone(0.11, 0.3, (fx, fy, z + 0.04), 'laranja', lados=5)
    L.cone(0.06, 0.2, (fx + 0.02, fy - 0.01, z + 0.05), 'amarelo', lados=4)
    for (x0, y0, x1, y1) in ((-0.85, 0.05, -0.75, 0.45), (-0.15, -0.15, 0.0, 0.2), (-0.7, -0.3, -0.25, -0.3)):
        L.cano((x0, y0, z + 0.06), (x1, y1, z + 0.06), 0.06, 'madeira', lados=5)

    # Trailer estacionado com toldo listrado e calço
    tx, ty = 1.3, -0.35
    L.caixa((0.48, 1.0, 0.4), (tx, ty, z1 + 0.1), 'parede', chanfro=0.05)
    L.caixa((0.5, 1.02, 0.08), (tx, ty, z1 + 0.24), 'laranja')
    L.placa(0.6, 0.12, (tx - 0.24, ty + 0.05, z1 + 0.42), 'vidro', 'esquerda')
    L.placa(0.12, 0.24, (tx - 0.24, ty - 0.3, z1 + 0.34), 'madeira_escura', 'esquerda')
    L.placa(0.3, 0.12, (tx, ty - 0.5, z1 + 0.42), 'vidro', 'frente')
    for dy in (-0.05, 0.15):
        L.cilindro(0.08, 0.06, (tx - 0.27, ty + dy, z1 + 0.08), 'escuro', lados=6, rot=(0, 90, 0))
        L.cilindro(0.08, 0.06, (tx + 0.21, ty + dy, z1 + 0.08), 'escuro', lados=6, rot=(0, 90, 0))
    L.cano((tx, ty - 0.5, z1 + 0.12), (tx, ty - 0.75, z1 + 0.08), 0.02, 'metal_escuro', lados=4)   # engate
    L.caixa((0.45, 0.7, 0.025), (tx - 0.46, ty + 0.05, z1 + 0.46), 'telhado_azul', rot=(0, -10, 0))
    for dy in (-0.27, 0.37):
        L.cano((tx - 0.66, ty + dy, z1), (tx - 0.66, ty + dy, z1 + 0.43), 0.012, 'metal', lados=3)
    L.caixa((0.06, 0.2, 0.06), (tx - 0.9, ty + 0.2, z1), 'madeira')      # degrauzinho
    mesa(tx - 0.48, ty + 0.05, z1, 90)

    # Banheiro coletivo no fundo direito
    bx, by = 1.2, 1.45
    L.caixa((1.2, 0.75, 0.5), (bx, by, z), 'parede', chanfro=0.02)
    L.caixa((1.22, 0.77, 0.1), (bx, by, z), 'telhado_verde')
    L.telhado(1.2, 0.75, 0.22, (bx, by, z + 0.5), 'telhado_vermelho', beiral=0.06)
    for x in (bx - 0.3, bx + 0.3):
        L.placa(0.2, 0.32, (x, by - 0.375, z + 0.42), 'madeira', 'frente')
    L.janelas('frente', by - 0.375, z + 0.42, bx - 0.1, bx + 0.1, 1, 0.12, 0.08, 'vidro')
    L.cilindro(0.14, 0.18, (bx + 0.35, by + 0.1, z + 0.62), 'cano', lados=8)          # caixa d'água

    mesa(-1.0, -0.15, z, 10)

    # Pinheiros e árvores em volta da clareira
    for (x, y, h, t) in ((-1.65, 1.65, 0.9, 'pinheiro'), (-0.05, 1.68, 0.8, 'pinheiro'), (1.7, 0.6, 0.85, 'pinheiro'),
                         (-1.68, -1.68, 0.8, 'pinheiro'), (0.35, -1.7, 0.7, 'redonda'), (-1.75, -0.3, 0.7, 'redonda'),
                         (1.7, -1.45, 0.75, 'pinheiro'), (0.4, 0.3, 0.6, 'redonda')):
        L.arvore((x, y, z), h, 'verde_escuro' if t == 'pinheiro' else 'verde', tipo=t)


L.principal(__file__, construir)
