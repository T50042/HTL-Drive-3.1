"""Cemitério (2×2): muro caiado com portão de ferro, aleias de cascalho ladeadas de ciprestes, quadras de túmulos
e jazigos claros com cruzes simples e flores, e uma capela pequena de telhado vermelho no fundo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

CORES = ('parede', 'concreto', 'pedra')


def cruz(x, y, z, alt=0.18, cor='concreto_escuro', eixo='X'):
    """Cruz simples de duas barras; braço ao longo de `eixo`."""
    L.caixa((0.03, 0.03, alt), (x, y, z), cor)
    tam = (0.1, 0.03, 0.03) if eixo == 'X' else (0.03, 0.1, 0.03)
    L.caixa(tam, (x, y, z + alt * 0.6), cor)


def tumulo(x, y, z, i):
    """Túmulo baixo com lápide no fundo; uns com cruz, outros com flores."""
    cor = CORES[i % 3]
    L.caixa((0.24, 0.42, 0.08), (x, y, z), cor)
    L.caixa((0.24, 0.05, 0.18), (x, y + 0.21, z), cor)
    if i % 3 == 0:
        cruz(x, y + 0.21, z + 0.18, 0.14)
    elif i % 3 == 1:
        L.caixa((0.1, 0.1, 0.05), (x, y - 0.05, z + 0.08), 'flor_rosa' if i % 2 else 'flor_amarela')


def jazigo(x, y, z, i):
    """Jazigo de família: capelinha com telhado de duas águas, portinha escura e cruz."""
    cor = ('parede', 'pedra')[i % 2]
    L.caixa((0.34, 0.4, 0.34), (x, y, z), cor)
    L.telhado(0.34, 0.4, 0.12, (x, y, z + 0.34), 'concreto_escuro', beiral=0.03, eixo='Y')
    L.placa(0.14, 0.22, (x, y - 0.2, z + 0.11 + 0.11), 'escuro', 'frente')
    cruz(x, y - 0.18, z + 0.46, 0.14)


def cipreste(x, y, z, alt=0.85):
    L.cilindro(0.12, alt, (x, y, z), 'verde_escuro', lados=6, r_topo=0)


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    z = 0.08
    # Aleias de cascalho: a central (portão → capela) e a transversal
    L.caixa((0.5, 2.9, 0.02), (0, -0.5, z), 'areia')
    L.caixa((3.7, 0.4, 0.02), (0, -0.2, z), 'areia')
    L.caixa((1.0, 0.25, 0.02), (0, -1.88, z), 'piso')                 # soleira do portão

    # Muro caiado em volta, com portão de ferro no meio da frente
    h, e = 0.26, 0.08
    for x0, x1 in ((-2.0, -0.35), (0.35, 2.0)):
        L.caixa((x1 - x0, e, h), ((x0 + x1) / 2, -2.0 + e / 2, z), 'parede')
        L.caixa((x1 - x0, e + 0.03, 0.04), ((x0 + x1) / 2, -2.0 + e / 2 + 0.015, z + h), 'telhado_vermelho')
    L.caixa((4.0, e, h), (0, 2.0 - e / 2, z), 'parede')
    L.caixa((4.0, e + 0.03, 0.04), (0, 2.0 - e / 2 - 0.015, z + h), 'telhado_vermelho')
    for sx in (-1, 1):
        L.caixa((e, 4.0 - 2 * e, h), (sx * (2.0 - e / 2), 0, z), 'parede')
        L.caixa((e + 0.03, 4.0 - 2 * e, 0.04), (sx * (2.0 - e / 2 - 0.015), 0, z + h), 'telhado_vermelho')
    for x in (-0.37, 0.37):
        L.caixa((0.14, 0.14, 0.5), (x, -1.9, z), 'parede')   # pilares do portão
        L.caixa((0.18, 0.18, 0.05), (x, -1.9, z + 0.5), 'telhado_vermelho')
    L.caixa((0.6, 0.03, 0.03), (0, -1.96, z + 0.38), 'metal_escuro')
    L.caixa((0.6, 0.03, 0.03), (0, -1.96, z + 0.06), 'metal_escuro')
    for k in range(4):
        L.caixa((0.02, 0.02, 0.38), (-0.225 + k * 0.15, -1.96, z + 0.04), 'metal_escuro')
    cruz(0, -1.96, z + 0.42, 0.2, 'metal_escuro')

    # Quadras da frente: túmulos baixos em fileiras
    i = 0
    for sx in (-1, 1):
        for fila_y in (-1.45, -0.85):
            for col in range(3):
                x = sx * (0.65 + col * 0.45)
                tumulo(x, fila_y, z, i)
                i += 1

    # Quadras do fundo: jazigos ao longo da transversal e túmulos atrás
    for sx in (-1, 1):
        for col in range(2):
            jazigo(sx * (0.75 + col * 0.65), 0.4, z, col + (sx > 0))
        for col in range(2):
            tumulo(sx * (0.85 + col * 0.5), 1.25, z, i)
            i += 1

    # Capela no fundo da aleia central
    cy = 1.25
    L.caixa((0.8, 0.9, 0.62), (0, cy, z), 'parede', chanfro=0.02)
    L.caixa((0.84, 0.94, 0.05), (0, cy, z + 0.62), 'creme')
    L.telhado(0.8, 0.9, 0.36, (0, cy, z + 0.67), 'telhado_vermelho', beiral=0.06, eixo='Y')
    L.prisma([(-0.44, 0), (0.44, 0), (0, 0.38)], 0.05, (0, cy - 0.5, z + 0.65), 'parede', eixo='Y')
    L.placa(0.26, 0.4, (0, cy - 0.45, z + 0.2 + 0.2), 'madeira_escura', 'frente')
    L.cilindro(0.06, 0.03, (0, cy - 0.53, z + 0.82), 'vidro', lados=6, rot=(90, 0, 0))
    L.janelas('direita', 0.4, z + 0.38, cy - 0.2, cy + 0.2, 2, 0.1, 0.22, 'vidro')
    cruz(0, cy - 0.5, z + 1.03, 0.26, 'dourado')
    L.caixa((0.5, 0.15, 0.05), (0, cy - 0.53, z), 'concreto')          # degrau

    # Ciprestes ao longo da aleia central e nos cantos
    for y in (-1.6, -1.1, -0.6):
        for sx in (-1, 1):
            cipreste(sx * 0.33, y, z, 0.8)
    for (x, y) in ((-1.75, 1.75), (1.75, 1.75), (-1.75, -0.2), (1.75, -0.2)):
        cipreste(x, y, z, 0.95)
    L.arvore((-0.7, 1.65, z), 0.7, 'verde', tipo='pinheiro')


L.principal(__file__, construir)
