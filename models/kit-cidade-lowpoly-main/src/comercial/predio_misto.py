"""Prédio misto (1×1): prédio de cidade do interior com loja no térreo, duas portas de enrolar e marquise de
concreto com faixa de letreiro lisa, dois andares de moradia salmão com sacadas e janelas, escada lateral
até a porta do primeiro andar e caixa d'água azul sobre a platibanda."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402


def sacada(x, frente, z, larg=0.56):
    """Sacada: porta de vidro, laje em balanço, mureta e corrimão de metal."""
    L.placa(larg * 0.6, 0.36, (x, frente, z + 0.21), 'vidro_escuro', 'frente')
    L.placa(larg * 0.6 + 0.06, 0.03, (x, frente, z + 0.4), 'parede', 'frente', espessura=0.03)
    L.caixa((larg, 0.22, 0.035), (x, frente - 0.11, z), 'parede')
    L.caixa((larg, 0.025, 0.1), (x, frente - 0.21, z + 0.035), 'parede')
    for dx in (-larg / 2 + 0.012, larg / 2 - 0.012):
        L.caixa((0.025, 0.2, 0.1), (x + dx, frente - 0.11, z + 0.035), 'parede')
    L.caixa((larg, 0.02, 0.015), (x, frente - 0.21, z + 0.2), 'metal_escuro')


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'piso', chanfro=0.02)
    piso = 0.08
    L.caixa((1.9, 0.5, 0.01), (0, -0.7, piso), 'concreto')                    # calçada
    L.caixa((0.35, 0.14, 0.01), (-0.75, 0.86, piso), 'grama')                 # canteirinho dos fundos
    cx, cy, larg, prof = -0.15, 0.2, 1.3, 1.2
    frente, direita = cy - prof / 2, cx + larg / 2
    t, a = 0.62, 0.55                                                        # pé-direito térreo / andares
    z1, z2, z3 = piso + t, piso + t + a, piso + t + 2 * a
    # Volumes
    L.caixa((larg, prof, t), (cx, cy, piso), 'parede', chanfro=0.015)
    L.caixa((larg + 0.02, prof + 0.02, 0.06), (cx, cy, piso), 'escuro')       # rodapé
    L.caixa((larg, prof, 2 * a), (cx, cy, z1), 'salmao', chanfro=0.015)
    for z in (z1, z2):
        L.caixa((larg + 0.04, prof + 0.04, 0.04), (cx, cy, z - 0.02), 'parede')   # faixas das lajes
    L.caixa((larg + 0.04, prof + 0.04, 0.1), (cx, cy, z3), 'parede', chanfro=0.01)  # platibanda
    L.caixa((larg - 0.06, prof - 0.06, 0.01), (cx, cy, z3 + 0.09), 'concreto_escuro')
    # Térreo: duas portas de enrolar (uma meio aberta) e marquise com faixa de letreiro
    C.porta_enrolar(-0.47, frente, piso, 0.5, 0.42, 'metal', aberta=0.8)
    C.porta_enrolar(0.18, frente, piso, 0.42, 0.42, 'metal')
    L.caixa((larg + 0.06, 0.34, 0.04), (cx, frente - 0.17, piso + 0.5), 'concreto', chanfro=0.008)
    L.caixa((larg + 0.06, 0.03, 0.09), (cx, frente - 0.33, piso + 0.48), 'amarelo')
    L.caixa((0.5, 0.012, 0.035), (cx - 0.2, frente - 0.35, piso + 0.505), 'vermelho')
    # Mercadoria na frente da porta aberta (vasos e caixas de feira)
    for i, cor in enumerate(('vermelho', 'verde', 'amarelo')):
        C.caixote(-0.62 + i * 0.15, frente - 0.12, piso, cor, larg=0.12, prof=0.09)
    L.cilindro(0.04, 0.07, (-0.12, frente - 0.1, piso), 'laranja', lados=6)
    # Andares de cima: sacada à esquerda e janela à direita em cada andar, ar-condicionado
    for z in (z1, z2):
        sacada(-0.42, frente, z)
        L.janelas('frente', frente, z + 0.27, 0.0, 0.4, 1, 0.26, 0.22, moldura='parede')
        L.caixa((0.14, 0.08, 0.09), (0.2, frente - 0.04, z + 0.04), 'parede')
        L.janelas('direita', direita, z + 0.27, cy - 0.05, cy + 0.45, 2, 0.18, 0.22, moldura='parede')
        L.janelas('tras', cy + prof / 2, z + 0.27, cx - 0.4, cx + 0.4, 2, 0.2, 0.22, moldura='parede')
    L.janelas('direita', direita, piso + 0.36, cy + 0.1, cy + 0.4, 1, 0.2, 0.2, moldura='concreto')
    # Escada lateral até a porta do primeiro andar
    ex, y0, y1 = direita + 0.13, -0.38, 0.4
    C.escada(ex, y0, y1, piso, z1, 0.24, 'concreto', degraus=7)
    L.caixa((0.26, 0.35, 0.05), (ex, y1 + 0.17, z1 - 0.05), 'concreto')                        # patamar
    L.caixa((0.26, 0.35, z1 - piso - 0.05), (ex, y1 + 0.17, piso), 'parede')                   # base do patamar
    L.placa(0.2, 0.38, (direita, y1 + 0.2, z1 + 0.19), 'madeira_escura', 'direita')             # porta de cima
    comp = ((y1 - y0) ** 2 + (z1 - piso) ** 2) ** 0.5
    ang = math.degrees(math.atan2(z1 - piso, y1 - y0))
    ym, zm = (y0 + y1) / 2, (piso + z1) / 2
    L.caixa((0.02, comp, 0.02), (ex + 0.12, ym, zm + 0.2), 'metal_escuro', rot=(ang, 0, 0))     # corrimão
    for (yy, zz) in ((y0 + 0.05, piso), (ym, zm - 0.02), (y1 - 0.02, z1 - 0.06)):
        L.caixa((0.02, 0.02, 0.25), (ex + 0.12, yy, zz), 'metal_escuro')
    L.caixa((0.02, 0.35, 0.02), (ex + 0.12, y1 + 0.17, z1 + 0.2), 'metal_escuro')               # guarda-corpo
    L.caixa((0.02, 0.02, 0.2), (ex + 0.12, y1 + 0.33, z1), 'metal_escuro')
    L.caixa((0.02, 0.22, 0.2), (ex + 0.12, y0 - 0.14, piso), 'metal_escuro')                     # portãozinho
    # Caixa d'água de fibra azul e antena no telhado
    L.caixa((0.34, 0.34, 0.05), (cx - 0.35, cy + 0.3, z3 + 0.1), 'concreto')
    L.cilindro(0.15, 0.16, (cx - 0.35, cy + 0.3, z3 + 0.15), 'cano', lados=10, r_topo=0.13)
    L.cilindro(0.11, 0.02, (cx - 0.35, cy + 0.3, z3 + 0.31), 'cano', lados=10)
    L.cano((cx + 0.35, cy + 0.2, z3 + 0.1), (cx + 0.35, cy + 0.2, z3 + 0.4), 0.01, 'metal_escuro', lados=4)
    L.caixa((0.18, 0.015, 0.015), (cx + 0.35, cy + 0.2, z3 + 0.36), 'metal_escuro')
    # Fundos: arbusto e um poste na calçada
    L.arbusto((-0.75, 0.86, piso), 0.09, 'verde')
    L.arvore((-0.8, -0.8, piso), 0.5, 'verde_escuro')
    # Fundos do térreo: porta e janela do depósito
    L.placa(0.2, 0.38, (cx + 0.3, cy + prof / 2, piso + 0.19), 'madeira_escura', 'tras')
    L.janelas('tras', cy + prof / 2, piso + 0.38, cx - 0.5, cx - 0.1, 1, 0.24, 0.16, moldura='concreto')


L.principal(__file__, construir)
