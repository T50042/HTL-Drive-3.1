"""Casa com terraço (1×1): sobrado cor de pêssego com garagem e laje no alto com mureta e guarda-corpo, área de
churrasco coberta por um telhado leve sobre pilares de metal, churrasqueira de tijolo com chaminé, mesa,
caixa d'água azul e vasos, muro baixo com portão e jardinzinho na frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _residencial as R  # noqa: E402



def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    cx, cy, larg, prof, andar = -0.02, 0.22, 1.3, 1.0, 0.55
    frente, direita = cy - prof / 2, cx + larg / 2
    L.caixa((0.56, 0.66, 0.015), (0.3, -0.6, piso), 'concreto')           # entrada de carro
    L.caixa((0.2, 0.6, 0.015), (-0.25, -0.62, piso), 'piso')              # caminho
    # Térreo, laje do meio, andar de cima e laje do terraço
    L.caixa((larg, prof, andar), (cx, cy, piso), 'parede_pessego', chanfro=0.015)
    L.caixa((larg + 0.04, prof + 0.04, 0.04), (cx, cy, piso), 'concreto_escuro')          # rodapé
    z1 = piso + andar
    L.caixa((larg + 0.06, prof + 0.06, 0.05), (cx, cy, z1), 'parede', chanfro=0.008)
    L.caixa((larg, prof, andar), (cx, cy, z1 + 0.05), 'parede_pessego', chanfro=0.015)
    zt = z1 + 0.05 + andar
    L.caixa((larg + 0.08, prof + 0.08, 0.06), (cx, cy, zt), 'parede', chanfro=0.008)
    zt += 0.06
    L.caixa((larg - 0.04, prof - 0.04, 0.005), (cx, cy, zt), 'piso')                        # piso do terraço
    # Térreo: garagem com portão de enrolar, porta e janela
    L.placa(0.52, 0.42, (0.3, frente, piso + 0.21), 'metal', 'frente')
    for i in range(4):
        L.placa(0.52, 0.012, (0.3, frente - 0.012, piso + 0.06 + i * 0.1), 'metal_escuro', 'frente', espessura=0.01)
    L.placa(0.18, 0.38, (-0.22, frente, piso + 0.19), 'madeira_escura', 'frente')
    L.janelas('frente', frente, piso + 0.32, -0.62, -0.4, 1, 0.2, 0.2, moldura='parede')
    L.janelas('direita', direita, piso + 0.32, cy - 0.3, cy + 0.3, 2, 0.18, 0.2, moldura='parede')
    # Andar de cima: janelas e uma sacadinha
    za = z1 + 0.05
    L.janelas('frente', frente, za + 0.3, -0.62, -0.1, 2, 0.2, 0.22, moldura='parede')
    L.placa(0.3, 0.38, (0.32, frente, za + 0.21), 'vidro', 'frente')
    L.caixa((0.46, 0.18, 0.03), (0.32, frente - 0.09, za), 'parede')
    L.caixa((0.46, 0.015, 0.13), (0.32, frente - 0.175, za + 0.03), 'metal_escuro')
    L.janelas('direita', direita, za + 0.3, cy - 0.3, cy + 0.3, 2, 0.18, 0.22, moldura='parede')
    L.janelas('tras', cy + prof / 2, za + 0.3, -0.5, 0.4, 2, 0.18, 0.22, moldura='parede')
    L.janelas('esquerda', cx - larg / 2, piso + 0.32, cy - 0.2, cy + 0.2, 1, 0.18, 0.2, moldura='parede')

    # Terraço: mureta, guarda-corpo de metal na frente e na lateral
    x0, x1, y0, y1 = cx - larg / 2, cx + larg / 2, cy - prof / 2, cy + prof / 2
    e, hm = 0.05, 0.12
    L.caixa((larg, e, hm), (cx, y0 + e / 2, zt), 'parede')
    L.caixa((larg, e, hm), (cx, y1 - e / 2, zt), 'parede')
    L.caixa((e, prof - 2 * e, hm), (x0 + e / 2, cy, zt), 'parede')
    L.caixa((e, prof - 2 * e, hm), (x1 - e / 2, cy, zt), 'parede')
    L.caixa((larg, 0.025, 0.02), (cx, y0 + e / 2, zt + 0.25), 'metal_escuro')
    L.caixa((0.025, prof, 0.02), (x1 - e / 2, cy, zt + 0.25), 'metal_escuro')
    for x in (x0 + 0.03, cx, x1 - 0.03):
        L.caixa((0.02, 0.02, 0.14), (x, y0 + e / 2, zt + hm), 'metal_escuro')

    # Área de churrasco: telhado leve (uma água) sobre quatro pilares de metal, na metade de trás
    yc0, yc1, hc = cy - 0.02, y1 - 0.03, 0.5
    for x in (x0 + 0.06, x1 - 0.06):
        for y in (yc0, yc1 - 0.03):
            L.caixa((0.035, 0.035, hc + (0.03 if y < cy else 0)), (x, y, zt), 'metal_escuro')
    L.caixa((larg + 0.06, yc1 - yc0 + 0.14, 0.03), (cx, (yc0 + yc1) / 2, zt + hc - 0.01), 'metal', rot=(-5, 0, 0))
    # Churrasqueira de tijolo com boca escura, bancada e chaminé
    bx = x0 + 0.3
    L.caixa((0.42, 0.2, 0.3), (bx, y1 - 0.15, zt), 'tijolo', chanfro=0.01)
    L.placa(0.2, 0.1, (bx, y1 - 0.25, zt + 0.2), 'escuro', 'frente')
    L.caixa((0.46, 0.24, 0.03), (bx, y1 - 0.15, zt + 0.3), 'concreto')
    L.caixa((0.12, 0.12, 0.45), (bx - 0.12, y1 - 0.12, zt + 0.33), 'tijolo')
    L.caixa((0.16, 0.16, 0.03), (bx - 0.12, y1 - 0.12, zt + 0.78), 'concreto_escuro')
    # Mesa com bancos e uma pia
    L.caixa((0.36, 0.2, 0.025), (cx + 0.25, cy + 0.22, zt + 0.15), 'madeira')
    L.caixa((0.06, 0.12, 0.15), (cx + 0.25, cy + 0.22, zt), 'madeira_escura')
    for dy in (-0.15, 0.15):
        L.caixa((0.32, 0.07, 0.08), (cx + 0.25, cy + 0.22 + dy, zt), 'madeira_escura')
    # Metade da frente aberta: caixa d'água, vasos e varal
    R.caixa_dagua((x1 - 0.2, y0 + 0.2, zt))
    for x in (x0 + 0.15,):
        L.caixa((0.11, 0.11, 0.08), (x, y0 + 0.13, zt), 'tijolo')
        L.arbusto((x, y0 + 0.13, zt + 0.08), 0.08, 'verde')
    L.cano((cx - 0.15, y0 + 0.12, zt), (cx - 0.15, y0 + 0.12, zt + 0.3), 0.01, 'metal', lados=4)
    L.cano((cx + 0.3, y0 + 0.12, zt), (cx + 0.3, y0 + 0.12, zt + 0.3), 0.01, 'metal', lados=4)
    L.cano((cx - 0.15, y0 + 0.12, zt + 0.29), (cx + 0.3, y0 + 0.12, zt + 0.29), 0.005, 'escuro', lados=3)
    for (dx, cor) in ((-0.06, 'telhado_azul'), (0.08, 'amarelo'), (0.2, 'flor_rosa')):
        L.caixa((0.08, 0.01, 0.1), (cx + dx, y0 + 0.12, zt + 0.18), cor)

    # Muro baixo com portão, jardinzinho e árvore
    m = 0.9
    L.caixa((0.47, 0.05, 0.16), (-0.665, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.06, 0.05, 0.16), (-0.13, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.06, 0.05, 0.16), (0.61, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.28, 0.05, 0.16), (0.8, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.6, 0.02, 0.14), (0.27, -m, piso + 0.01), 'metal_escuro')                     # portão da garagem
    L.caixa((0.2, 0.02, 0.13), (-0.25, -m + 0.08, piso), 'metal_escuro', rot=(0, 0, 60))    # portãozinho aberto
    L.arvore((-0.65, -0.55, piso), 0.7, 'verde')
    L.arbusto((-0.45, -0.75, piso), 0.1, 'verde_escuro')
    L.esfera(0.025, (-0.42, -0.8, piso + 0.11), 'flor_amarela')
    L.arbusto((0.78, -0.7, piso), 0.1, 'verde')


L.principal(__file__, construir)
