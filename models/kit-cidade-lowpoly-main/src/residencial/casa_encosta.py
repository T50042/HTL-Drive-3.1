"""Casa na encosta (peça 2×2): tile de rampa de terreno com uma casa branca de janelas azuis assentada no morro,
telhado de duas águas, varanda de madeira e escada lateral; do lado baixo fica o porão aberto sobre pilares,
usado como depósito de lenha, caixotes e tambor, com o muro de arrimo de pedra ao fundo."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

TOPO = 0.6      # mesma altura do morro e da rampa
Z0 = 0.66       # piso do térreo da casa


def chao(y):
    """Altura da grama da rampa em y (0 na borda -Y, 0,6 na borda +Y)."""
    return TOPO * (y + 1) / 2


def terreno():
    """Mesmo perfil de `terreno/rampa`: cunha de pedra, terra e lâmina de grama inclinada."""
    g = R.GRAMA
    L.prisma([(-1, R.BASE), (1, R.BASE), (1, 0.2)], 2, (0, 0, 0), 'pedra', eixo='X')
    L.prisma([(-1, R.BASE), (1, 0.2), (1, TOPO - g), (-1, -g)], 2, (0, 0, 0), 'terra', eixo='X')
    L.prisma([(-1, -g), (1, TOPO - g), (1, TOPO), (-1, 0)], 2, (0, 0, 0), 'grama', eixo='X')


def construir():
    terreno()
    x0, x1, y0, y1 = -0.6, 0.6, -0.42, 0.56
    cy = (y0 + y1) / 2
    # Porão aberto: pilares de concreto e muro de arrimo de pedra no fundo
    for y in (0.08,):
        for x in (x0 + 0.03, -0.1, 0.3, x1 - 0.03):
            L.caixa((0.06, 0.06, Z0 - 0.06 - chao(y) + 0.05), (x, y, chao(y) - 0.05), 'concreto')
    yb = y1 - 0.06
    L.caixa((x1 - x0, 0.12, Z0 - 0.06 - chao(yb - 0.06) + 0.05), (0, yb, chao(yb - 0.06) - 0.05), 'pedra')
    # Depósito no porão: lenha, caixotes e tambor
    for i, dz in enumerate((0, 0.06, 0.12)):
        L.caixa((0.34 - i * 0.06, 0.16, 0.06), (-0.36, -0.5, chao(-0.58) + dz), 'madeira_escura')
    zl = chao(-0.58) + 0.18 + 0.025
    for (y, dz) in ((-0.54, 0), (-0.46, 0), (-0.5, 0.045)):                                      # toras por cima
        L.cilindro(0.025, 0.22, (-0.47, y, zl + dz), 'madeira', lados=5, rot=(0, 90, 0))
    L.caixa((0.16, 0.14, 0.12), (0.08, -0.5, chao(-0.57)), 'madeira', chanfro=0.006)
    L.caixa((0.12, 0.12, 0.1), (0.08, -0.5, chao(-0.57) + 0.12), 'madeira', chanfro=0.006)
    L.cilindro(0.065, 0.16, (0.36, -0.48, chao(-0.55)), 'cano', lados=8)
    L.caixa((0.14, 0.02, 0.2), (-0.14, -0.3, chao(-0.31)), 'metal_escuro', rot=(-10, 0, 0))        # enxada encostada
    # Laje do piso e varanda na frente
    yv = y0 - 0.24
    L.caixa((x1 - x0 + 0.04, y1 - y0 + 0.04, 0.06), (0, cy, Z0 - 0.06), 'concreto')
    L.caixa((x1 - x0 + 0.04, y0 - yv, 0.06), (0, (y0 + yv) / 2, Z0 - 0.06), 'madeira')
    for x in (x0 + 0.03, x1 - 0.03):
        L.caixa((0.06, 0.06, Z0 - 0.06 - chao(yv + 0.03) + 0.05), (x, yv + 0.03, chao(yv + 0.03) - 0.05),
                'concreto')
    # Corpo da casa
    alt = 0.55
    L.caixa((x1 - x0, y1 - y0, alt), (0, cy, Z0), 'parede', chanfro=0.02)
    L.caixa((x1 - x0 + 0.02, y1 - y0 + 0.02, 0.04), (0, cy, Z0), 'concreto_escuro')
    L.telhado(x1 - x0, y1 - y0, 0.36, (0, cy, Z0 + alt), 'telhado_vermelho', beiral=0.1)
    L.caixa((0.12, 0.12, 0.42), (0.3, cy + 0.2, Z0 + alt), 'parede', chanfro=0.01)               # chaminé do fogão
    L.caixa((0.16, 0.16, 0.03), (0.3, cy + 0.2, Z0 + alt + 0.42), 'concreto_escuro')
    L.placa(0.2, 0.38, (-0.12, y0, Z0 + 0.19), 'madeira', 'frente')
    L.janelas('frente', y0, Z0 + 0.32, -0.5, -0.3, 1, 0.18, 0.22, moldura='telhado_azul')
    L.janelas('frente', y0, Z0 + 0.32, 0.12, 0.42, 2, 0.16, 0.22, moldura='telhado_azul')
    L.janelas('direita', x1, Z0 + 0.32, cy - 0.25, cy + 0.25, 2, 0.16, 0.2, moldura='telhado_azul')
    L.janelas('esquerda', x0, Z0 + 0.32, cy - 0.2, cy + 0.2, 1, 0.16, 0.2, moldura='telhado_azul')
    L.janelas('tras', y1, Z0 + 0.32, -0.3, 0.1, 1, 0.16, 0.2, moldura='telhado_azul')
    L.placa(0.18, 0.36, (0.3, y1, Z0 + 0.18), 'madeira', 'tras')
    # Varanda: guarda-corpo de madeira e cobertura
    L.caixa((x1 - x0 + 0.04, 0.03, 0.03), (0, yv + 0.015, Z0 + 0.2), 'madeira_escura')
    L.caixa((0.03, y0 - yv, 0.03), (x0 - 0.005, (y0 + yv) / 2, Z0 + 0.2), 'madeira_escura')
    for x in (x0 + 0.01, -0.1, 0.3):
        L.caixa((0.04, 0.04, 0.46), (x, yv + 0.02, Z0), 'madeira')
    L.caixa((x1 - x0 + 0.1, y0 - yv + 0.1, 0.03), (0, (y0 + yv) / 2 - 0.03, Z0 + 0.47), 'telhado_vermelho',
            rot=(-10, 0, 0))
    # Escada lateral descendo da varanda até o morro, com corrimão
    xs, ya, yb2 = x1 + 0.13, yv + 0.04, 0.32
    za, zb = Z0, chao(yb2)
    comp = yb2 - ya
    ang = -math.degrees(math.atan2(za - zb, comp))
    L.caixa((0.22, math.hypot(comp, za - zb), 0.05), (xs, (ya + yb2) / 2, (za + zb) / 2 - 0.05), 'concreto',
            rot=(ang, 0, 0))
    for i in range(1, 5):
        t = i / 5
        L.caixa((0.22, 0.04, 0.025), (xs, ya + comp * t, za + (zb - za) * t - 0.015), 'concreto_escuro')
    L.cano((xs + 0.1, ya, za + 0.2), (xs + 0.1, yb2, zb + 0.2), 0.01, 'madeira_escura', lados=4)
    for (y, z) in ((ya, za), (yb2, zb)):
        L.caixa((0.03, 0.03, 0.2), (xs + 0.1, y, z), 'madeira_escura')
    # Quintal no morro
    L.arvore((-0.78, -0.72, chao(-0.72)), 0.55, 'verde')
    L.arvore((0.8, 0.75, chao(0.75)), 0.5, 'verde_escuro')
    L.arbusto((-0.8, 0.6, chao(0.6)), 0.12, 'verde_escuro')
    L.arbusto((0.55, -0.82, chao(-0.82)), 0.1, 'folha')
    R.capim(-0.3, -0.85, 0.1, chao(-0.85))
    R.capim(0.2, 0.85, 0.1, chao(0.85))


L.principal(__file__, construir)
