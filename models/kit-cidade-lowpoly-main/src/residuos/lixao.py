"""Lixão (2×2): montes de lixo colorido jogados direto na terra, sem manta nem cobertura, com pneus velhos,
chorume escorrendo até uma poça, fogo e fumaça escura de queima, urubus pousados e voando em círculo (gira_1)
e uma cerca de madeira caída. É o contrário do aterro sanitário e é proibido no Brasil pela Política Nacional
de Resíduos Sólidos (Lei 12.305/2010): o chorume desce sem nada que o segure e contamina o solo, os rios e a
água debaixo da terra; a queima solta fumaça tóxica; e o lixo exposto atrai urubus, ratos e mosquitos que
espalham doenças."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

PISO = 0.06
CORES_LIXO = ('vermelho', 'amarelo', 'telhado_azul', 'parede', 'verde_garrafa', 'laranja', 'escuro', 'roxo')
MONTES = ((-0.55, 0.55, 1.05, 0.62, 'lona_cinza'), (1.0, 0.85, 0.72, 0.45, 'composto'),
          (0.55, -0.55, 0.62, 0.34, 'concreto_escuro'))


def urubu(x, y, z, ang=0.0, abre=1.0):
    """Urubu: corpo escuro, cabeça e asas abertas em V raso (abre=0 → pousado, asas fechadas)."""
    a = math.radians(ang)
    ca, sa = math.cos(a), math.sin(a)
    pecas = [L.caixa((0.05, 0.13, 0.045), (x, y, z), 'escuro', rot=(0, 0, ang)),
             L.caixa((0.035, 0.04, 0.035), (x - 0.075 * sa, y + 0.075 * ca, z + 0.03), 'escuro', rot=(0, 0, ang))]
    if abre:
        for s in (-1, 1):
            cx, cy = x + s * 0.11 * ca, y + s * 0.11 * sa
            pecas.append(L.caixa((0.2, 0.07, 0.012), (cx, cy, z + 0.03), 'escuro', rot=(0, s * -14, ang)))
    else:
        for s in (-1, 1):
            pecas.append(L.caixa((0.015, 0.12, 0.04), (x + s * 0.03 * ca, y + s * 0.03 * sa, z + 0.01), 'escuro',
                                 rot=(0, 0, ang)))
    return pecas


def construir():
    rnd = random.Random(7)
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'terra', chanfro=0.02)
    for (x, y, sx, sy) in ((-1.55, -1.5, 0.7, 0.6), (1.6, -1.45, 0.6, 0.7), (-1.6, 1.6, 0.6, 0.55)):
        L.caixa((sx, sy, 0.012), (x, y, PISO), 'grama')                          # restos de mato

    # Montes de lixo misturado, sem nenhuma cobertura, salpicados de sacos e embalagens
    for (mx, my, r, h, cor) in MONTES:
        L.cilindro(r, h, (mx, my, PISO), cor, lados=7, r_topo=r * 0.25)
        n = int(r * 13)
        for i in range(n):
            ang = rnd.uniform(0, 2 * math.pi)
            d = rnd.uniform(0.3, 0.95) * r
            z = PISO + h * (1 - (d - r * 0.25) / (r * 0.75)) if d > r * 0.25 else PISO + h
            tam = rnd.uniform(0.1, 0.16)
            L.caixa((tam, tam * 0.8, tam * 0.6), (mx + d * math.cos(ang), my + d * math.sin(ang), z - 0.03),
                    CORES_LIXO[i % len(CORES_LIXO)], rot=(rnd.uniform(-20, 20), rnd.uniform(-20, 20), rnd.uniform(0, 90)))
    L.cilindro(0.45, 0.25, (-0.2, 0.85, PISO + 0.3), 'composto', lados=6, r_topo=0.1)   # lixo despejado por cima
    # Sacos e entulho espalhados pelo chão
    for (x, y, cor) in ((-1.3, -0.5, 'parede'), (-0.2, -1.2, 'vermelho'), (1.5, 0.0, 'amarelo'),
                        (-1.5, 0.2, 'telhado_azul'), (0.1, 0.2, 'laranja'), (1.6, -0.6, 'verde_garrafa')):
        L.caixa((0.12, 0.1, 0.07), (x, y, PISO), cor, rot=(0, 0, rnd.uniform(0, 90)))
    for (x, y) in ((-1.05, -1.05), (-0.85, -1.2)):                                # pneus velhos
        L.anel(0.11, 0.06, 0.06, (x, y, PISO), 'escuro', lados=8)

    # Chorume escorrendo dos montes até uma poça na frente (sem manta, ele entra na terra)
    for (x, y, comp, ang) in ((-0.45, -0.45, 0.6, 80), (0.15, -0.95, 0.5, 30), (-0.95, -0.65, 0.45, 120)):
        L.caixa((0.09, comp, 0.012), (x, y, PISO), 'chorume', rot=(0, 0, ang))
    L.cilindro(0.38, 0.016, (-0.35, -1.25, PISO), 'chorume', lados=8)
    L.cilindro(0.2, 0.016, (0.15, -1.45, PISO), 'chorume', lados=6)

    # Queima a céu aberto no monte da frente: fogo e fumaça escura subindo
    fx, fy, fz = 0.55, -0.55, PISO + 0.3
    L.cone(0.14, 0.3, (fx, fy, fz), 'laranja', lados=5)
    L.cone(0.08, 0.2, (fx + 0.05, fy - 0.04, fz), 'amarelo', lados=5)
    L.cone(0.09, 0.18, (fx - 0.14, fy + 0.06, fz - 0.06), 'laranja', lados=5)
    for i, (dz, r) in enumerate(((0.6, 0.17), (1.0, 0.24))):
        L.esfera(r, (fx - i * 0.15, fy + i * 0.12, fz + dz), ('escuro', 'metal_escuro')[i], escala=(1, 1, 0.8))

    # Urubus pousados no monte e na cerca
    for (x, y, z, a) in ((-0.55, 0.55, PISO + 0.62, 30), (-0.3, 0.3, PISO + 0.4, -60), (1.0, 0.85, PISO + 0.45, 160)):
        urubu(x, y, z + 0.02, a, abre=0)
    # Urubus voando em círculo sobre o lixão (parte animada: gira em pé no centro)
    pivo = (0.0, 0.2, 1.75)
    voando = []
    for i, ang in enumerate((0, 120, 240)):
        a = math.radians(ang)
        rr = 0.75
        x, y = pivo[0] + rr * math.cos(a), pivo[1] + rr * math.sin(a)
        voando += urubu(x, y, pivo[2] + 0.12 * i, ang, abre=1)
    L.animar(voando, 'gira_1', pivo)

    # Cerca de madeira quebrada: postes tortos, travessas faltando e um trecho caído
    p = 3.8 / 6
    postes = [(-1.9 + p * i, -1.9) for i in range(7)] + [(1.9, -1.9 + p * i) for i in range(1, 7)] + \
             [(-1.9, -1.9 + p * i) for i in range(1, 7)] + [(-1.9 + p * i, 1.9) for i in range(1, 6)]
    for k, (x, y) in enumerate(postes):
        if k % 4 == 2:
            continue                                                             # poste que sumiu
        inc = (rnd.uniform(-14, 14), rnd.uniform(-14, 14), 0)
        L.caixa((0.05, 0.05, 0.3), (x, y, PISO), 'madeira', rot=inc)
    for (x0, x1) in ((-1.9, -1.0), (-0.1, 0.8)):                                  # travessas da frente
        L.caixa((x1 - x0, 0.03, 0.04), ((x0 + x1) / 2, -1.9, PISO + 0.2), 'madeira_escura')
    L.caixa((0.03, 1.4, 0.04), (1.9, 0.5, PISO + 0.17), 'madeira_escura', rot=(6, 0, 0))
    L.caixa((0.03, 1.2, 0.04), (-1.9, -0.9, PISO + 0.2), 'madeira_escura')
    L.caixa((1.3, 0.03, 0.04), (-0.4, 1.9, PISO + 0.2), 'madeira_escura')
    L.caixa((0.9, 0.04, 0.03), (1.25, -1.72, PISO), 'madeira_escura', rot=(0, 0, 18))   # travessa caída
    # Árvore seca num canto
    L.cilindro(0.05, 0.6, (1.6, 1.62, PISO), 'madeira_escura', lados=5, r_topo=0.03)
    L.cano((1.6, 1.62, PISO + 0.4), (1.45, 1.5, PISO + 0.62), 0.02, 'madeira_escura', lados=4)
    L.cano((1.6, 1.62, PISO + 0.5), (1.75, 1.7, PISO + 0.7), 0.02, 'madeira_escura', lados=4)


L.principal(__file__, construir)
