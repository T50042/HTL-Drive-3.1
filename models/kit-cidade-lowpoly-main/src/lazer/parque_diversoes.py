"""Parque de Diversões (3×3): roda-gigante com cabines coloridas ("pas_1", gira no próprio eixo), carrossel de
cavalinhos com teto listrado ("gira_1"), montanha-russa pequena em trilho vermelho, barraquinhas, bilheteria
com portal de entrada e árvores entre os caminhos."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

CORES = ('vermelho', 'amarelo', 'telhado_azul', 'verde', 'laranja', 'roxo')


def roda_gigante(cx, cy, z, raio=1.15):
    """Roda-gigante no plano XZ (de frente para -Y): cavaletes fixos e roda animada como 'pas_1'."""
    hz = z + raio + 0.3
    L.caixa((1.1, 0.7, 0.08), (cx, cy, z), 'concreto')
    for dy in (-0.22, 0.22):
        for dx in (-0.5, 0.5):
            L.cano((cx + dx, cy + dy, z + 0.08), (cx, cy + dy, hz), 0.035, 'parede', lados=4)
    L.cano((cx, cy - 0.24, hz), (cx, cy + 0.24, hz), 0.05, 'metal_escuro', lados=6)        # eixo
    pecas = []
    n = 8
    pts = [(cx + raio * math.cos(2 * math.pi * k / n), cy - 0.08, hz + raio * math.sin(2 * math.pi * k / n))
           for k in range(n)]
    for k in range(n):
        pecas.append(L.cano(pts[k], pts[(k + 1) % n], 0.03, 'vermelho', lados=3))
    for k in range(n // 2):
        pecas.append(L.cano(pts[k], pts[k + n // 2], 0.015, 'parede', lados=3))
    pecas.append(L.cilindro(0.12, 0.1, (cx, cy - 0.04, hz), 'amarelo', lados=8, rot=(90, 0, 0)))
    for k in range(n):
        x, y, zz = pts[k]
        pecas.append(L.caixa((0.16, 0.18, 0.15), (x, cy - 0.08, zz - 0.17), CORES[k % 4], chanfro=0.0))
    L.animar(pecas, 'pas_1', (cx, cy, hz))


def carrossel(cx, cy, z):
    """Carrossel: base fixa e o resto (piso, cavalinhos, mastro e teto) animado como 'gira_1'."""
    L.cilindro(0.82, 0.08, (cx, cy, z), 'parede', lados=10)
    pecas = [L.cilindro(0.76, 0.05, (cx, cy, z + 0.08), 'madeira', lados=10),
             L.cilindro(0.1, 0.7, (cx, cy, z + 0.13), 'dourado', lados=6)]
    for k in range(6):
        a = 2 * math.pi * k / 6
        x, y = cx + 0.55 * math.cos(a), cy + 0.55 * math.sin(a)
        pecas.append(L.cano((x, y, z + 0.13), (x, y, z + 0.83), 0.015, 'dourado', lados=3))
        pecas.append(L.caixa((0.08, 0.22, 0.12), (x, y, z + 0.3), ('parede', 'madeira_escura', 'creme')[k % 3],
                             rot=(0, 0, math.degrees(a))))                                     # cavalinho
    pecas.append(L.cilindro(0.94, 0.12, (cx, cy, z + 0.81), 'vermelho', lados=10))              # sanefa
    pecas.append(L.cilindro(0.9, 0.38, (cx, cy, z + 0.93), 'amarelo', lados=10, r_topo=0.06))
    pecas.append(L.cone(0.07, 0.18, (cx, cy, z + 1.29), 'vermelho', lados=5))
    L.animar(pecas, 'gira_1', (cx, cy, z))


def montanha_russa(cx, cy, z):
    """Montanha-russa pequena: trilho fechado com subida e descida sobre pilares, e um carrinho."""
    n = 14
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        alt = 0.25 + 0.75 * max(0.0, math.cos(a - 0.6)) ** 1.5 + 0.12 * (1 + math.sin(3 * a))
        pts.append((cx + 1.15 * math.cos(a), cy + 0.75 * math.sin(a), z + alt))
    for k in range(n):
        L.cano(pts[k], pts[(k + 1) % n], 0.045, 'vermelho', lados=3)
    for k in range(0, n, 2):
        x, y, zz = pts[k]
        L.cano((x, y, z), (x, y, zz - 0.02), 0.025, 'parede', lados=3)
    x, y, zz = pts[5]
    x2, y2, _ = pts[4]
    ang = math.degrees(math.atan2(y - y2, x - x2))
    L.caixa((0.28, 0.14, 0.1), (x, y, zz + 0.01), 'amarelo', rot=(0, 0, ang))
    L.caixa((0.08, 0.15, 0.08), (x, y, zz + 0.1), 'telhado_azul', rot=(0, 0, ang))
    L.caixa((0.6, 0.35, 0.12), (cx + 0.2, cy - 0.95, z), 'madeira')                    # plataforma de embarque
    L.caixa((0.6, 0.35, 0.03), (cx + 0.2, cy - 0.95, z + 0.45), 'vermelho')
    for dx in (-0.25, 0.25):
        L.caixa((0.04, 0.04, 0.33), (cx + 0.2 + dx, cy - 1.08, z + 0.12), 'parede')


def barraca(x, y, z, cor):
    """Barraquinha de quermesse: balcão, toldo listrado de duas cores."""
    L.caixa((0.55, 0.4, 0.3), (x, y, z), 'parede')
    L.placa(0.45, 0.12, (x, y - 0.2, z + 0.24), 'madeira', 'frente')
    L.caixa((0.04, 0.04, 0.25), (x - 0.26, y - 0.18, z + 0.3), 'madeira_escura')
    L.caixa((0.04, 0.04, 0.25), (x + 0.26, y - 0.18, z + 0.3), 'madeira_escura')
    L.telhado(0.55, 0.42, 0.16, (x, y, z + 0.55), cor, beiral=0.05)
    L.caixa((0.65, 0.03, 0.06), (x, y - 0.26, z + 0.51), 'parede')                      # babado do toldo


def construir():
    L.caixa((6.0, 6.0, 0.08), (0, 0, 0), 'grama', chanfro=0.03)
    z = 0.08
    # Caminhos de areia: alameda da entrada e travessa
    L.caixa((0.8, 5.0, 0.02), (0.15, -0.5, z), 'areia')
    L.caixa((5.6, 0.7, 0.02), (0, -0.35, z), 'areia')
    L.cilindro(1.05, 0.02, (1.55, 1.35, z), 'areia', lados=10)
    z1 = z + 0.02

    roda_gigante(-1.45, 1.6, z1)
    carrossel(1.55, 1.35, z1)
    montanha_russa(-1.55, -1.75, z1)

    # Barraquinhas ao longo da alameda, à direita da entrada
    for i, (x, cor) in enumerate(((0.95, 'vermelho'), (1.65, 'telhado_azul'), (2.35, 'amarelo'))):
        barraca(x, -1.15, z1, cor)

    # Bilheteria e portal de entrada na frente
    bx, by = 1.0, -2.45
    L.caixa((0.5, 0.45, 0.45), (bx, by, z1), 'roxo')
    L.placa(0.3, 0.16, (bx, by - 0.225, z1 + 0.32), 'vidro', 'frente')
    L.caixa((0.6, 0.55, 0.05), (bx, by, z1 + 0.45), 'amarelo')
    L.cone(0.32, 0.22, (bx, by, z1 + 0.5), 'vermelho', lados=4)
    for x in (-0.3, 0.6):
        L.caixa((0.12, 0.12, 0.85), (x, -2.75, z1), 'vermelho')
        L.esfera(0.09, (x, -2.75, z1 + 0.92), 'amarelo')
    L.caixa((1.05, 0.1, 0.16), (0.15, -2.75, z1 + 0.72), 'roxo')
    L.caixa((0.7, 0.11, 0.07), (0.15, -2.75, z1 + 0.76), 'amarelo')

    # Cerca baixa da frente (dos dois lados do portal) e árvores
    L.caixa((2.5, 0.04, 0.16), (-1.65, -2.92, z), 'madeira')
    L.caixa((2.2, 0.04, 0.16), (1.8, -2.92, z), 'madeira')
    for (x, y, h, c) in ((2.6, 2.6, 0.85, 'verde'), (-2.6, 0.35, 0.8, 'verde_escuro'),
                         (0.2, 2.55, 0.8, 'verde'), (-2.65, -2.6, 0.7, 'verde')):
        L.arvore((x, y, z), h, c)


L.principal(__file__, construir)
