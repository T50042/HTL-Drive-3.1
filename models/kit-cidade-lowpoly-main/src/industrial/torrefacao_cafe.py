"""Torrefação de Café (2×2): terreiro de cimento com café espalhado (cereja vermelho, leiras marrons e café seco),
secador rotativo com fornalha de tijolo, tulha de madeira sobre base de tijolo, prédio da torrefação com chaminé
de metal, sacas empilhadas e pés de café no fundo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((1.4, 3.9, 0.01), (1.15, -0.0, piso), 'terra')                       # caminho de terra

    # Terreiro de secagem com mureta baixa e o café em três estágios
    tx, ty, tw, td = -0.85, -0.95, 2.1, 1.8
    L.caixa((tw, td, 0.04), (tx, ty, piso), 'concreto', chanfro=0.01)
    z = piso + 0.04
    L.caixa((0.6, td - 0.2, 0.012), (tx - 0.65, ty, z), 'telhado_vermelho')       # café cereja recém-colhido
    for i in range(5):
        L.caixa((0.08, td - 0.3, 0.014), (tx - 0.88 + i * 0.12, ty, z), 'vermelho')
    for i in range(4):                                                             # leiras de café em seca
        L.prisma([(-0.07, 0), (0.07, 0), (0, 0.07)], 0.62, (tx + 0.05, ty - 0.6 + i * 0.4, z), 'marrom', eixo='X')
    L.caixa((0.62, td - 0.2, 0.01), (tx + 0.05, ty, z), 'madeira')
    L.caixa((0.55, td - 0.2, 0.02), (tx + 0.7, ty, z), 'madeira_escura')          # café seco (coco)
    # Rodo de puxar café
    L.cano((tx + 0.35, ty - 0.55, z + 0.02), (tx + 0.6, ty - 0.2, z + 0.2), 0.012, 'madeira', lados=4)
    L.caixa((0.22, 0.03, 0.04), (tx + 0.35, ty - 0.55, z), 'madeira_escura', rot=(0, 0, -35))

    # Secador rotativo: tambor deitado em cavaletes, fornalha de tijolo com chaminé, moega
    sx, sy = 1.15, -0.85
    L.cilindro(0.24, 1.0, (sx - 0.55, sy, piso + 0.36), 'metal', lados=10, rot=(0, 90, 0))
    for dx in (-0.35, 0.25):                                                       # cintas do tambor
        L.cilindro(0.26, 0.05, (sx + dx, sy, piso + 0.36), 'metal_escuro', lados=10, rot=(0, 90, 0))
    for dx in (-0.4, 0.3):
        L.caixa((0.08, 0.36, 0.14), (sx + dx, sy, piso), 'metal_escuro')
    L.caixa((0.3, 0.42, 0.55), (sx + 0.6, sy, piso), 'telhado_vermelho', chanfro=0.01)     # fornalha
    L.caixa((0.12, 0.02, 0.1), (sx + 0.6, sy - 0.22, piso + 0.06), 'escuro')
    L.cilindro(0.06, 0.55, (sx + 0.62, sy + 0.1, piso + 0.55), 'metal_escuro', lados=6)
    L.cilindro(0.16, 0.18, (sx - 0.65, sy, piso + 0.55), 'metal', lados=4, r_topo=0.26, rot=(0, 0, 45))   # moega
    for dx in (-0.12, 0.12):
        L.caixa((0.03, 0.03, 0.55), (sx - 0.65 + dx, sy - 0.12, piso), 'metal_escuro')

    # Tulha: caixa de madeira sobre base de tijolo, com telhado de zinco
    ux, uy, uw, ud = -1.25, 1.0, 1.0, 0.8
    L.caixa((uw, ud, 0.25), (ux, uy, piso), 'telhado_vermelho', chanfro=0.01)
    L.caixa((uw - 0.06, ud - 0.06, 0.5), (ux, uy, piso + 0.25), 'madeira', chanfro=0.01)
    I.faixas('frente', uy - ud / 2 + 0.03, piso + 0.25, 0.5, ux - uw / 2 + 0.08, ux + uw / 2 - 0.08, 5,
             cor='madeira_escura', larg=0.02, esp=0.01)
    I.faixas('direita', ux + uw / 2 - 0.03, piso + 0.25, 0.5, uy - ud / 2 + 0.08, uy + ud / 2 - 0.08, 4,
             cor='madeira_escura', larg=0.02, esp=0.01)
    L.telhado(uw - 0.06, ud - 0.06, 0.3, (ux, uy, piso + 0.75), 'metal', beiral=0.1, eixo='X')
    L.placa(0.18, 0.2, (ux + 0.2, uy - ud / 2 + 0.03, piso + 0.55), 'madeira_escura', 'frente')

    # Torrefação: prédio caiado de telhado colonial, janelas verdes, chaminé do torrador
    bx, by, bw, bd, bh = 0.75, 1.05, 1.3, 1.0, 0.62
    L.caixa((bw, bd, bh), (bx, by, piso), 'parede', chanfro=0.02)
    L.caixa((bw + 0.02, bd + 0.02, 0.08), (bx, by, piso), 'creme')
    L.telhado4(bw, bd, 0.38, (bx, by, piso + bh), 'telhado_vermelho', beiral=0.1)
    frente = by - bd / 2
    L.janelas('frente', frente, piso + 0.38, bx - 0.55, bx + 0.05, 2, 0.16, 0.22, cor='telhado_verde', moldura='creme')
    L.janelas('direita', bx + bw / 2, piso + 0.38, by - 0.3, by + 0.3, 2, 0.16, 0.22, cor='telhado_verde',
              moldura='creme')
    L.placa(0.26, 0.4, (bx + 0.35, frente, piso + 0.2), 'madeira_escura', 'frente')
    L.cilindro(0.06, 0.75, (bx + 0.3, by + 0.25, piso + bh), 'metal', lados=6)
    L.cilindro(0.1, 0.06, (bx + 0.3, by + 0.25, piso + bh + 0.75), 'metal_escuro', lados=6, r_topo=0.04)
    # Sacas de café na porta
    z = I.palete(bx + 0.35, frente - 0.3, piso)
    I.sacas(bx + 0.35, frente - 0.3, z, n_x=2, n_y=1, camadas=3, cor='creme')
    z = I.palete(bx - 0.25, frente - 0.3, piso)
    I.sacas(bx - 0.25, frente - 0.3, z, n_x=2, n_y=1, camadas=2, cor='creme')

    # Pés de café no fundo e árvore de sombra
    for i in range(5):
        L.esfera(0.13, (-1.75 + i * 0.32, 1.78, piso + 0.15), 'verde_escuro', escala=(1, 1, 1.2))
    L.arvore((-1.72, 0.25, piso), 0.7, 'verde')


L.principal(__file__, construir)
