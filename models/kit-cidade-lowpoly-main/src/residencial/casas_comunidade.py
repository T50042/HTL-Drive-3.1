"""Casas de comunidade (1×1): casas autoconstruídas encostadas, de tijolo aparente e reboco pintado em cores
claras, lajes empilhadas em dois e três andares, escadinha externa com corrimão até o andar de cima, caixas
d'água azuis, esperas de ferro para crescer, varal colorido, vasos de planta e uma bananeira no beco."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _desgaste as D  # noqa: E402
import _residencial as R  # noqa: E402



def bloco(x0, x1, y0, y1, z, h, cor, juntas=()):
    """Um pavimento (caixa) e, se for de tijolo, juntas de argamassa desenhadas nas faces pedidas."""
    L.caixa((x1 - x0, y1 - y0, h), ((x0 + x1) / 2, (y0 + y1) / 2, z), cor)
    for face in juntas:
        plano = {'frente': y0, 'tras': y1, 'direita': x1, 'esquerda': x0}[face]
        a, b = (x0, x1) if face in ('frente', 'tras') else (y0, y1)
        for k in range(1, 4):
            zz = z + h * k / 4
            D.decal(face, plano, [(a + 0.02, zz - 0.004), (b - 0.02, zz - 0.004), (b - 0.02, zz + 0.004),
                                  (a + 0.02, zz + 0.004)], 'reboco', 0.003)


def laje(x0, x1, y0, y1, z, borda=0.03):
    L.caixa((x1 - x0 + 2 * borda, y1 - y0 + 2 * borda, 0.05), ((x0 + x1) / 2, (y0 + y1) / 2, z), 'concreto')
    return z + 0.05


def janela(face, plano, u, zc, w=0.16, h=0.16, cor='vidro'):
    pos = (u, plano, zc) if face in ('frente', 'tras') else (plano, u, zc)
    L.placa(w + 0.05, h + 0.05, pos, 'concreto', face, espessura=0.02)
    off = 0.02 if face in ('tras', 'direita') else -0.02
    lateral = face in ('direita', 'esquerda')
    pos = (pos[0] + (off if lateral else 0), pos[1] + (0 if lateral else off), zc)
    L.placa(w, h, pos, cor, face, espessura=0.015)


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'concreto', chanfro=0.02)
    piso, h = 0.08, 0.48

    # Casa A (esquerda): térreo rosa, segundo andar de tijolo recuado, terracinho na frente
    ax0, ax1, ay0, ay1 = -0.88, -0.16, -0.6, 0.4
    bloco(ax0, ax1, ay0, ay1, piso, h, 'parede_rosa')
    za = laje(ax0, ax1, ay0, ay1, piso + h)
    L.placa(0.16, 0.38, (-0.32, ay0, piso + 0.19), 'telhado_azul', 'frente')
    janela('frente', ay0, -0.66, piso + 0.3, w=0.2)
    for k in range(3):
        L.placa(0.012, 0.18, (-0.73 + k * 0.07, ay0 - 0.035, piso + 0.3), 'metal_escuro', 'frente', espessura=0.01)
    janela('esquerda', ax0, -0.1, piso + 0.3)
    ay0b = ay0 + 0.25
    bloco(ax0, ax1, ay0b, ay1, za, 0.46, 'tijolo', juntas=('frente', 'esquerda', 'tras'))
    L.placa(0.16, 0.36, (-0.3, ay0b, za + 0.18), 'madeira', 'frente')
    janela('frente', ay0b, -0.62, za + 0.27)
    janela('tras', ay1, -0.5, za + 0.27)
    zta = laje(ax0, ax1, ay0b, ay1, za + 0.46)
    L.caixa((ax1 - ax0, 0.025, 0.025), ((ax0 + ax1) / 2, ay0 - 0.01, za + 0.2), 'metal_escuro')   # guarda-corpo
    for x in (ax0 + 0.02, -0.52, ax1 - 0.02):
        L.caixa((0.022, 0.022, 0.2), (x, ay0 - 0.01, za), 'metal_escuro')
    L.caixa((0.12, 0.12, 0.09), (-0.75, ay0 + 0.1, za), 'tijolo')                               # vaso
    L.arbusto((-0.75, ay0 + 0.1, za + 0.09), 0.09, 'verde')
    R.caixa_dagua((-0.68, 0.15, zta), r=0.12, h=0.14)
    for (x, y) in ((ax0 + 0.03, ay0b + 0.03), (ax1 - 0.03, ay0b + 0.03), (ax1 - 0.03, ay1 - 0.03)):
        L.cano((x, y, zta), (x, y, zta + 0.14), 0.007, 'metal_escuro', lados=3)                # esperas

    # Casa B (direita): térreo de tijolo, segundo andar azul, quartinho de tijolo no terceiro
    bx0, bx1, by0, by1 = 0.02, 0.88, -0.3, 0.85
    bloco(bx0, bx1, by0, by1, piso, h, 'tijolo', juntas=('frente', 'direita'))
    zb = laje(bx0, bx1, by0, by1, piso + h)
    L.placa(0.16, 0.38, (0.79, by0, piso + 0.19), 'verde_escuro', 'frente')
    janela('direita', bx1, 0.0, piso + 0.3)
    janela('direita', bx1, 0.5, piso + 0.3)
    bloco(bx0, bx1, by0, by1, zb, 0.46, 'parede_azul_clara')
    L.placa(0.16, 0.36, (0.62, by0, zb + 0.18), 'amarelo', 'frente')
    janela('frente', by0, 0.25, zb + 0.27, w=0.22)
    janela('direita', bx1, 0.1, zb + 0.27)
    janela('direita', bx1, 0.55, zb + 0.27)
    janela('tras', by1, 0.3, zb + 0.27)
    ztb = laje(bx0, bx1, by0, by1, zb + 0.46)
    cx0, cy0 = 0.4, 0.35
    bloco(cx0, bx1, cy0, by1, ztb, 0.42, 'tijolo', juntas=('frente', 'direita'))
    L.placa(0.15, 0.34, (0.52, cy0, ztb + 0.17), 'telhado_azul', 'frente')
    janela('direita', bx1, 0.6, ztb + 0.26)
    ztc = laje(cx0, bx1, cy0, by1, ztb + 0.42)
    R.caixa_dagua((0.7, 0.62, ztc), r=0.12, h=0.14)
    # Laje aberta do terceiro andar: mureta, varal colorido e vasos
    L.caixa((bx1 - bx0, 0.04, 0.1), ((bx0 + bx1) / 2, by0 + 0.02, ztb), 'tijolo')
    L.caixa((0.04, cy0 - by0 - 0.04, 0.1), (bx0 + 0.02, (by0 + cy0) / 2 + 0.02, ztb), 'tijolo')
    for x in (0.1, 0.36):
        L.cano((x, 0.0, ztb), (x, 0.0, ztb + 0.34), 0.008, 'metal', lados=4)
    L.cano((0.1, 0.0, ztb + 0.33), (0.36, 0.0, ztb + 0.33), 0.004, 'escuro', lados=3)
    for (x, cor) in ((0.15, 'vermelho'), (0.23, 'flor_amarela'), (0.31, 'telhado_verde')):
        L.caixa((0.06, 0.01, 0.09), (x, 0.0, ztb + 0.23), cor)
    L.caixa((0.1, 0.1, 0.08), (0.75, by0 + 0.12, ztb), 'telhado_vermelho')
    L.arbusto((0.75, by0 + 0.12, ztb + 0.08), 0.08, 'folha')
    L.cone(0.07, 0.04, (0.84, 0.2, ztb + 0.42), 'parede', lados=6)                                # antena parabólica
    L.cano((0.84, 0.2, ztb + 0.3), (0.84, 0.2, ztb + 0.43), 0.006, 'metal', lados=3)

    # Escadinha externa na frente da casa B até a porta do segundo andar
    xs, n, ye = 0.06, 7, by0 - 0.08
    run, sobe = 0.062, (zb - piso) / 7
    pts = [(xs, piso)]
    for i in range(n):
        pts += [(xs + i * run, piso + (i + 1) * sobe), (xs + (i + 1) * run, piso + (i + 1) * sobe)]
    pts.append((xs + n * run, piso))
    L.prisma(pts, 0.15, (0, ye, 0), 'concreto_escuro', eixo='Y')
    xl = xs + n * run
    L.caixa((0.28, 0.15, 0.03), (xl + 0.14, ye, zb - 0.03), 'concreto_escuro')                  # patamar
    L.caixa((0.03, 0.03, zb - 0.03 - piso), (xl + 0.26, ye - 0.05, piso), 'concreto_escuro')
    yc = ye - 0.07
    L.cano((xs + 0.02, yc, piso + 0.26), (xl, yc, zb + 0.24), 0.008, 'metal_escuro', lados=4)
    L.cano((xl, yc, zb + 0.24), (xl + 0.27, yc, zb + 0.24), 0.008, 'metal_escuro', lados=4)
    for (x, z) in ((xs + 0.02, piso + 0.03), (xl, zb), (xl + 0.27, zb)):
        L.cano((x, yc, z), (x, yc, z + 0.23), 0.007, 'metal_escuro', lados=4)

    # Beco: bananeira, vasos de lata e um banquinho
    L.cilindro(0.04, 0.34, (-0.68, -0.74, piso), 'verde_escuro', lados=5)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        L.caixa((0.26, 0.08, 0.012), (-0.68 + 0.12 * math.cos(a), -0.74 + 0.12 * math.sin(a), piso + 0.33), 'folha',
                rot=(0, 28, math.degrees(a)))
    for (x, y, cor) in ((-0.07, -0.75, 'verde'), (-0.07, -0.55, 'folha'), (0.35, -0.75, 'verde')):
        L.cilindro(0.04, 0.07, (x, y, piso), 'metal', lados=6)
        L.arbusto((x, y, piso + 0.07), 0.065, cor)
    L.caixa((0.22, 0.08, 0.06), (-0.4, -0.8, piso), 'madeira')


L.principal(__file__, construir)
