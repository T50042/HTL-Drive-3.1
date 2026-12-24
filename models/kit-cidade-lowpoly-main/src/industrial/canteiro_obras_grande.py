"""Canteiro de Obras Grande (2×2): prédio em construção com quatro lajes de concreto, alvenaria de tijolo subindo,
andaime na fachada, grua amarela de torre com a lança giratória içando um balde, contêiner do escritório da obra,
betoneira, montes de areia e brita, paletes de tijolo e tapume em volta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'terra', chanfro=0.02)
    piso = 0.06

    # Esqueleto do prédio: quatro pavimentos, o último com laje em forma de madeira
    ox, oy, w, d, pe = -0.55, 0.55, 1.8, 1.4, 0.45
    L.caixa((w + 0.08, d + 0.08, 0.04), (ox, oy, piso), 'concreto_escuro')
    z1 = piso + 0.04
    xs = (ox - w / 2, ox, ox + w / 2)
    ys = (oy - d / 2, oy + d / 2)
    for k in range(4):
        z0 = z1 + k * pe
        for x in xs:
            for y in ys:
                L.caixa((0.08, 0.08, pe - 0.05), (x, y, z0), 'concreto')
        if k < 3:
            L.caixa((w + 0.12, d + 0.12, 0.05), (ox, oy, z0 + pe - 0.05), 'concreto')
        else:
            L.caixa((w / 2 + 0.06, d + 0.12, 0.05), (ox - w / 4, oy, z0 + pe - 0.05), 'concreto')
            L.caixa((w / 2 + 0.06, d + 0.12, 0.04), (ox + w / 4 + 0.03, oy, z0 + pe - 0.05), 'madeira')
            for i in range(4):
                L.caixa((0.02, d + 0.12, 0.012), (ox + 0.08 + i * 0.22, oy, z0 + pe - 0.01), 'metal_escuro')
    ztop = z1 + 4 * pe
    for x in xs[:2]:
        for y in ys:
            L.caixa((0.08, 0.08, 0.12), (x, y, ztop), 'concreto')
            L.caixa((0.014, 0.014, 0.14), (x, y, ztop + 0.12), 'escuro')
    # Alvenaria: térreo e 1º andar quase fechados, 2º andar começando
    for k, frac in ((0, 1.0), (1, 1.0), (2, 0.5)):
        z0 = z1 + k * pe
        L.caixa((w * frac, 0.07, pe - 0.05), (ox - w * (1 - frac) / 2, oy + d / 2, z0), 'telhado_vermelho')
        L.caixa((0.07, d * frac, pe - 0.05), (ox - w / 2, oy + d * (1 - frac) / 2, z0), 'telhado_vermelho')
    L.caixa((w / 2, 0.07, pe - 0.05), (ox - w / 4, oy - d / 2, z1), 'telhado_vermelho')
    L.caixa((0.07, d / 2, pe - 0.05), (ox + w / 2, oy + d / 4, z1), 'telhado_vermelho')
    L.caixa((w / 2, 0.07, 0.2), (ox + w / 4, oy - d / 2, z1 + pe), 'telhado_vermelho')

    # Andaime na fachada da frente
    ay = oy - d / 2 - 0.2
    for x in (ox - w / 2 + 0.05, ox, ox + w / 2 - 0.05):
        L.cano((x, ay, piso), (x, ay, piso + 1.45), 0.012, 'metal_escuro', lados=4)
    for z in (0.45, 0.9, 1.35):
        L.caixa((w + 0.05, 0.14, 0.02), (ox, ay + 0.06, piso + z), 'madeira')
        L.caixa((w, 0.015, 0.015), (ox, ay - 0.05, piso + z + 0.16), 'amarelo')
    L.caixa((0.1, 0.4, 0.015), (ox - w / 2 - 0.15, ay - 0.05, piso + 0.22), 'madeira', rot=(30, 0, 90))

    # Grua de torre: base, mastro treliçado (faixas escuras), lança giratória gira_1
    gx, gy = 1.25, 1.2
    L.caixa((0.4, 0.4, 0.12), (gx, gy, piso), 'concreto', chanfro=0.01)
    alt = 2.75
    L.caixa((0.16, 0.16, alt), (gx, gy, piso + 0.12), 'amarelo')
    for i in range(4):
        L.caixa((0.17, 0.17, 0.03), (gx, gy, piso + 0.5 + i * 0.6), 'metal_escuro')
    zt = piso + 0.12 + alt
    lanca = [
        L.caixa((0.26, 0.26, 0.08), (gx, gy, zt), 'metal_escuro'),                            # coroa de giro
        L.caixa((0.18, 0.2, 0.16), (gx + 0.12, gy - 0.2, zt + 0.02), 'parede'),                 # cabine
        L.caixa((0.02, 0.15, 0.08), (gx + 0.21, gy - 0.2, zt + 0.07), 'vidro_escuro'),
        L.cilindro(0.1, 0.4, (gx, gy, zt + 0.08), 'amarelo', lados=4, r_topo=0.02, rot=(0, 0, 45)),   # torre de topo
        L.prisma([(-0.07, 0), (0.07, 0), (0, 0.12)], 2.5, (gx - 1.25, gy, zt + 0.08), 'amarelo', eixo='X'),  # lança
        L.caixa((0.66, 0.12, 0.06), (gx + 0.35, gy, zt + 0.08), 'amarelo'),                      # contralança
        L.caixa((0.18, 0.22, 0.2), (gx + 0.55, gy, zt - 0.06), 'concreto'),                     # contrapeso
        L.cano((gx, gy, zt + 0.48), (gx - 1.4, gy, zt + 0.2), 0.008, 'escuro', lados=3),        # tirantes
        L.cano((gx, gy, zt + 0.48), (gx + 0.64, gy, zt + 0.14), 0.008, 'escuro', lados=3),
        L.caixa((0.1, 0.12, 0.05), (gx - 0.6, gy, zt + 0.03), 'metal_escuro'),                 # carrinho
        L.cano((gx - 0.6, gy, zt + 0.03), (gx - 0.6, gy, piso + 1.05), 0.006, 'escuro', lados=3),
        L.cilindro(0.09, 0.14, (gx - 0.6, gy, piso + 0.9), 'laranja', lados=6, r_topo=0.06),   # balde de concreto
    ]
    L.animar(lanca, 'gira_1', (gx, gy, zt))

    # Contêiner do escritório da obra
    L.caixa((0.75, 0.38, 0.36), (-1.4, -1.35, piso), 'telhado_azul', chanfro=0.01)
    I.faixas('frente', -1.54, piso, 0.36, -1.75, -1.05, 3, cor='vidro_escuro', larg=0.015, esp=0.008)
    L.placa(0.22, 0.12, (-1.25, -1.54, piso + 0.24), 'vidro', 'frente', espessura=0.02)
    L.placa(0.12, 0.26, (-1.6, -1.54, piso + 0.13), 'parede', 'frente', espessura=0.02)

    # Betoneira, areia, brita, tijolos
    L.caixa((0.06, 0.2, 0.1), (0.55, -0.85, piso), 'metal_escuro')
    L.cilindro(0.12, 0.22, (0.55, -0.85, piso + 0.1), 'laranja', lados=8, r_topo=0.07, rot=(0, -40, 0))
    L.cilindro(0.38, 0.18, (1.25, -0.4, piso), 'areia', lados=7, r_topo=0.14)
    L.cupula(0.14, (1.25, -0.4, piso + 0.18), 'areia', lados=7, aneis=2)
    L.cilindro(0.26, 0.14, (1.5, -1.1, piso), 'concreto_escuro', lados=6, r_topo=0.08)
    for (x, y, cor) in ((-0.3, -1.15, 'telhado_vermelho'), (0.05, -1.15, 'concreto')):
        z = I.palete(x, y, piso, larg=0.3, prof=0.3)
        I.tijolos(x, y, z, 0.28, 0.28, 0.18, cor=cor, vaos=1)
    L.caixa((0.2, 1.2, 0.02), (0.75, -1.35, piso), 'madeira')                            # caminho de tábuas

    # Tapume em volta, com portão aberto na frente
    t = 0.24
    L.caixa((2.4, 0.03, t), (-0.78, -1.97, piso), 'metal')
    L.caixa((0.6, 0.03, t), (1.68, -1.97, piso), 'metal')
    L.caixa((0.03, 3.94, t), (-1.97, 0.0, piso), 'metal')
    L.caixa((0.03, 3.94, t), (1.97, 0.0, piso), 'metal')
    L.caixa((3.94, 0.03, t), (0.0, 1.97, piso), 'metal')
    L.caixa((2.4, 0.035, 0.05), (-0.78, -1.975, piso + 0.13), 'telhado_azul')
    L.caixa((0.6, 0.035, 0.05), (1.68, -1.975, piso + 0.13), 'telhado_azul')
    L.caixa((0.025, 0.6, t), (1.36, -1.65, piso), 'metal')                               # folha do portão aberta


L.principal(__file__, construir)
