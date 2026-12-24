"""Armazém de Grãos (2×2): três silos metálicos altos de teto cônico, a torre do elevador de caçamba com os
tubos inclinados que enchem cada silo, a moega coberta onde o caminhão graneleiro despeja a soja e o escritório
com a balança na entrada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO


def silo(x, y, r, h):
    """Silo metálico: corpo cilíndrico, uma cinta, teto cônico e escadinha."""
    L.cilindro(r, h + 0.08, (x, y, PISO), 'metal', lados=10)
    L.cilindro(r + 0.012, 0.05, (x, y, PISO + 0.08 + h * 0.55), 'metal_escuro', lados=10)
    L.cilindro(r + 0.04, r * 0.55, (x, y, PISO + 0.08 + h), 'metal_escuro', lados=10, r_topo=0.07)
    L.caixa((0.08, 0.02, h), (x - r * 0.35, y - r * 0.95, PISO + 0.08), 'metal_escuro')    # escada
    return PISO + 0.08 + h + r * 0.55


def construir():
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((3.4, 2.3, 0.01), (0.1, 0.25, PISO), 'piso')                                    # pátio
    L.caixa((1.0, 1.9, 0.01), (-0.9, -1.0, PISO), 'terra')                                  # chegada de terra

    # Silos ao fundo e a torre do elevador no meio
    topos = [((x, y), silo(x, y, r, h)) for (x, y, r, h) in
             ((-1.25, 1.05, 0.55, 1.6), (0.05, 1.25, 0.55, 1.6), (1.3, 1.05, 0.45, 1.25))]
    tx, ty, th = 0.55, 0.05, 2.55
    L.caixa((0.2, 0.2, th), (tx, ty, PISO), 'amarelo')
    L.caixa((0.32, 0.34, 0.22), (tx, ty, PISO + th), 'metal_escuro', chanfro=0.02)            # cabeça do elevador
    L.prisma([(-0.18, 0), (0.18, 0), (0, 0.12)], 0.34, (tx, ty, PISO + th + 0.22), 'telhado_azul', eixo='X')
    for (x, y), z in topos:
        L.cano((tx, ty, PISO + th + 0.05), (x, y, z + 0.02), 0.035, 'metal', lados=5)
    L.cano((tx, ty, PISO + 1.5), (-0.5, 0.65, PISO + 1.0), 0.03, 'metal', lados=5)           # duto do secador
    # Secador de grãos (torre baixa) ao lado do elevador
    L.caixa((0.42, 0.42, 1.1), (-0.45, 0.25, PISO), 'parede', chanfro=0.02)
    L.caixa((0.44, 0.44, 0.08), (-0.45, 0.25, PISO + 0.75), 'laranja')
    L.caixa((0.48, 0.48, 0.06), (-0.45, 0.25, PISO + 1.1), 'metal_escuro')

    # Moega coberta: grelha escura no chão + telhadinho em quatro postes
    mx, my = 0.55, -0.55
    L.caixa((0.8, 0.6, 0.02), (mx, my, PISO), 'escuro')
    for i in range(3):
        L.caixa((0.02, 0.56, 0.012), (mx - 0.2 + i * 0.2, my, PISO + 0.02), 'metal_escuro')
    for dx in (-0.38, 0.38):
        for dy in (-0.28, 0.28):
            L.caixa((0.05, 0.05, 0.62), (mx + dx, my + dy, PISO), 'metal_escuro')
    L.telhado(0.82, 0.62, 0.14, (mx, my, PISO + 0.62), 'telhado_azul', beiral=0.06, eixo='X')
    L.cano((mx, my + 0.2, PISO), (tx, ty, PISO + 0.4), 0.04, 'metal', lados=5)              # rosca até o pé

    # Caminhão graneleiro chegando com soja
    A.caminhao((-0.9, -1.05), giro=0, tipo='graneleiro', cor='telhado_azul', carga='cana_seca')

    # Escritório e balança na entrada (frente à direita)
    ox, oy = 1.4, -1.35
    L.caixa((0.75, 0.55, 0.5), (ox, oy, PISO), 'parede', chanfro=0.02)
    L.telhado(0.75, 0.55, 0.18, (ox, oy, PISO + 0.5), 'telhado_vermelho', beiral=0.08, eixo='X')
    L.placa(0.16, 0.32, (ox - 0.18, oy - 0.275, PISO + 0.34), 'madeira', 'frente')
    L.placa(0.24, 0.16, (ox + 0.12, oy - 0.275, PISO + 0.38), 'vidro', 'frente')
    L.placa(0.2, 0.16, (ox + 0.375, oy, PISO + 0.38), 'vidro', 'direita')
    L.caixa((0.56, 1.0, 0.025), (0.55, -1.4, PISO), 'concreto_escuro')                      # balança
    for s in (-1, 1):
        L.caixa((0.04, 1.0, 0.03), (0.55 + s * 0.28, -1.4, PISO), 'amarelo')

    # Verde em volta
    for (x, y, h) in ((-1.7, -0.2, 0.7), (1.75, 0.0, 0.6), (-1.75, -1.7, 0.55)):
        A.arvore((x, y, PISO), h, 'verde_escuro')
    for (x, y) in ((1.75, 1.85), (-0.3, -1.75), (1.85, -0.55)):
        A.moita((x, y, PISO), 0.13, 'verde')


L.principal(__file__, construir)
