"""Galpão de Chapa (1×1): galpão econômico de chapa metálica ondulada com telhado de uma água remendado,
portão de correr verde meio aberto, faixa de ventilação na lateral, caixa-d'água e pátio de terra com tambores."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((2.0, 2.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((1.9, 1.05, 0.01), (0, -0.45, piso), 'terra')                       # pátio de terra batida
    L.caixa((0.5, 0.5, 0.01), (0.65, 0.5, piso), 'terra')

    # Corpo de chapa com telhado de uma água (mais alto no fundo)
    gx, gy, w, d, h, sobe = -0.2, 0.32, 1.3, 1.05, 0.5, 0.24
    L.caixa((w, d, h), (gx, gy, piso), 'metal', chanfro=0.01)
    L.prisma([(-d / 2, 0), (d / 2, 0), (d / 2, sobe)], w, (gx, gy, piso + h), 'metal', eixo='X')   # empena
    frente, lado = gy - d / 2, gx + w / 2
    I.faixas('frente', frente, piso, h, gx - w / 2 + 0.05, gx + w / 2 - 0.05, 13)
    I.faixas('direita', lado, piso, h, gy - d / 2 + 0.05, gy + d / 2 - 0.05, 9)
    I.faixas('esquerda', gx - w / 2, piso, h, gy - d / 2 + 0.05, gy + d / 2 - 0.05, 5)
    I.faixas('tras', gy + d / 2, piso, h + sobe, gx - w / 2 + 0.05, gx + w / 2 - 0.05, 9)
    for i in range(5):                                                             # frisos na empena lateral
        y = gy - d / 2 + (i + 0.5) * d / 5
        hz = sobe * (y - (gy - d / 2)) / d
        L.caixa((0.012, 0.025, hz), (lado + 0.006, y, piso + h), 'metal_escuro')
    # Telhado de uma água com beiral, nervuras e remendo enferrujado
    ang = math.degrees(math.atan2(sobe, d))
    comp = math.hypot(d, sobe) + 0.22
    L.caixa((w + 0.16, comp, 0.035), (gx, gy, piso + h + sobe / 2 - 0.01), 'metal_escuro', rot=(ang, 0, 0))
    for i in range(6):
        L.caixa((0.03, comp, 0.02), (gx - w / 2 + 0.05 + i * (w - 0.1) / 5, gy, piso + h + sobe / 2 + 0.02),
                'metal', rot=(ang, 0, 0))
    L.caixa((0.32, 0.36, 0.01), (gx + 0.3, gy + 0.12, piso + h + sobe / 2 + 0.065), 'marrom', rot=(ang, 0, 0))
    # Faixa de ventilação aberta no alto da lateral
    L.placa(d - 0.16, 0.07, (lado, gy, piso + h - 0.1), 'escuro', 'direita', espessura=0.025)

    # Portão de correr: vão escuro, trilho em cima e folha verde deslizada para a direita
    vao = 0.62
    L.placa(vao, 0.42, (gx - 0.12, frente, piso + 0.21), 'escuro', 'frente', espessura=0.03)
    L.caixa((1.1, 0.02, 0.02), (gx + 0.05, frente - 0.025, piso + 0.43), 'metal')       # trilho
    fx = gx + 0.3
    L.caixa((0.5, 0.03, 0.41), (fx, frente - 0.05, piso + 0.01), 'telhado_verde', chanfro=0.005)
    for i in range(4):
        L.caixa((0.02, 0.01, 0.4), (fx - 0.19 + i * 0.125, frente - 0.07, piso + 0.015), 'verde_escuro')
    L.caixa((0.08, 0.01, 0.02), (fx - 0.2, frente - 0.08, piso + 0.2), 'escuro')               # puxador
    L.caixa((0.04, 0.04, 0.04), (gx - 0.47, frente - 0.04, piso), 'concreto_escuro')           # batente

    # Caixa-d'água na torre de madeira (lado esquerdo do fundo)
    tx, ty = -0.75, 0.75
    for (dx, dy) in ((-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)):
        L.caixa((0.035, 0.035, 0.75), (tx + dx, ty + dy, piso), 'madeira_escura')
    L.caixa((0.28, 0.28, 0.03), (tx, ty, piso + 0.75), 'madeira')
    L.cilindro(0.15, 0.18, (tx, ty, piso + 0.78), 'telhado_azul', lados=8, r_topo=0.13)
    L.cilindro(0.135, 0.03, (tx, ty, piso + 0.96), 'cano', lados=8)

    # Pátio: tambores, palete com sacos, carrinho de mão e entulho de chapa
    for (bx, by, cor) in ((0.62, -0.15, 'telhado_azul'), (0.78, -0.08, 'vermelho'), (0.7, 0.05, 'telhado_azul')):
        L.cilindro(0.07, 0.2, (bx, by, piso), cor, lados=8)
        L.cilindro(0.072, 0.015, (bx, by, piso + 0.13), 'escuro', lados=8)
    z = I.palete(0.5, -0.6, piso, ang=10)
    I.sacas(0.5, -0.6, z, n_x=2, n_y=1, camadas=2, cor='lona_cinza', ang=10)
    for i in range(3):                                                             # chapas velhas encostadas
        L.caixa((0.42, 0.02, 0.3), (-0.55 + i * 0.03, -0.72 + i * 0.03, piso), 'lona_cinza', rot=(-12, 0, 0))
    c = I.Local(0.05, -0.75, piso, -30)                                            # carrinho de mão
    c.caixa((0.14, 0.2, 0.07), (0, 0, 0.06), 'laranja')
    c.roda(0.015, -0.13, r=0.04, larg=0.03)
    c.caixa((0.1, 0.12, 0.012), (0, 0.15, 0.08), 'metal_escuro')
    L.arvore((0.75, 0.78, piso), 0.75, 'verde')
    L.arbusto((-0.88, -0.25, piso), 0.12, 'verde_escuro')


L.principal(__file__, construir)
