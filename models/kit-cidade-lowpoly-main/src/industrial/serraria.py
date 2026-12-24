"""Serraria (2×2): galpão aberto de madeira e telha de zinco com a serra de fita azul e o carro porta-toras nos trilhos,
pilhas de toras com o topo cortado à mostra, pilhas de tábuas tabicadas, monte de serragem e eucaliptos no fundo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def tora(x, y, z, comp, r=0.1, eixo='Y', topo=True):
    """Tora deitada (casca escura) com o topo de corte claro virado para a frente (-Y) ou para a direita (+X)."""
    if eixo == 'Y':
        L.cilindro(r, comp, (x, y + comp / 2, z + r), 'madeira_escura', lados=6, rot=(90, 0, 0))
        if topo:
            L.cilindro(r * 0.85, 0.012, (x, y - comp / 2, z + r), 'cavaco', lados=6, rot=(90, 0, 0))
    else:
        L.cilindro(r, comp, (x - comp / 2, y, z + r), 'madeira_escura', lados=6, rot=(0, 90, 0))
        if topo:
            L.cilindro(r * 0.85, 0.012, (x + comp / 2, y, z + r), 'cavaco', lados=6, rot=(0, 90, 0))


def tabuas(x, y, z, larg, prof, camadas, cor='cavaco'):
    """Pilha de tábuas tabicada: camadas de tábuas com sarrafos escuros entre elas."""
    for k in range(camadas):
        zk = z + k * 0.075
        L.caixa((larg, prof, 0.055), (x, y, zk), cor if k % 2 == 0 else 'madeira')
        if k < camadas - 1:
            for sx in (-1, 1):
                L.caixa((0.04, prof + 0.02, 0.02), (x + sx * larg * 0.35, y, zk + 0.055), 'madeira_escura')


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((3.8, 3.1, 0.01), (0.0, -0.35, piso), 'terra')
    p = piso + 0.01

    # Galpão aberto: esteios de madeira, fundo fechado de tábuas, telha de zinco em duas águas
    gx, gy, gw, gd, gh = 0.3, 0.55, 2.0, 1.3, 0.92
    for sx in (-1, 0, 1):
        for sy in (-1, 1):
            L.caixa((0.07, 0.07, gh), (gx + sx * (gw / 2 - 0.05), gy + sy * (gd / 2 - 0.05), p), 'madeira_escura')
    L.caixa((gw - 0.1, 0.04, gh * 0.5), (gx, gy + gd / 2 - 0.05, p), 'madeira')
    L.telhado(gw, gd, 0.3, (gx, gy, p + gh), 'metal_escuro', beiral=0.1, eixo='X')
    L.caixa((gw + 0.22, 0.04, 0.04), (gx, gy, p + gh + 0.28), 'metal')           # cumeeira
    L.caixa((gw - 0.1, gd - 0.1, 0.01), (gx, gy, p), 'concreto_escuro')                 # piso do galpão
    # Serra de fita: coluna, volantes, lâmina
    sx_, sy_ = gx + 0.25, gy + 0.05
    L.caixa((0.16, 0.18, 0.8), (sx_, sy_, p), 'telhado_azul', chanfro=0.01)
    for z in (0.18, 0.7):
        L.cilindro(0.15, 0.05, (sx_ - 0.13, sy_ - 0.09, p + z), 'metal_escuro', lados=8, rot=(90, 0, 0))
    L.caixa((0.02, 0.01, 0.52), (sx_ - 0.27, sy_ - 0.12, p + 0.18), 'metal')
    # Carro porta-toras nos trilhos, com tora sendo serrada
    for dy in (-0.1, 0.1):
        L.caixa((1.9, 0.03, 0.03), (gx - 0.05, sy_ - 0.45 + dy, p), 'metal_escuro')
    L.caixa((0.6, 0.3, 0.08), (gx - 0.55, sy_ - 0.45, p + 0.03), 'amarelo')
    tora(gx - 0.5, sy_ - 0.45, p + 0.11, 0.9, r=0.12, eixo='X')

    # Pilhas de toras (topos claros virados para a rua)
    bx, by = -1.25, -0.25
    for k, n in enumerate((3, 2, 1)):
        for i in range(n):
            x = bx + (i - (n - 1) / 2) * 0.22
            tora(x, by, p + k * 0.18, 1.1, r=0.11)
    for i in range(3):
        tora(-1.4 + i * 0.22, 1.25, p, 0.9, r=0.11, topo=False)
    for i in range(2):
        tora(-1.29 + i * 0.22, 1.25, p + 0.18, 0.9, r=0.11, topo=False)
    for x in (bx - 0.36, bx + 0.36):                                                 # estacas da pilha
        L.caixa((0.04, 0.04, 0.5), (x, by - 0.45, p), 'madeira')

    # Pilhas de tábuas prontas
    tabuas(0.55, -0.75, p, 0.85, 0.42, 4)
    tabuas(0.55, -1.35, p, 0.85, 0.42, 3, cor='areia')
    tabuas(1.55, -1.2, p, 0.4, 0.75, 3)
    # Monte de serragem saindo pela lateral do galpão
    L.cilindro(0.42, 0.2, (1.55, -0.2, p), 'bagaco', lados=8, r_topo=0.18, rot=(0, 0, 10))
    L.cupula(0.18, (1.55, -0.2, p + 0.2), 'bagaco', lados=8, aneis=2)
    L.cano((gx + 0.95, gy - 0.3, p + 0.6), (1.5, -0.12, p + 0.4), 0.05, 'metal', lados=6)
    # Eucaliptos no fundo e uma árvore na frente
    for (x, y, a) in ((-1.65, 1.7, 0.95), (1.65, 1.7, 0.8)):
        L.arvore((x, y, piso), a, 'verde_escuro', tipo='pinheiro')
    L.arvore((-1.7, -1.7, piso), 0.6, 'verde')


L.principal(__file__, construir)
