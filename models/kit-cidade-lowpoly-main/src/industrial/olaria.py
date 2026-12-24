"""Olaria (2×2): cerâmica de tijolos com forno abobadado de tijolo cintado, chaminé quadrada alta, telheiro de secagem
com tijolos crus, pilhas de tijolo queimado no pátio de terra, monte de argila, lenha e carrinho de mão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((3.8, 3.0, 0.01), (0.0, -0.4, piso), 'terra')                         # pátio de terra batida
    p = piso + 0.01

    # Forno abobadado (caieira): base cilíndrica, cúpula, cintas, bocas de fogo
    fx, fy, fr = -0.95, 0.55, 0.62
    L.cilindro(fr, 0.32, (fx, fy, p), 'telhado_vermelho', lados=12, chanfro=0.01)
    L.cupula(fr, (fx, fy, p + 0.32), 'telhado_vermelho', lados=12, aneis=3)
    L.anel(fr + 0.02, fr - 0.02, 0.04, (fx, fy, p + 0.3), 'escuro', lados=12)
    L.cilindro(0.1, 0.05, (fx, fy, p + 0.32 + fr - 0.02), 'concreto_escuro', lados=6)   # respiro do topo
    L.caixa((0.3, 0.12, 0.34), (fx, fy - fr + 0.04, p), 'telhado_vermelho')            # portal da carga
    L.caixa((0.2, 0.02, 0.26), (fx, fy - fr - 0.02, p), 'escuro')
    for sx in (-1, 1):                                                               # bocas de fogo
        L.caixa((0.12, 0.02, 0.1), (fx + sx * 0.38, fy - fr * 0.78 - 0.02, p + 0.02), 'escuro', rot=(0, 0, sx * 38))
    # Duto e chaminé quadrada de tijolo
    cx, cy = -0.2, 1.35
    L.caixa((0.7, 0.18, 0.16), (-0.55, 1.05, p), 'telhado_vermelho', rot=(0, 0, 40))
    L.cilindro(0.2, 2.1, (cx, cy, p), 'telhado_vermelho', lados=4, r_topo=0.13, rot=(0, 0, 45))
    L.cilindro(0.2, 0.18, (cx, cy, p), 'concreto_escuro', lados=4, rot=(0, 0, 45))
    for z, r in ((1.55, 0.155), (2.0, 0.14)):
        L.cilindro(r, 0.06, (cx, cy, p + z), 'escuro', lados=4, rot=(0, 0, 45))
    # Lenha junto ao forno
    L.caixa((0.5, 0.22, 0.14), (-1.55, -0.25, p), 'madeira_escura')
    for i in range(3):
        L.cilindro(0.04, 0.5, (-1.8, -0.32 + i * 0.07, p + 0.17), 'madeira', lados=5, rot=(0, 90, 0))

    # Telheiro de secagem: pilares de madeira, telhado de duas águas, prateleiras de tijolo cru
    tx, ty, tw, td = 1.05, 0.75, 1.3, 2.1
    for sx in (-1, 1):
        for k in range(3):
            L.caixa((0.06, 0.06, 0.55), (tx + sx * (tw / 2 - 0.05), ty - td / 2 + 0.08 + k * (td - 0.16) / 2, p),
                    'madeira_escura')
    L.telhado(tw, td, 0.35, (tx, ty, p + 0.55), 'telhado_vermelho', beiral=0.08, eixo='Y')
    for sx in (-1, 1):
        for k in range(3):
            y = ty - td / 2 + 0.35 + k * 0.7
            L.caixa((0.42, 0.5, 0.03), (tx + sx * 0.28, y, p), 'madeira')
            I.tijolos(tx + sx * 0.28, y, p + 0.03, 0.4, 0.44, 0.2, cor='cavaco', vaos=2)

    # Pilhas de tijolo queimado prontas para entrega
    for (x, y) in ((-0.15, -0.55), (0.35, -0.55), (-0.15, -1.05), (0.35, -1.05)):
        z = I.palete(x, y, p, larg=0.38, prof=0.38)
        I.tijolos(x, y, z, 0.36, 0.36, 0.24, cor='telhado_vermelho', vaos=1)
    L.caixa((0.36, 0.36, 0.12), (0.85, -1.05, p), 'telhado_vermelho', rot=(0, 0, 12))   # pilha baixa
    # Monte de argila e eira de tijolos crus secando ao sol
    for (mx, my, mr, mh) in ((-1.25, -1.2, 0.5, 0.26), (-0.72, -1.5, 0.3, 0.16)):
        L.cilindro(mr, mh, (mx, my, p), 'madeira', lados=7, r_topo=mr * 0.45, rot=(0, 0, 20))
        L.cupula(mr * 0.45, (mx, my, p + mh), 'madeira', lados=7, aneis=2)
    for k in range(3):
        L.caixa((0.6, 0.12, 0.05), (1.2, -0.25 - k * 0.2, p), 'cavaco')
    # Carrinho de mão com argila
    c = I.Local(-0.6, -0.4, p, 25)
    c.caixa((0.14, 0.2, 0.07), (0, 0, 0.06), 'telhado_azul')
    c.caixa((0.12, 0.17, 0.02), (0, 0, 0.12), 'madeira')
    c.roda(0.015, -0.13, r=0.04, larg=0.03)
    c.caixa((0.1, 0.12, 0.012), (0, 0.15, 0.08), 'metal_escuro')
    # Eucaliptos no fundo
    L.arvore((-1.62, 1.62, piso), 0.9, 'verde_escuro', tipo='pinheiro')
    L.arvore((1.75, -1.75, piso), 0.75, 'verde')


L.principal(__file__, construir)
