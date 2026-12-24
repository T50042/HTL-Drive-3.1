"""Piscicultura (2×2): três tanques escavados retangulares de água verde, separados por taludes gramados,
cada um com um aerador de pás amarelo (nós "pas_1" a "pas_3"); o canal de abastecimento passa ao fundo e entra
nos tanques por canos, a água de saída desce pelos monges até a vala e a lagoa de decantação com plantas
aquáticas; ao lado, a casinha de ração e a rede de despesca secando no varal.

Cuidado com a água: o verde vem do fitoplâncton, que alimenta os peixes, mas sobra de ração vira excesso de
nutrientes e falta de oxigênio. Por isso o aerador bate a água, a ração é dada na medida e a água que sai dos
tanques passa pela lagoa de decantação (as plantas seguram o lodo e o fósforo) antes de voltar ao rio."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402


FUNDO = 0.06        # topo do chão de terra
NIVEL = 0.12        # lâmina d'água
TOPO = 0.2          # topo dos taludes e do terreno


def talude(x, y, comp, eixo):
    """Dique de terra gramado de seção trapezoidal (a base mais larga que o topo)."""
    L.prisma([(-0.11, 0), (0.11, 0), (0.05, TOPO - FUNDO), (-0.05, TOPO - FUNDO)], comp, (x, y, FUNDO), 'grama',
             eixo=eixo)


def aerador(x, y, nome):
    """Aerador de pás: dois flutuadores, motor e a roda de pás (gira no eixo Y) batendo na água."""
    for dx in (-0.17, 0.17):
        L.cilindro(0.045, 0.4, (x + dx, y - 0.2, NIVEL - 0.01), 'amarelo', lados=6, rot=(-90, 0, 0))
    L.caixa((0.4, 0.06, 0.04), (x, y + 0.15, NIVEL + 0.06), 'metal_escuro')
    L.caixa((0.13, 0.13, 0.1), (x, y + 0.15, NIVEL + 0.1), 'escuro')                          # motor
    zc = NIVEL + 0.07
    pecas = [L.cilindro(0.02, 0.26, (x, y - 0.13, zc), 'metal', lados=4, rot=(-90, 0, 0))]
    for k in range(2):
        a = math.radians(45 + 90 * k)
        c, s = math.cos(a), math.sin(a)
        r, w = 0.13, 0.028
        pts = [(c * r - s * w, s * r + c * w), (c * r + s * w, s * r - c * w),
               (-c * r + s * w, -s * r - c * w), (-c * r - s * w, -s * r + c * w)]
        pecas.append(L.prisma(pts, 0.22, (x, y - 0.02, zc), 'amarelo', eixo='Y'))
    L.animar(pecas, nome, (x, y, zc))


def construir():
    L.caixa((4.0, 4.0, FUNDO), (0, 0, 0), 'terra', chanfro=0.02)
    h = NIVEL - FUNDO
    # Lâminas d'água: tanques (verde), canal de abastecimento (limpa), vala e lagoa de decantação (bruta)
    L.caixa((2.95, 2.75, h), (-0.48, 0.0, FUNDO), 'agua_piscicultura')
    L.caixa((4.0, 0.3, h), (0, 1.6, FUNDO), 'agua')
    L.caixa((3.1, 0.46, h), (-0.45, -1.68, FUNDO), 'agua_suja')
    L.caixa((0.86, 1.06, h), (1.53, -1.37, FUNDO), 'agua_suja')

    # Taludes entre os tanques e em volta; terreno firme à direita e nas bordas
    for x in (-1.89, -0.93, 0.03, 0.99):
        talude(x, 0.0, 2.92, 'Y')
    for y in (-1.35, 1.35):
        talude(-0.45, y, 3.1, 'X')
    talude(1.89, -1.38, 1.08, 'Y')
    talude(1.55, -0.86, 0.9, 'X')
    for (sx, sy, cx, cy) in ((0.92, 2.2, 1.54, 0.35), (4.0, 0.25, 0, 1.875), (4.0, 0.08, 0, -1.96)):
        L.caixa((sx, sy, TOPO - FUNDO), (cx, cy, FUNDO), 'grama')

    # Entrada: um cano do canal para cada tanque, com registro; saída: monge de concreto na frente
    for i, x in enumerate((-1.41, -0.45, 0.51)):
        L.cano((x, 1.62, TOPO - 0.02), (x, 1.12, TOPO - 0.02), 0.025, 'cano', lados=5)
        L.caixa((0.06, 0.06, 0.06), (x, 1.42, TOPO - 0.04), 'vermelho')
        L.caixa((0.12, 0.12, 0.2), (x + 0.2, -1.18, FUNDO), 'concreto')
        L.cano((x + 0.2, -1.2, FUNDO + 0.04), (x + 0.2, -1.55, FUNDO + 0.04), 0.025, 'concreto_escuro', lados=4)
        aerador(x, 0.25 if i != 1 else -0.35, f'pas_{i + 1}')
    # Plantas aquáticas na lagoa de decantação
    for (x, y) in ((1.35, -1.55), (1.7, -1.2), (1.4, -1.05), (1.72, -1.62)):
        L.cone(0.07, 0.16, (x, y, NIVEL), 'verde', lados=4)
    # Canoa de manejo no tanque do meio
    L.prisma([(-0.07, 0), (0.07, 0), (0.1, 0.06), (-0.1, 0.06)], 0.5, (-0.4, 0.55, NIVEL - 0.02), 'madeira',
             eixo='Y', rot=(0, 0, 20))

    # Casinha de ração e sacos
    hx, hy = 1.5, 0.95
    L.caixa((0.62, 0.5, 0.42), (hx, hy, TOPO), 'creme', chanfro=0.02)
    L.telhado(0.62, 0.5, 0.16, (hx, hy, TOPO + 0.42), 'telhado_vermelho', beiral=0.07, eixo='Y')
    L.placa(0.18, 0.3, (hx - 0.31, hy, TOPO + 0.3), 'madeira', 'esquerda')
    L.placa(0.2, 0.13, (hx, hy - 0.25, TOPO + 0.32), 'vidro', 'frente')
    for (x, y, z) in ((hx - 0.48, hy - 0.2, 0), (hx - 0.48, hy + 0.05, 0), (hx - 0.48, hy - 0.08, 0.08)):
        L.caixa((0.14, 0.2, 0.08), (x, y, TOPO + z), 'parede')
    # Rede de despesca secando no varal
    rx, ry = 1.55, 0.0
    for dx in (-0.32, 0.32):
        L.caixa((0.04, 0.04, 0.4), (rx + dx, ry, TOPO), 'madeira_escura')
    L.caixa((0.7, 0.03, 0.03), (rx, ry, TOPO + 0.38), 'madeira_escura')
    L.caixa((0.6, 0.015, 0.24), (rx, ry, TOPO + 0.13), 'verde_escuro')
    for dx in (-0.15, 0.0, 0.15):
        L.caixa((0.02, 0.02, 0.24), (rx + dx, ry - 0.01, TOPO + 0.13), 'escuro')
    L.caixa((0.6, 0.02, 0.02), (rx, ry - 0.01, TOPO + 0.24), 'escuro')

    A.arvore((1.75, -0.45, TOPO), 0.6, 'verde_escuro')
    A.arvore((1.75, 1.82, TOPO - 0.01), 0.5, 'verde')
    A.moita((1.2, 0.45, TOPO), 0.11, 'verde')


L.principal(__file__, construir)
