"""Peças comuns dos modelos da categoria agro (src/agro/*.py): grupo deslocado/girado, caminhões de lado,
vaca leiteira, cercas de madeira e de arame, porteira e árvore de pomar.

Fica fora das pastas de categoria para gerar_todos.py e vitrine.py não o tratarem como modelo.
"""
import math
from contextlib import contextmanager

from mathutils import Matrix

import lib as L

PISO = 0.08  # topo da placa de base dos modelos agro (as cercas partem daqui)


@contextmanager
def grupo(pos, giro=0.0):
    """Monta peças em torno da origem e depois leva o conjunto para `pos` (x, y[, z]; z padrão = PISO),
    girado `giro` graus em Z."""
    if len(pos) == 2:
        pos = (pos[0], pos[1], PISO)
    antes = len(L._objetos)
    yield
    m = Matrix.Translation(pos) @ Matrix.Rotation(math.radians(giro), 4, 'Z')
    for ob in L._objetos[antes:]:
        ob.matrix_world = m @ ob.matrix_world


def _rodas(eixos, larg, r=0.085):
    for y in eixos:
        for s in (-1, 1):
            L.cilindro(r, 0.06, (s * larg / 2 - 0.03, y, r), 'escuro', lados=6, rot=(0, 90, 0))


def caminhao(pos, giro=0.0, tipo='graneleiro', cor='vermelho', carga='cana_seca', cor_cacamba='laranja'):
    """
    Caminhão de brinquedo (0,46 × 1,35) montado com a frente para -Y e levado a `pos`/`giro`.
    tipo 'graneleiro': carroceria de tábuas com grão por cima; 'basculante': caçamba de aço inclinada para
    trás com a carga (brita, areia) aparecendo.
    """
    larg = 0.46
    with grupo(pos, giro):
        L.caixa((larg - 0.1, 1.3, 0.06), (0, 0.02, 0.07), 'escuro')                       # chassi
        L.caixa((larg, 0.36, 0.4), (0, -0.48, 0.11), cor, chanfro=0.025)                  # cabine
        L.caixa((larg - 0.08, 0.012, 0.15), (0, -0.665, 0.33), 'vidro')
        for s in (-1, 1):
            L.caixa((0.012, 0.16, 0.13), (s * (larg / 2 + 0.004), -0.52, 0.34), 'vidro')
        L.caixa((larg + 0.02, 0.05, 0.06), (0, -0.66, 0.08), 'escuro')
        for s in (-1, 1):
            L.caixa((0.06, 0.012, 0.035), (s * 0.15, -0.67, 0.18), 'flor_amarela')
        if tipo == 'graneleiro':
            L.caixa((larg + 0.02, 0.9, 0.05), (0, 0.22, 0.13), 'madeira_escura')
            for s in (-1, 1):
                L.caixa((0.03, 0.9, 0.2), (s * (larg / 2 - 0.005), 0.22, 0.18), 'madeira')
            for y in (-0.22, 0.66):
                L.caixa((larg, 0.03, 0.2), (0, y, 0.18), 'madeira')
            L.prisma([(-0.2, 0), (0.2, 0), (0.12, 0.08), (-0.12, 0.08)], 0.84, (0, 0.22, 0.35), carga, eixo='Y')
        else:
            perfil = [(-0.24, 0), (0.66, 0), (0.7, 0.3), (-0.26, 0.34)]
            L.prisma(perfil, larg, (0, 0, 0.13), cor_cacamba, eixo='X', chanfro=0.015)
            L.prisma([(-0.2, 0), (0.62, 0), (0.5, 0.1), (-0.06, 0.13)], larg - 0.08, (0, 0, 0.44), carga, eixo='X')
        _rodas((-0.45, 0.3, 0.52), larg)


