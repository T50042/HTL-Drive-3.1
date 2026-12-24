"""Granja de Aves (2×2): dois aviários compridos e baixos com cortinas laterais (uma amarela, outra azul) e
os exaustores na ponta da frente (nós "pas_1" a "pas_4"), silos de ração com o cano entrando no galpão,
caixa d'água alta que abastece os bebedouros, composteira coberta com as leiras de cama e escritório na entrada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO


def aviario(x, y, comp, larg, cortina, n0):
    """Galpão baixo: mureta, cortina colorida dos dois lados, telhado de metal e dois exaustores na frente."""
    y0 = y - comp / 2
    L.caixa((larg, comp, 0.4), (x, y, PISO), 'parede', chanfro=0.015)
    L.caixa((larg + 0.02, comp - 0.24, 0.22), (x, y, PISO + 0.1), cortina)
    L.telhado(larg, comp, 0.2, (x, y, PISO + 0.4), 'metal', beiral=0.035, eixo='Y')
    L.caixa((0.12, comp + 0.06, 0.05), (x, y, PISO + 0.56), 'metal_escuro')               # lanternim
    for i, dx in enumerate((-0.18, 0.18)):
        cx, cz = x + dx, PISO + 0.22
        L.caixa((0.28, 0.03, 0.28), (cx, y0 - 0.005, cz - 0.14), 'escuro')               # moldura
        pas = [L.caixa((0.24, 0.015, 0.05), (cx, y0 - 0.03, cz - 0.025), 'metal', rot=(0, 45, 0)),
               L.caixa((0.24, 0.015, 0.05), (cx, y0 - 0.03, cz - 0.025), 'metal', rot=(0, -45, 0))]
        L.animar(pas, f'pas_{n0 + i}', (cx, y0 - 0.03, cz))


def silo_racao(x, y):
    """Silo de ração pequeno: fundo em funil sobre dois pés, corpo e tampa cônica."""
    for dx in (-0.12, 0.12):
        L.caixa((0.03, 0.03, 0.3), (x + dx, y, PISO), 'metal_escuro')
    L.cilindro(0.03, 0.16, (x, y, PISO + 0.14), 'metal', lados=8, r_topo=0.15)
    L.cilindro(0.15, 0.42, (x, y, PISO + 0.3), 'metal', lados=8)
    L.cilindro(0.16, 0.1, (x, y, PISO + 0.72), 'metal_escuro', lados=8, r_topo=0.03)


def construir():
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((0.55, 2.6, 0.01), (0.55, -0.7, PISO), 'terra')                                 # estradinha
    L.caixa((2.1, 3.5, 0.008), (-0.9, 0.15, PISO), 'piso')                                 # calçada dos galpões

    aviario(-1.45, 0.15, 3.3, 0.78, 'amarelo', 1)
    aviario(-0.45, 0.15, 3.3, 0.78, 'telhado_azul', 3)

    # Silos de ração encostados no segundo galpão, com o cano de alimentação
    for y in (0.55, 1.25):
        silo_racao(0.35, y)
        L.cano((0.35, y, PISO + 0.62), (-0.05, y, PISO + 0.3), 0.025, 'metal_escuro', lados=4)

    # Caixa d'água alta: abastece os bebedouros dos galpões
    wx, wy = 1.45, 0.05
    for dx in (-0.18, 0.18):
        for dy in (-0.18, 0.18):
            L.caixa((0.04, 0.04, 0.75), (wx + dx, wy + dy, PISO), 'madeira_escura')
    L.caixa((0.48, 0.48, 0.04), (wx, wy, PISO + 0.75), 'madeira')
    L.cilindro(0.22, 0.28, (wx, wy, PISO + 0.79), 'telhado_azul', lados=8, r_topo=0.2)
    L.cilindro(0.21, 0.04, (wx, wy, PISO + 1.07), 'parede', lados=8)
    L.cano((wx - 0.2, wy, PISO + 0.82), (wx - 0.2, wy, PISO + 0.02), 0.02, 'cano', lados=4)
    L.cano((wx - 0.2, wy, PISO + 0.02), (-0.05, wy, PISO + 0.02), 0.02, 'cano', lados=4)

    # Composteira coberta: três baias com leiras de cama de frango virando adubo
    cx, cy = 1.25, 1.35
    L.caixa((1.25, 0.8, 0.03), (cx, cy, PISO), 'concreto')
    for dx in (-0.6, -0.2, 0.2, 0.6):
        L.caixa((0.04, 0.7, 0.18), (cx + dx, cy + 0.03, PISO + 0.03), 'concreto_escuro')
    for i, cor in enumerate(('cavaco', 'terra', 'composto')):
        L.prisma([(-0.3, 0), (0.3, 0), (0.18, 0.14), (-0.18, 0.14)], 0.32, (cx - 0.4 + i * 0.4, cy + 0.03,
                 PISO + 0.03), cor, eixo='Y')
    for dx in (-0.6, 0.6):
        for dy in (-0.36, 0.36):
            L.caixa((0.04, 0.04, 0.6), (cx + dx, cy + dy, PISO), 'madeira_escura')
    L.telhado(1.25, 0.8, 0.16, (cx, cy, PISO + 0.6), 'telhado_verde', beiral=0.06, eixo='X')

    # Escritório / vestiário na entrada, com o arco de desinfecção na estrada
    ox, oy = 1.35, -1.35
    L.caixa((0.75, 0.55, 0.46), (ox, oy, PISO), 'creme', chanfro=0.02)
    L.telhado(0.75, 0.55, 0.16, (ox, oy, PISO + 0.46), 'telhado_vermelho', beiral=0.08, eixo='X')
    L.placa(0.16, 0.3, (ox - 0.18, oy - 0.275, PISO + 0.32), 'madeira', 'frente')
    L.placa(0.24, 0.15, (ox + 0.12, oy - 0.275, PISO + 0.35), 'vidro', 'frente')
    L.placa(0.2, 0.15, (ox + 0.375, oy, PISO + 0.35), 'vidro', 'direita')
    for dx in (-0.32, 0.32):
        L.caixa((0.04, 0.04, 0.5), (0.55 + dx, -1.2, PISO), 'metal_escuro')
    L.caixa((0.68, 0.05, 0.05), (0.55, -1.2, PISO + 0.5), 'cano')

    for (x, y, h) in ((1.8, -0.6, 0.6), (0.4, -1.85, 0.5)):
        A.arvore((x, y, PISO), h, 'verde_escuro')
    for (x, y) in ((1.85, 0.75), (0.95, -0.3), (-1.0, -1.8)):
        A.moita((x, y, PISO), 0.12, 'verde')


L.principal(__file__, construir)
