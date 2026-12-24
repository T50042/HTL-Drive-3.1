"""Torre de Celular (1×1): torre treliçada listrada de vermelho e branco com antenas painel no topo, duas
antenas parabólicas de micro-ondas e luz vermelha de balizamento para os aviões; embaixo, o contêiner dos
equipamentos ligado à torre pela esteira de cabos, tudo cercado por alambrado sobre brita."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _infra as I  # noqa: E402

PISO = 0.08


def construir():
    L.caixa((2.0, 2.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((1.8, 1.8, 0.02), (0, 0.02, 0.06), 'pedra')                         # brita
    L.caixa((0.4, 0.14, 0.02), (-0.45, -0.92, 0.06), 'concreto')                 # entrada

    # Torre: base de concreto e treliça listrada (pintura de sinalização aérea)
    tx, ty, alt = 0.38, 0.35, 3.0
    L.caixa((0.56, 0.56, 0.06), (tx, ty, PISO), 'concreto')
    I.trelica(tx, ty, PISO + 0.06, alt, 0.22, 0.09, 6, cores=['vermelho', 'parede'], r=0.022, rd=0.01,
              lados_m=3)
    # Plataforma no topo e mastro com a luz de balizamento
    L.caixa((0.5, 0.5, 0.03), (tx, ty, alt - 0.25), 'metal_escuro')
    L.cano((tx, ty, alt), (tx, ty, alt + 0.22), 0.015, 'metal_escuro', lados=4)
    L.esfera(0.045, (tx, ty, alt + 0.25), 'vermelho', sub=1)
    L.esfera(0.035, (tx + 0.15, ty - 0.15, 1.6), 'vermelho', sub=1)              # luz do meio
    # Três antenas painel (setores), viradas para frente, direita e trás-esquerda
    import math
    for ang in (-90, 30, 150):
        a = math.radians(ang)
        px, py = tx + 0.27 * math.cos(a), ty + 0.27 * math.sin(a)
        L.caixa((0.12, 0.045, 0.42), (px, py, alt - 0.42), 'parede', rot=(0, 0, ang + 90), chanfro=0.01)
        L.cano((tx + 0.12 * math.cos(a), ty + 0.12 * math.sin(a), alt - 0.25), (px, py, alt - 0.25),
               0.012, 'metal_escuro', lados=3)
    # Parabólicas de micro-ondas (ligação com outras torres)
    L.cilindro(0.06, 0.07, (tx, ty - 0.14, 2.05), 'parede', lados=8, r_topo=0.15, rot=(90, 0, 0))
    L.cilindro(0.05, 0.06, (tx + 0.15, ty, 1.75), 'parede', lados=8, r_topo=0.12, rot=(0, 90, 0))

    # Contêiner de equipamentos (abrigo) com ar-condicionado e esteira de cabos até a torre
    cx, cy, w, d, h = -0.42, -0.12, 0.62, 0.9, 0.5
    L.caixa((w + 0.08, d + 0.08, 0.05), (cx, cy, PISO), 'concreto_escuro')
    L.caixa((w, d, h), (cx, cy, PISO + 0.05), 'parede', chanfro=0.02)
    L.caixa((w + 0.04, d + 0.04, 0.04), (cx, cy, PISO + 0.05 + h), 'concreto')
    L.caixa((w + 0.01, d + 0.01, 0.05), (cx, cy, PISO + 0.3), 'vermelho')
    L.placa(0.22, 0.36, (cx, cy - d / 2, PISO + 0.43), 'metal_escuro', 'frente')    # porta
    L.caixa((0.08, 0.24, 0.2), (cx + w / 2 + 0.04, cy - 0.15, PISO + 0.12), 'metal')  # ar-condicionado
    L.placa(0.06, 0.18, (cx + w / 2 + 0.08, cy - 0.15, PISO + 0.22), 'metal_escuro', 'direita', espessura=0.01)
    ez = PISO + 0.62
    x0, x1 = cx + w / 2, tx - 0.2
    L.caixa((x1 - x0, 0.09, 0.025), ((x0 + x1) / 2, ty - 0.12, ez - 0.1), 'metal_escuro')  # esteira de cabos
    L.cano(((x0 + x1) / 2, ty - 0.12, PISO), ((x0 + x1) / 2, ty - 0.12, ez - 0.1), 0.012, 'metal_escuro', lados=4)

    # Alambrado com portão na frente
    L.cerca(-0.92, -0.92, 0.92, 0.92, alt=0.32, cor='metal')
    for x in (-0.66, -0.24, 0.3):
        L.caixa((0.04, 0.04, 0.35), (x, -0.92, 0.06), 'metal')
    L.caixa((0.04, 0.04, 0.35), (0.92, 0.0, 0.06), 'metal')
    L.caixa((0.4, 0.025, 0.04), (-0.45, -0.93, 0.36), 'amarelo')                   # portão
    L.arbusto((0.65, -0.65, 0.08), 0.12, 'verde')


L.principal(__file__, construir)
