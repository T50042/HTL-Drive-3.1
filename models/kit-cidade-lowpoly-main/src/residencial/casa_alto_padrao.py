"""Casa de alto padrão (2×2): casa contemporânea num terreno amplo, com volume branco do andar de cima em balanço
sobre a garagem, térreo de grandes panos de vidro e painéis de madeira, pórtico alto de concreto na entrada,
área gourmet com pergolado, piscina com deck de madeira, espreguiçadeiras e jardim com palmeiras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

PISO = 0.08


def palmeira(x, y, h=0.8):
    L.cilindro(0.03, h, (x, y, PISO), 'madeira', lados=5, r_topo=0.02)
    for i in range(5):
        L.caixa((0.08, 0.32, 0.02), (x, y, PISO + h - 0.04), 'verde', rot=(-28, 0, i * 72 + 15))


def caixilho(x0, x1, y, z0, z1, n, face='frente'):
    """Pano de vidro do piso ao teto com montantes escuros."""
    L.placa(x1 - x0, z1 - z0, ((x0 + x1) / 2, y, (z0 + z1) / 2), 'vidro_escuro', face,
            espessura=0.025)
    d = -0.02 if face == 'frente' else 0.02
    for i in range(1, n):
        x = x0 + i * (x1 - x0) / n
        L.placa(0.02, z1 - z0, (x, y + d, (z0 + z1) / 2), 'escuro', face, espessura=0.015)


def construir():
    L.caixa((3.9, 3.9, PISO), (0, 0, 0), 'grama', chanfro=0.03)
    p = PISO
    # Térreo recuado: vidro e madeira
    L.caixa((2.0, 1.75, 0.6), (-0.65, 0.65, p), 'parede', chanfro=0.015)
    caixilho(-1.55, -0.35, -0.225, p, p + 0.56, 4)
    L.caixa((0.6, 0.05, 0.56), (0.0, -0.25, p), 'madeira')                                     # painel ripado
    for i in range(3):
        L.caixa((0.02, 0.02, 0.56), (-0.18 + i * 0.18, -0.285, p), 'madeira_escura')
    # Andar de cima: caixa branca em balanço sobre a garagem
    zc = p + 0.62
    L.caixa((1.9, 2.05, 0.06), (-0.75, 0.1, zc - 0.06), 'concreto_escuro')                     # laje
    L.caixa((1.9, 2.05, 0.56), (-0.75, 0.1, zc), 'parede', chanfro=0.02)
    L.caixa((1.94, 2.09, 0.04), (-0.75, 0.1, zc + 0.56), 'concreto')                           # rufo
    zt = zc + 0.6
    for x in (-1.3, -0.9, -0.5):                                                                # placas solares
        L.caixa((0.32, 0.5, 0.03), (x, 0.55, zt + 0.06), 'painel_solar', rot=(-20, 0, 0))
    L.caixa((0.5, 0.4, 0.2), (-0.2, 0.75, zt), 'concreto_escuro')                              # casa de máquinas
    caixilho(-1.6, -0.4, -0.925, zc + 0.12, zc + 0.44, 3)
    for i in range(6):                                                                          # brise de madeira
        L.caixa((0.03, 0.05, 0.4), (-1.55 + i * 0.23, -0.97, zc + 0.08), 'madeira')
    L.placa(1.4, 0.18, (0.2, 0.3, zc + 0.36), 'vidro_escuro', 'direita')
    L.placa(1.2, 0.18, (-0.75, 1.125, zc + 0.36), 'vidro_escuro', 'tras')
    L.placa(1.2, 0.2, (-1.7, 0.4, zc + 0.36), 'vidro_escuro', 'esquerda')
    for x in (-1.64, 0.14):
        L.caixa((0.06, 0.06, 0.56), (x, -0.88, p), 'escuro')                                  # pilares finos
    L.caixa((1.9, 0.7, 0.014), (-0.75, -0.6, p), 'piso')                                       # garagem
    L.caixa((1.0, 1.05, 0.014), (-1.2, -1.42, p), 'concreto')                                   # entrada de carro
    # Pórtico alto de concreto na entrada, com porta pivotante
    px = 0.55
    for x in (px - 0.26, px + 0.26):
        L.caixa((0.08, 0.5, 1.3), (x, -0.42, p), 'concreto_escuro')
    L.caixa((0.6, 0.5, 0.08), (px, -0.42, p + 1.3), 'concreto_escuro')
    L.caixa((0.44, 0.5, 0.02), (px, -0.42, p), 'pedra')
    L.caixa((0.46, 0.4, 1.1), (px, -0.05, p), 'parede')                                       # hall de pé-direito duplo
    L.placa(0.22, 0.52, (px, -0.25, p + 0.27), 'madeira_escura', 'frente')
    L.placa(0.3, 0.4, (px, -0.25, p + 0.85), 'vidro_escuro', 'frente')
    # Ala gourmet com pergolado de frente para a piscina
    L.caixa((1.25, 1.1, 0.52), (1.25, 0.85, p), 'madeira')
    L.caixa((1.35, 1.2, 0.05), (1.25, 0.85, p + 0.52), 'parede')
    caixilho(0.7, 1.8, 0.3, p, p + 0.46, 3)
    for i in range(5):                                                                          # pergolado
        L.caixa((0.04, 0.85, 0.04), (0.8 + i * 0.25, -0.12, p + 0.5), 'parede')
    L.caixa((0.05, 0.05, 0.5), (1.78, -0.5, p), 'parede')
    L.caixa((0.05, 0.05, 0.5), (0.72, -0.5, p), 'parede')
    L.caixa((1.12, 0.05, 0.04), (1.25, -0.52, p + 0.46), 'parede')
    # Piscina com deck de madeira
    L.caixa((1.6, 1.3, 0.02), (1.15, -0.95, p), 'madeira')
    bx0, bx1, by0, by1 = 0.5, 1.75, -1.5, -0.95
    e = 0.06
    for (sx, sy, cx, cy) in ((bx1 - bx0, e, (bx0 + bx1) / 2, by0 + e / 2), (bx1 - bx0, e, (bx0 + bx1) / 2, by1 - e / 2),
                             (e, by1 - by0, bx0 + e / 2, (by0 + by1) / 2), (e, by1 - by0, bx1 - e / 2, (by0 + by1) / 2)):
        L.caixa((sx, sy, 0.04), (cx, cy, p), 'parede')
    L.caixa((bx1 - bx0 - 2 * e, by1 - by0 - 2 * e, 0.03), ((bx0 + bx1) / 2, (by0 + by1) / 2, p), 'agua')
    for x in (0.85, 1.2):                                                                        # espreguiçadeiras
        L.caixa((0.14, 0.32, 0.03), (x, -0.72, p + 0.04), 'parede')
        L.caixa((0.14, 0.12, 0.03), (x, -0.6, p + 0.06), 'parede', rot=(35, 0, 0))
    L.cano((1.55, -0.7, p), (1.55, -0.7, p + 0.42), 0.01, 'metal_escuro', lados=4)                # guarda-sol
    L.cone(0.24, 0.12, (1.55, -0.7, p + 0.36), 'amarelo', lados=8)
    # Caminho de pedras do portão ao pórtico e jardim
    for i in range(4):
        L.caixa((0.22, 0.16, 0.015), (px - 0.1 + (i % 2) * 0.12, -1.75 + i * 0.3, p), 'pedra')
    palmeira(-0.25, -1.45, 0.85)
    palmeira(1.68, 0.0, 0.75)
    palmeira(-1.75, 1.6, 0.8)
    L.arvore((1.4, 1.65, p), 0.85, 'verde_escuro')
    L.arvore((0.2, 1.7, p), 0.7, 'verde')
    for (x, y, cor) in ((-0.4, -1.75, 'verde_escuro'), (0.0, -1.25, 'folha'), (1.72, -1.72, 'verde'),
                        (-1.75, 0.9, 'verde_escuro')):
        L.arbusto((x, y, p), 0.12, cor)
    # Muro com painel de madeira, portão de correr e portãozinho
    m, hm = 1.92, 0.3
    L.caixa((1.1, 0.06, hm), (-0.15, -m, p), 'parede')
    L.caixa((1.25, 0.06, hm), (1.265, -m, p), 'parede')
    L.caixa((0.9, 0.02, hm - 0.06), (1.3, -m - 0.02, p + 0.03), 'madeira')
    L.caixa((1.19, 0.04, hm - 0.02), (-1.295, -m, p), 'escuro')                                    # portão de correr
    L.caixa((0.24, 0.03, hm - 0.02), (px - 0.03, -m, p), 'escuro')                               # portãozinho
    for s in (-1, 1):
        L.caixa((0.06, 2 * m, hm), (s * m, 0, p), 'parede')
    L.caixa((2 * m, 0.06, hm), (0, m, p), 'parede')


L.principal(__file__, construir)
