"""Alambique (2×2): engenho de cachaça com galpão aberto de telha e mureta de tijolo, alambique de cobre sobre a
fornalha com capelo e pescoço até a serpentina, dornas de fermentação, barris de madeira deitados, moenda com volante
vermelho, monte de bagaço e canavial ao lado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402



def barril(x, y, z, comp=0.3, r=0.1):
    """Barril deitado ao longo de Y, com cinta escura no meio."""
    L.cilindro(r, comp, (x, y + comp / 2, z + r), 'madeira', lados=7, rot=(90, 0, 0))
    L.cilindro(r + 0.01, 0.04, (x, y + 0.02, z + r), 'madeira_escura', lados=7, rot=(90, 0, 0))


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((2.85, 3.9, 0.01), (-0.55, 0.0, piso), 'terra')
    p = piso + 0.01

    # Galpão do engenho: mureta de tijolo, esteios, telha colonial em duas águas
    gx, gy, gw, gd, gh = -0.65, 0.75, 2.4, 1.4, 0.98
    L.caixa((gw, gd, 0.02), (gx, gy, p), 'concreto_escuro')
    L.caixa((gw, 0.08, gh), (gx, gy + gd / 2 - 0.04, p), 'telhado_vermelho', chanfro=0.01)    # parede do fundo
    L.caixa((0.08, gd, 0.25), (gx - gw / 2 + 0.04, gy, p), 'telhado_vermelho')
    L.caixa((0.08, gd, 0.25), (gx + gw / 2 - 0.04, gy, p), 'telhado_vermelho')
    for sx in (-1, 0, 1):
        L.caixa((0.08, 0.08, gh), (gx + sx * (gw / 2 - 0.04), gy - gd / 2 + 0.04, p), 'madeira_escura')
    for sx in (-1, 1):
        L.caixa((0.08, 0.08, gh), (gx + sx * (gw / 2 - 0.04), gy, p), 'madeira_escura')
    L.telhado(gw, gd, 0.42, (gx, gy, p + gh), 'telhado_vermelho', beiral=0.12, eixo='X')
    L.caixa((gw + 0.04, 0.06, 0.05), (gx, gy, p + gh + 0.4), 'madeira_escura')                 # cumeeira

    # Alambique de cobre: fornalha de tijolo, panela, capelo, pescoço de cisne e serpentina
    ax, ay = gx + gw / 2 - 0.42, gy - gd / 2 + 0.3
    L.caixa((0.56, 0.56, 0.2), (ax, ay, p), 'telhado_vermelho', chanfro=0.01)
    L.caixa((0.16, 0.02, 0.1), (ax, ay - 0.29, p + 0.04), 'escuro')
    L.cilindro(0.24, 0.18, (ax, ay, p + 0.2), 'cobre', lados=10)
    L.cupula(0.24, (ax, ay, p + 0.38), 'cobre', lados=10, aneis=2)
    L.cilindro(0.05, 0.14, (ax, ay, p + 0.58), 'cobre', lados=6)
    L.cilindro(0.1, 0.1, (ax, ay, p + 0.68), 'cobre', lados=8, r_topo=0.05)                    # capelo
    L.cano((ax - 0.02, ay, p + 0.74), (ax - 0.55, ay, p + 0.5), 0.025, 'cobre', lados=5)        # pescoço
    L.cilindro(0.15, 0.45, (ax - 0.62, ay, p), 'madeira', lados=8)                              # serpentina (dorna d'água)
    L.cilindro(0.16, 0.03, (ax - 0.62, ay, p + 0.3), 'madeira_escura', lados=8)
    L.cano((ax - 0.72, ay - 0.1, p + 0.08), (ax - 0.8, ay - 0.3, p + 0.08), 0.015, 'cobre', lados=4)
    L.cilindro(0.06, 0.1, (ax - 0.8, ay - 0.34, p), 'madeira_escura', lados=6)                    # balde da cachaça
    # Dornas de fermentação
    for dx in (0.35, 0.75):
        L.cilindro(0.17, 0.38, (gx + dx, gy + 0.3, p), 'madeira', lados=8)
        L.cilindro(0.18, 0.03, (gx + dx, gy + 0.3, p + 0.3), 'metal_escuro', lados=8)
    # Barris deitados em duas fileiras na frente do galpão
    for i in range(3):
        barril(gx - 0.45 + i * 0.22, gy - gd / 2 - 0.25, p + 0.04)
    for i in range(2):
        barril(gx - 0.34 + i * 0.22, gy - gd / 2 - 0.25, p + 0.22)
    for dy in (-0.1, 0.1):
        L.caixa((0.75, 0.04, 0.04), (gx - 0.23, gy - gd / 2 - 0.25 + dy, p), 'madeira_escura')

    # Moenda com volante vermelho, cana cortada e bagaço
    mx, my = -1.25, -0.85
    L.caixa((0.42, 0.3, 0.2), (mx, my, p), 'concreto', chanfro=0.01)
    L.caixa((0.36, 0.26, 0.2), (mx, my, p + 0.2), 'telhado_verde')
    for (dz, dy) in ((0.27, -0.07), (0.27, 0.07), (0.37, 0.0)):
        L.cilindro(0.05, 0.44, (mx - 0.22, my + dy, p + dz), 'metal_escuro', lados=6, rot=(0, 90, 0))
    L.cilindro(0.26, 0.04, (mx + 0.22, my, p + 0.3), 'vermelho', lados=10, rot=(0, 90, 0))     # volante
    L.cilindro(0.08, 0.05, (mx + 0.25, my, p + 0.3), 'metal_escuro', lados=6, rot=(0, 90, 0))
    for i in range(3):                                                                         # feixes de cana
        L.caixa((0.62, 0.2, 0.07), (mx - 0.05, my - 0.45, p + i * 0.07), 'cana_seca', rot=(0, 0, 8 - i * 6))
    L.cilindro(0.34, 0.18, (-0.35, -1.1, p), 'bagaco', lados=7, r_topo=0.14)
    L.cupula(0.14, (-0.35, -1.1, p + 0.18), 'bagaco', lados=7, aneis=2)

    # Canavial ao lado (linhas de cana alta)
    cores = ('cana', 'verde', 'folha')
    for i in range(5):
        x = 1.05 + i * 0.2
        y0 = -1.85 + (0.08 if i % 2 else 0.0)
        for k, comp in enumerate((1.1, 1.3, 1.2)):
            comp = min(comp, 1.85 - y0)
            h = 0.42 + 0.07 * ((i + k) % 3)
            perfil = [(-0.09, 0), (0.09, 0), (0.05, h), (0, h + 0.13), (-0.05, h)]
            L.prisma(perfil, comp - 0.04, (x, y0 + comp / 2, p), cores[(i + k) % 3], eixo='Y')
            y0 += comp
    L.arvore((-1.7, -1.7, piso), 0.7, 'verde_escuro')


L.principal(__file__, construir)
