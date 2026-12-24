"""Prédio econômico (1×1): prédio de apartamentos de três andares só pintado de verde-claro, sem portaria nem
garagem, com escada de concreto aparente subindo pela lateral até os patamares de cada andar, janelas simples,
caixas d'água azuis e varal na laje."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402



def lance(x, ya, yb, za, zb, larg=0.22):
    """Lance de escada reto de (ya, za) a (yb, zb): laje inclinada com três degraus marcados."""
    comp = abs(yb - ya)
    ang = math.degrees(math.atan2(zb - za, comp)) * (1 if yb > ya else -1)
    hip = math.hypot(comp, zb - za)
    L.caixa((larg, hip, 0.04), (x, (ya + yb) / 2, (za + zb) / 2 - 0.03), 'concreto', rot=(ang, 0, 0))
    for i in range(1, 4):
        t = i / 4
        L.caixa((larg, 0.035, 0.03), (x, ya + (yb - ya) * t, za + (zb - za) * t - 0.01), 'concreto_escuro')


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'piso', chanfro=0.02)
    piso = 0.08
    L.caixa((0.5, 0.28, 0.012), (-0.6, 0.8, piso), 'grama')
    # Corpo de três andares, só pintado
    x0, x1, y0, y1, h, n = -0.86, 0.4, -0.75, 0.78, 0.45, 3
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    L.caixa((x1 - x0, y1 - y0, n * h), (cx, cy, piso), 'tinta_verde', chanfro=0.015)
    L.caixa((x1 - x0 + 0.03, y1 - y0 + 0.03, 0.06), (cx, cy, piso), 'concreto_escuro')
    topo = piso + n * h
    lx, ly, e = x1 - x0 + 0.02, y1 - y0 + 0.02, 0.05
    L.caixa((lx - 0.04, ly - 0.04, 0.01), (cx, cy, topo), 'concreto_escuro')                 # laje impermeabilizada
    for (sx, sy, px, py) in ((lx, e, cx, y0 - 0.01 + e / 2), (lx, e, cx, y1 + 0.01 - e / 2),
                             (e, ly - 2 * e, x0 - 0.01 + e / 2, cy), (e, ly - 2 * e, x1 + 0.01 - e / 2, cy)):
        L.caixa((sx, sy, 0.08), (px, py, topo), 'tinta_verde')                                 # platibanda
    for i in range(n):
        z = piso + i * h
        L.janelas('frente', y0, z + 0.27, x0 + 0.05, x1 - 0.05, 3, 0.18, 0.18)
        L.janelas('tras', y1, z + 0.27, x0 + 0.05, x1 - 0.05, 3, 0.16, 0.16)
        L.janelas('esquerda', x0, z + 0.27, y0 + 0.1, y1 - 0.1, 2, 0.16, 0.16)
        for k in range(3):                                                                     # peitoris
            xc = x0 + 0.05 + (x1 - x0 - 0.1) * (k + 0.5) / 3
            L.caixa((0.22, 0.04, 0.02), (xc, y0 - 0.02, z + 0.17), 'concreto')
    for (xa, za) in ((x0 + 0.47, piso + h + 0.08), (x0 + 0.88, piso + 2 * h + 0.08)):         # ar-condicionado
        L.caixa((0.14, 0.07, 0.09), (xa, y0 - 0.035, za), 'parede')
    L.placa(0.17, 0.34, (x1 - 0.12, y0, piso + 0.17), 'metal_escuro', 'frente')               # porta do térreo
    L.caixa((0.25, 0.1, 0.025), (x1 - 0.12, y0 - 0.05, piso), 'concreto')
    # Escada aparente na lateral: lances alternados, meio-patamar no fundo e patamar de cada andar na frente
    xi, xe, xm = 0.53, 0.8, 0.665
    yf, yt = -0.45, 0.32
    zs = [piso + k * h / 2 for k in range(2 * (n - 1) + 1)]
    for k in range(len(zs) - 1):
        if k % 2 == 0:
            lance(xe, yf, yt, zs[k], zs[k + 1])
        else:
            lance(xi, yt, yf, zs[k], zs[k + 1])
    for k in range(1, len(zs)):
        if k % 2 == 1:
            L.caixa((0.53, 0.3, 0.04), (xm, yt + 0.15, zs[k] - 0.04), 'concreto')       # meio-patamar
        else:
            L.caixa((0.53, 0.32, 0.04), (xm, yf - 0.15, zs[k] - 0.04), 'concreto')            # patamar
            L.placa(0.17, 0.34, (x1, yf - 0.16, zs[k] + 0.17), 'madeira', 'direita')         # porta do apto
            L.caixa((0.02, 0.32, 0.02), (0.92, yf - 0.15, zs[k] + 0.18), 'metal_escuro')       # guarda-corpo
            L.caixa((0.5, 0.02, 0.02), (xm, yf - 0.3, zs[k] + 0.18), 'metal_escuro')
    for y in (yf - 0.3, yt + 0.3):                                                             # pilares
        L.caixa((0.05, 0.05, zs[-1] + 0.02 - piso), (0.9, y, piso), 'concreto_escuro')
    for k in range(0, len(zs) - 1, 2):                                                       # corrimão externo
        a, b = (yf, zs[k] + 0.18), (yt, zs[k + 1] + 0.18)
        L.cano((0.92, a[0], a[1]), (0.92, b[0], b[1]), 0.01, 'metal_escuro', lados=4)
    # Laje: caixas d'água azuis e varal
    for x in (-0.6, -0.3):
        L.cilindro(0.11, 0.14, (x, 0.45, topo), 'cano', lados=10, r_topo=0.13)
        L.cilindro(0.135, 0.03, (x, 0.45, topo + 0.14), 'telhado_azul', lados=10, r_topo=0.1)
    for x in (-0.6, 0.2):
        L.cano((x, -0.2, topo), (x, -0.2, topo + 0.25), 0.01, 'metal_escuro', lados=4)
    L.caixa((0.8, 0.006, 0.006), (-0.2, -0.2, topo + 0.24), 'metal_escuro')
    for x, cor in ((-0.4, 'vermelho'), (-0.22, 'parede'), (0.0, 'amarelo')):
        L.caixa((0.1, 0.012, 0.11), (x, -0.2, topo + 0.13), cor)
    # Calçada: arvorezinha e lixeira
    L.arvore((-0.55, 0.82, piso), 0.45, 'verde')
    L.cilindro(0.05, 0.13, (-0.75, -0.86, piso), 'verde_escuro', lados=6)


L.principal(__file__, construir)