def vaca(pos, giro=0.0, malhada=True):
    """Vaca leiteira (holandesa branca com malhas pretas), focinho para -Y; ~0,22 × 0,46."""
    with grupo(pos, giro):
        for (x, y) in ((-0.07, -0.13), (0.07, -0.13), (-0.07, 0.14), (0.07, 0.14)):
            L.caixa((0.045, 0.045, 0.14), (x, y, 0), 'parede' if malhada else 'madeira_escura')
        L.caixa((0.2, 0.38, 0.14), (0, 0, 0.13), 'parede' if malhada else 'madeira')
        if malhada:
            L.caixa((0.21, 0.12, 0.1), (0, 0.06, 0.16), 'escuro')
            L.caixa((0.12, 0.08, 0.02), (0.03, -0.1, 0.262), 'escuro')
        L.caixa((0.06, 0.06, 0.05), (0, 0.04, 0.09), 'flor_rosa')                         # úbere
        L.caixa((0.12, 0.13, 0.11), (0, -0.23, 0.2), 'escuro' if malhada else 'madeira_escura', rot=(-15, 0, 0))
        L.caixa((0.1, 0.05, 0.06), (0, -0.3, 0.19), 'flor_rosa')                          # focinho
        L.caixa((0.2, 0.03, 0.025), (0, -0.21, 0.31), 'creme')                            # chifres
        L.cano((0, 0.19, 0.25), (0, 0.22, 0.1), 0.01, 'escuro', lados=4)                  # rabo


def cerca(pontos, alt=0.2, cor='madeira', postes=3, fios=2, fio_cor=None):
    """Cerca em linha passando pelos `pontos` (x, y): mourões e `fios` travessas (madeira ou arame fino)."""
    e = 0.02 if fio_cor else 0.03
    for (ax, ay), (bx, by) in zip(pontos, pontos[1:]):
        comp = math.hypot(bx - ax, by - ay)
        ang = math.degrees(math.atan2(by - ay, bx - ax))
        for k in range(fios):
            z = PISO + alt * (0.45 + 0.5 * k / max(fios - 1, 1))
            L.caixa((comp, e * 0.6 if fio_cor else e, e), ((ax + bx) / 2, (ay + by) / 2, z), fio_cor or cor,
                    rot=(0, 0, ang))
        for i in range(postes):
            t = i / postes
            L.caixa((0.04, 0.04, alt + 0.03), (ax + (bx - ax) * t, ay + (by - ay) * t, PISO), 'madeira_escura')
    bx, by = pontos[-1]
    L.caixa((0.04, 0.04, alt + 0.03), (bx, by, PISO), 'madeira_escura')


def porteira(pos, larg=0.5, giro=0.0, alt=0.2):
    """Porteira de madeira de tábuas com a diagonal, entre dois mourões mais grossos."""
    with grupo(pos, giro):
        for s in (-1, 1):
            L.caixa((0.06, 0.06, alt + 0.08), (s * larg / 2, 0, 0), 'madeira_escura')
        for z in (0.05, alt * 0.55, alt):
            L.caixa((larg - 0.06, 0.025, 0.03), (0, 0, z), 'madeira')
        L.caixa((math.hypot(larg, alt) - 0.08, 0.025, 0.03), (0, 0, alt * 0.5), 'madeira',
                rot=(0, -math.degrees(math.atan2(alt, larg)), 0))


def moita(pos, r=0.14, cor='verde'):
    """Moita baixa de 20 triângulos (icosaedro achatado): mais leve que o arbusto da lib."""
    L.esfera(r, (pos[0], pos[1], pos[2] + r * 0.55), cor, escala=(1, 1, 0.75), sub=0)


def arvore(pos, alt=0.7, cor='verde_escuro'):
    """Árvore leve: tronco de 4 lados e copa de icosaedro (36 triângulos no total)."""
    x, y, z = pos
    L.cilindro(0.05 * alt, 0.35 * alt, (x, y, z), 'madeira', lados=4)
    L.esfera(0.32 * alt, (x, y, z + 0.6 * alt), cor, escala=(1, 1, 1.1), sub=0)


def fruteira(pos, alt=0.6, cor='verde', fruta='laranja'):
    """Árvore de pomar: copa baixa e larga (icosaedro) com duas frutas aparecendo."""
    x, y, z = pos
    L.cilindro(0.045, 0.22 * alt / 0.6, (x, y, z), 'madeira', lados=5)
    r = 0.24 * alt / 0.6
    L.esfera(r, (x, y, z + 0.36 * alt / 0.6), cor, escala=(1, 1, 0.85), sub=0)
    for a in (-60, 160):
        ax, ay = math.cos(math.radians(a)), math.sin(math.radians(a))
        L.caixa((0.05, 0.05, 0.05), (x + ax * r * 0.85, y + ay * r * 0.85, z + 0.3 * alt / 0.6), fruta)
