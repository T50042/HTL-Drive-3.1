"""Canteiro de Obras (1×1): sobrado em construção com esqueleto de concreto (pilares, lajes e ferragem à mostra),
parte da alvenaria de tijolo, andaime com tábuas na fachada, tapume em volta, betoneira laranja, areia e tijolos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def betoneira(x, y, z):
    L.caixa((0.06, 0.2, 0.1), (x, y, z), 'metal_escuro')
    L.cilindro(0.11, 0.2, (x, y, z + 0.1), 'laranja', lados=8, r_topo=0.06, rot=(0, -40, 0))
    L.cilindro(0.04, 0.04, (x - 0.1, y - 0.1, z), 'escuro', lados=6, rot=(90, 0, 0))


def construir():
    L.caixa((2.0, 2.0, 0.06), (0, 0, 0), 'terra', chanfro=0.02)
    piso = 0.06

    # Esqueleto de concreto: dois pavimentos + pilares do terceiro com ferragem
    ox, oy, w, d, pe = -0.12, 0.3, 1.1, 0.85, 0.5
    L.caixa((w + 0.06, d + 0.06, 0.04), (ox, oy, piso), 'concreto_escuro')         # radier
    xs = (ox - w / 2, ox, ox + w / 2)
    ys = (oy - d / 2, oy + d / 2)
    for k in range(2):
        z0 = piso + 0.04 + k * pe
        for x in xs:
            for y in ys:
                L.caixa((0.07, 0.07, pe - 0.05), (x, y, z0), 'concreto')
        if k == 0:
            L.caixa((w + 0.1, d + 0.1, 0.05), (ox, oy, z0 + pe - 0.05), 'concreto')     # laje
        else:                                                                      # laje meio concretada, meio forma
            L.caixa((w / 2 + 0.05, d + 0.1, 0.05), (ox - w / 4, oy, z0 + pe - 0.05), 'concreto')
            L.caixa((w / 2 + 0.05, d + 0.1, 0.04), (ox + w / 4 + 0.025, oy, z0 + pe - 0.05), 'madeira')
            for i in range(3):
                L.caixa((0.02, d + 0.1, 0.012), (ox + 0.1 + i * 0.17, oy, z0 + pe - 0.01), 'metal_escuro')
        L.caixa((w + 0.1, 0.02, 0.05), (ox, oy - d / 2 - 0.06, z0 + pe - 0.05), 'concreto_escuro')
    ztop = piso + 0.04 + 2 * pe
    for x in xs[:2]:                                                               # pilares do 3º, em andamento
        for y in ys:
            L.caixa((0.07, 0.07, 0.18), (x, y, ztop), 'concreto')
            L.caixa((0.012, 0.012, 0.14), (x, y, ztop + 0.18), 'escuro')
    L.caixa((0.012, 0.012, 0.16), (ox + w / 2, oy - d / 2, ztop), 'escuro')
    L.caixa((0.012, 0.012, 0.16), (ox + w / 2, oy + d / 2, ztop), 'escuro')
    # Alvenaria de tijolo: fundo e lado esquerdo do térreo, meia parede na frente, um pano no 1º andar
    z1 = piso + 0.04
    L.caixa((w, 0.06, pe - 0.05), (ox, oy + d / 2, z1), 'telhado_vermelho')
    L.caixa((0.06, d, pe - 0.05), (ox - w / 2, oy, z1), 'telhado_vermelho')
    L.caixa((w / 2, 0.06, 0.24), (ox - w / 4, oy - d / 2, z1), 'telhado_vermelho')
    L.caixa((w / 2, 0.06, pe - 0.05), (ox + w / 4, oy + d / 2, z1 + pe), 'telhado_vermelho')
    L.caixa((0.06, d / 2, 0.3), (ox - w / 2, oy + d / 4, z1 + pe), 'telhado_vermelho')

    # Andaime na fachada da frente: montantes, travessas e tábuas
    ay = oy - d / 2 - 0.2
    for x in (ox - w / 2 + 0.05, ox + 0.05, ox + w / 2 - 0.05):
        L.cano((x, ay, piso), (x, ay, piso + 1.15), 0.012, 'metal_escuro', lados=4)
    for z in (0.5, 1.0):
        L.caixa((w + 0.05, 0.14, 0.02), (ox, ay + 0.06, piso + z), 'madeira')
        L.caixa((w, 0.015, 0.015), (ox, ay - 0.05, piso + z + 0.18), 'amarelo')       # guarda-corpo
    L.cano((ox - w / 2 + 0.05, ay, piso + 0.05), (ox + 0.05, ay, piso + 0.5), 0.01, 'metal_escuro', lados=4)

    # Tapume de chapa pintada em volta, com portão aberto na frente
    t = 0.22
    L.caixa((0.75, 0.03, t), (-0.6, -0.97, piso), 'metal')
    L.caixa((0.65, 0.03, t), (0.65, -0.97, piso), 'metal')
    L.caixa((0.03, 1.94, t), (-0.97, 0.0, piso), 'metal')
    L.caixa((0.03, 1.94, t), (0.97, 0.0, piso), 'metal')
    L.caixa((1.94, 0.03, t), (0.0, 0.97, piso), 'metal')
    L.caixa((0.025, 0.45, t), (0.3, -0.72, piso), 'metal')                     # folha do portão aberta
    L.caixa((0.75, 0.035, 0.05), (-0.6, -0.975, piso + 0.12), 'telhado_azul')          # faixa pintada
    L.caixa((0.65, 0.035, 0.05), (0.65, -0.975, piso + 0.12), 'telhado_azul')

    # Betoneira, areia, brita, tijolos e carrinho de mão
    betoneira(0.65, -0.5, piso)
    L.cilindro(0.26, 0.14, (-0.6, -0.58, piso), 'areia', lados=7, r_topo=0.1)
    L.cupula(0.1, (-0.6, -0.58, piso + 0.14), 'areia', lados=7, aneis=2)
    L.cilindro(0.16, 0.1, (-0.75, -0.18, piso), 'concreto_escuro', lados=6, r_topo=0.06)
    z = I.palete(0.7, 0.05, piso)
    I.tijolos(0.7, 0.05, z, 0.26, 0.26, 0.16, vaos=1)
    z = I.palete(0.7, 0.4, piso)
    I.tijolos(0.7, 0.4, z, 0.26, 0.26, 0.1, cor='concreto', vaos=1)                     # blocos de concreto
    c = I.Local(0.2, -0.6, piso, 20)
    c.caixa((0.13, 0.18, 0.06), (0, 0, 0.06), 'metal_escuro')
    c.roda(0.015, -0.12, r=0.035, larg=0.03)
    c.caixa((0.1, 0.12, 0.012), (0, 0.13, 0.07), 'madeira_escura')
    L.caixa((0.12, 0.6, 0.02), (-0.15, -0.55, piso), 'madeira')                         # passarela de tábua


L.principal(__file__, construir)
