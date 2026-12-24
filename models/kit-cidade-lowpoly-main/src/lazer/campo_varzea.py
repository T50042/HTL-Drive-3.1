"""Campo de Várzea (2×2): campo de terra batida com grama falhada e linhas de cal, traves de ferro, alambrado
baixo, bancos de reservas cobertos, arquibancadinha de madeira e vestiário de tijolo no canto."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def trave(x, z, sx):
    """Trave de ferro branco com rede indicada por duas hastes de fundo."""
    for y in (-0.33, 0.33):
        L.cano((x, y - 0.125, z), (x, y - 0.125, z + 0.3), 0.02, 'parede', lados=4)
    L.cano((x, -0.475, z + 0.3), (x, 0.205, z + 0.3), 0.02, 'parede', lados=4)
    for y in (-0.33, 0.33):
        L.cano((x, y - 0.125, z + 0.3), (x + sx * 0.18, y - 0.125, z), 0.01, 'metal', lados=3)


def banco_reservas(x, y, z):
    """Banco de reservas: abrigo de madeira com teto azul inclinado, aberto para o campo (+Y)."""
    L.caixa((0.6, 0.1, 0.07), (x, y, z), 'madeira')
    L.caixa((0.62, 0.04, 0.32), (x, y - 0.08, z), 'madeira_escura')
    for dx in (-0.3, 0.3):
        L.caixa((0.03, 0.2, 0.3), (x + dx, y - 0.02, z), 'madeira_escura')
    L.caixa((0.7, 0.3, 0.03), (x, y - 0.02, z + 0.31), 'telhado_azul', rot=(-8, 0, 0))


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    z = 0.08
    fy = -0.13                                   # centro do campo
    L.caixa((3.4, 2.3, 0.02), (0, fy, z), 'verde')
    z1 = z + 0.02
    # Grama falhada: terra batida exposta na boca das traves, no meio e em trilhas de jogo
    for (x, y, w, d, r) in ((-1.35, fy, 0.55, 0.8, 8), (1.33, fy + 0.05, 0.6, 0.75, -10), (0.05, fy, 0.75, 0.6, 25),
                            (-0.65, fy - 0.55, 0.7, 0.3, -18), (0.7, fy + 0.5, 0.65, 0.28, 14),
                            (-0.55, fy + 0.7, 0.35, 0.22, 35), (0.75, fy - 0.8, 0.4, 0.2, -30)):
        L.caixa((w, d, 0.012), (x, y, z1), 'terra', rot=(0, 0, r))
    # Linhas de cal: contorno, meio de campo, círculo central e áreas
    zl = z1 + 0.013
    for dy in (-1.05, 1.05):
        L.caixa((3.2, 0.03, 0.005), (0, fy + dy, zl), 'parede')
    for sx in (-1, 1):
        L.caixa((0.03, 2.1, 0.005), (sx * 1.6, fy, zl), 'parede')
        L.caixa((0.42, 0.03, 0.005), (sx * 1.39, fy - 0.45, zl), 'parede')
        L.caixa((0.42, 0.03, 0.005), (sx * 1.39, fy + 0.45, zl), 'parede')
        L.caixa((0.03, 0.93, 0.005), (sx * 1.18, fy, zl), 'parede')
    L.caixa((0.03, 2.1, 0.005), (0, fy, zl), 'parede')
    L.anel(0.32, 0.29, 0.005, (0, fy, zl), 'parede', lados=10)
    trave(-1.6, z1, -1)
    trave(1.6, z1, 1)

    # Alambrado baixo em volta do campo
    L.cerca(-1.85, -1.42, 1.85, 1.15, alt=0.24, cor='metal')

    # Arquibancadinha de madeira no fundo, virada para o campo
    ax, ay = -0.2, 1.55
    for i, (d, h) in enumerate(((0.54, 0.1), (0.36, 0.2), (0.18, 0.3))):
        L.caixa((1.8, d, h), (ax, ay + (0.54 - d) / 2, z), 'madeira', chanfro=0.01 if i == 0 else 0.0)
    for dx in (-0.85, 0.0, 0.85):
        L.caixa((0.06, 0.06, 0.5), (ax + dx, ay + 0.25, z), 'madeira_escura')
    L.caixa((1.8, 0.04, 0.04), (ax, ay + 0.25, z + 0.48), 'madeira_escura')    # guarda-corpo

    # Bancos de reservas na frente, do lado de fora do alambrado
    banco_reservas(-0.55, -1.6, z)
    banco_reservas(0.55, -1.6, z)

    # Vestiário de tijolo no canto (telhado de fibrocimento)
    vx, vy = -1.5, -1.55
    L.caixa((0.75, 0.6, 0.42), (vx, vy, z), 'telhado_vermelho', chanfro=0.02)
    L.telhado(0.75, 0.6, 0.14, (vx, vy, z + 0.42), 'concreto', beiral=0.05)
    L.placa(0.2, 0.3, (vx + 0.2, vy - 0.3, z + 0.3), 'madeira_escura', 'frente')
    L.placa(0.18, 0.08, (vx + 0.375, vy, z + 0.33), 'escuro', 'direita')
    L.cilindro(0.11, 0.14, (vx - 0.2, vy, z + 0.5), 'cano', lados=8)                 # caixa d'água

    # Árvores e arbustos nos cantos
    L.arvore((1.6, 1.6, z), 0.85, 'verde_escuro')
    L.arvore((1.55, -1.65, z), 0.75, 'verde')
    L.arbusto((-1.7, 1.75, z), 0.16, 'folha')


L.principal(__file__, construir)
