"""Jardim Flutuante (3×3, sobre a água): ilhas de plantas filtradoras em balsas de madeira que flutuam num lote
de água, ligadas por passarelas, com aguapés soltos e boias de sinalização. As raízes (penduradas sob a balsa)
limpam a água."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

AGUA = 0.1      # topo da lâmina d'água do lote
Z = 0.05        # base dos flutuadores: metade fica abaixo da linha d'água


def ilha(x, y, r, lados=6, giro=0, plantas=4, flores=2):
    """Balsa hexagonal: boias, estrado de madeira, manta verde e plantas por cima."""
    L.cilindro(r + 0.06, 0.1, (x, y, Z), 'metal', lados=lados, rot=(0, 0, giro))               # flutuador
    L.cilindro(r, 0.08, (x, y, Z + 0.1), 'madeira', lados=lados, rot=(0, 0, giro))             # estrado
    L.cilindro(r * 0.86, 0.07, (x, y, Z + 0.18), 'verde_escuro', lados=lados, rot=(0, 0, giro))  # manta
    z = Z + 0.25
    for i in range(plantas):
        a = giro + i * (360 / plantas)
        px = x + math.cos(math.radians(a)) * r * 0.48
        py = y + math.sin(math.radians(a)) * r * 0.48
        if i % 2 == 0:
            L.cone(0.13, 0.55, (px, py, z), 'verde', lados=5)        # junco/papiro
            L.cone(0.09, 0.42, (px + 0.1, py - 0.05, z), 'folha', lados=5)
        else:
            L.arbusto((px, py, z), 0.2, 'folha')
    for i in range(flores):
        a = giro + 30 + i * (360 / max(flores, 1))
        px = x + math.cos(math.radians(a)) * r * 0.2
        py = y + math.sin(math.radians(a)) * r * 0.2
        L.cilindro(0.16, 0.03, (px, py, z), 'verde', lados=6)            # folha de aguapé
        L.esfera(0.08, (px, py, z + 0.07), 'flor_rosa', escala=(1, 1, 0.8))


def construir():
    # Lote de água (o jardim traz a própria lâmina d'água) com marolas mais escuras
    L.caixa((6.0, 6.0, AGUA), (0, 0, 0), 'agua')
    for (x, y, c, a) in ((-2.3, -2.5, 0.7, 0), (2.2, -2.3, 0.6, 0), (-2.4, 2.5, 0.55, 0), (2.55, -0.15, 0.5, 90)):
        L.caixa((c, 0.04, 0.006), (x, y, AGUA), 'agua_funda', rot=(0, 0, a))
    ilha(-1.4, -1.3, 1.1, giro=0, plantas=5, flores=2)
    ilha(1.35, -1.0, 0.95, giro=15, plantas=4, flores=1)
    ilha(-1.05, 1.45, 0.9, giro=30, plantas=4, flores=1)
    ilha(1.45, 1.5, 1.0, giro=10, plantas=4, flores=2)
    # Passarelas de madeira entre as ilhas, cada uma num flutuador
    for (a, b) in (((-0.34, -1.23), (0.45, -1.12)), ((-1.23, -0.22), (-1.12, 0.62)), ((1.4, -0.02), (1.43, 0.58))):
        (x0, y0), (x1, y1) = a, b
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        horizontal = abs(x1 - x0) > abs(y1 - y0)
        tam = (abs(x1 - x0) + 0.1, 0.32, 0.06) if horizontal else (0.32, abs(y1 - y0) + 0.1, 0.06)
        L.caixa(tam, (cx, cy, Z + 0.12), 'madeira_escura')
        L.caixa((0.16, 0.16, 0.12), (cx, cy, Z), 'metal')
    # Ponto de coleta de amostra no centro: plataforma pequena com placa azul-água
    px, py = 0.17, 0.22
    L.cilindro(0.32, 0.12, (px, py, Z), 'metal', lados=8)
    L.cilindro(0.28, 0.06, (px, py, Z + 0.12), 'madeira', lados=8)
    L.cano((px, py, Z + 0.18), (px, py, Z + 0.75), 0.03, 'metal_escuro', lados=4)
    L.caixa((0.42, 0.05, 0.28), (px, py, Z + 0.62), 'agua_funda')
    L.caixa((0.3, 0.02, 0.16), (px, py - 0.03, Z + 0.68), 'parede')
    # Aguapés soltos na água (folhas redondas e flores lilás)
    for (x, y, r, flor) in ((-2.55, -0.2, 0.17, True), (0.1, -2.35, 0.15, False), (0.0, 2.6, 0.17, True),
                            (0.25, 1.25, 0.13, False)):
        L.cilindro(r, 0.03, (x, y, AGUA - 0.01), 'verde', lados=5)
        if flor:
            L.esfera(0.07, (x + 0.03, y, AGUA + 0.06), 'flor_rosa', escala=(1, 1, 0.8))
    # Boias de sinalização (laranja e branca) perto das bordas, ancoradas
    for (x, y) in ((-2.7, 0.3), (2.7, 0.35), (0.25, -2.7), (-0.6, 2.7)):
        L.cilindro(0.13, 0.22, (x, y, Z), 'laranja', lados=8)
        L.cilindro(0.135, 0.06, (x, y, Z + 0.12), 'parede', lados=8)
        L.cone(0.08, 0.16, (x, y, Z + 0.22), 'laranja', lados=6)


L.principal(__file__, construir)
