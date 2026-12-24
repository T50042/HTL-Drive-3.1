"""Viveiro de Mudas (1×1): estufa de plástico em arco aberta na frente, com bancadas de bandejas de mudas,
telado de sombrite escuro sobre mais bancadas, canteiros de terra com mudinhas, mudas de árvore em saquinhos
pretas prontas para o plantio e a caixa d'água da irrigação."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO


def arco(meia, alt, esp, comp, pos, cor, n=6):
    """Casca em arco (perfil em x, z) estendida ao longo de Y."""
    fora = [(meia * math.cos(math.pi * k / n), alt * math.sin(math.pi * k / n)) for k in range(n + 1)]
    dentro = [((meia - esp) * math.cos(math.pi * k / n), (alt - esp) * math.sin(math.pi * k / n))
              for k in range(n, -1, -1)]
    return L.prisma(fora + dentro, comp, pos, cor, eixo='Y')


def bancada(x, y, comp, cores=('folha', 'verde')):
    """Bancada de madeira com bandejas de mudas (fileira de tufinhos)."""
    for dy in (-comp / 2 + 0.06, comp / 2 - 0.06):
        L.caixa((0.03, 0.03, 0.14), (x, y + dy, PISO), 'madeira_escura')
    L.caixa((0.22, comp, 0.03), (x, y, PISO + 0.14), 'madeira')
    L.caixa((0.18, comp - 0.06, 0.02), (x, y, PISO + 0.17), 'escuro')
    n = max(2, int(comp / 0.18))
    for i in range(n):
        L.cone(0.065, 0.09, (x, y - comp / 2 + (i + 0.5) * comp / n, PISO + 0.19), cores[i % 2], lados=4)


def construir():
    L.caixa((2.0, 2.0, PISO), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((1.0, 1.55, 0.008), (-0.45, 0.15, PISO), 'piso')

    # Estufa em arco: casca de plástico (branco chapado), costelas de metal e o fundo fechado
    ex, ey, comp = -0.45, 0.17, 1.45
    arco(0.45, 0.55, 0.02, comp, (ex, ey, PISO), 'parede')
    for dy in (-comp / 2 + 0.01, 0.0, comp / 2 - 0.01):
        arco(0.46, 0.56, 0.035, 0.03, (ex, ey + dy, PISO), 'metal_escuro')
    L.prisma([(0.43 * math.cos(math.pi * k / 6), 0.53 * math.sin(math.pi * k / 6)) for k in range(7)], 0.02,
             (ex, ey + comp / 2 - 0.03, PISO), 'parede', eixo='Y')
    L.caixa((0.86, 0.02, 0.06), (ex, ey - comp / 2 + 0.01, PISO), 'metal_escuro')             # soleira
    bancada(ex - 0.17, ey, 1.2)
    bancada(ex + 0.17, ey, 1.2, ('verde', 'flor_amarela'))

    # Telado de sombrite: quatro postes, tela escura em cima e bancadas embaixo
    sx, sy = 0.5, 0.45
    for dx in (-0.38, 0.38):
        for dy in (-0.42, 0.42):
            L.caixa((0.035, 0.035, 0.46), (sx + dx, sy + dy, PISO), 'madeira_escura')
    L.caixa((0.82, 0.9, 0.015), (sx, sy, PISO + 0.46), 'escuro')
    L.caixa((0.82, 0.015, 0.14), (sx, sy - 0.45, PISO + 0.32), 'escuro')               # aba da frente
    bancada(sx - 0.17, sy, 0.75, ('folha', 'verde'))
    bancada(sx + 0.17, sy, 0.75, ('verde', 'folha'))

    # Canteiros de terra com mudinhas (frente à direita)
    for i, x in enumerate((0.3, 0.72)):
        L.caixa((0.32, 0.5, 0.07), (x, -0.55, PISO), 'madeira')
        L.caixa((0.28, 0.46, 0.012), (x, -0.55, PISO + 0.07), 'terra')
        for j in range(3):
            L.cone(0.05, 0.08, (x, -0.72 + j * 0.17, PISO + 0.08), 'verde' if (i + j) % 2 else 'folha', lados=4)

    # Mudas de árvore em saquinhos pretos, prontas para o plantio (frente da estufa)
    for (x, y) in ((-0.72, -0.78), (-0.55, -0.8), (-0.38, -0.78), (-0.64, -0.65), (-0.46, -0.66)):
        L.cilindro(0.05, 0.08, (x, y, PISO), 'escuro', lados=5)
        L.cano((x, y, PISO + 0.08), (x, y, PISO + 0.17), 0.008, 'madeira', lados=3)
        L.esfera(0.06, (x, y, PISO + 0.21), 'verde_escuro', sub=0)

    # Caixa d'água da irrigação e regador
    L.caixa((0.22, 0.22, 0.32), (0.78, 0.82, PISO), 'madeira_escura')
    L.cilindro(0.15, 0.17, (0.78, 0.82, PISO + 0.32), 'telhado_azul', lados=8, r_topo=0.13)
    L.cano((0.78, 0.7, PISO + 0.35), (0.78, 0.7, PISO + 0.46), 0.012, 'cano', lados=4)
    L.cano((0.78, 0.7, PISO + 0.46), (0.5, 0.45, PISO + 0.46), 0.012, 'cano', lados=4)
    L.cilindro(0.04, 0.06, (0.05, -0.85, PISO), 'verde_garrafa', lados=6)
    L.cano((0.05, -0.85, PISO + 0.05), (0.13, -0.85, PISO + 0.09), 0.01, 'verde_garrafa', lados=3)

    A.moita((-0.88, -0.88, PISO), 0.09, 'verde')
    A.moita((0.88, -0.15, PISO), 0.09, 'folha')


L.principal(__file__, construir)
