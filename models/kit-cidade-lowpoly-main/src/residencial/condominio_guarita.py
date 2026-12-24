"""Condomínio com guarita (2×2): torre residencial branca de dez andares recuada no lote, com varandas de
vidro, painel ripado de madeira e térreo de pilotis; guarita envidraçada com cancela na entrada, piscina com
deque, espreguiçadeiras e guarda-sol, palmeiras e canteiros, estacionamento com vagas e carros, muro com grade."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _residencial as R  # noqa: E402


def construir():
    L.caixa((3.9, 3.9, 0.08), (0, 0, 0), 'grama', chanfro=0.03)
    piso = 0.08

    # Pisos: acesso de carros, estacionamento, calçadas internas e deque
    R.chao(0.94, 1.56, -1.85, -0.8, piso + 0.004, 'concreto')                    # entrada de carros
    R.chao(0.62, 1.88, -0.8, 0.8, piso + 0.004, 'asfalto')                        # estacionamento
    for i in range(4):
        x = 0.66 + i * 0.4
        R.chao(x - 0.01, x + 0.01, -0.6, -0.1, piso + 0.008, 'parede')
        R.chao(x - 0.01, x + 0.01, 0.2, 0.7, piso + 0.008, 'parede')
    R.chao(-0.09, 0.19, -1.85, -0.2, piso + 0.004, 'piso')                       # caminho de pedestres
    L.caixa((1.6, 1.1, 0.02), (-1.0, -0.55, piso), 'madeira')                     # deque da piscina

    # Torre recuada: pilotis, dez andares, varandas de vidro
    cx, cy, larg, prof = -0.35, 1.05, 1.5, 1.0
    frente, direita = cy - prof / 2, cx + larg / 2
    zt = piso + 0.38
    L.caixa((larg - 0.25, prof - 0.25, 0.38), (cx, cy, piso), 'vidro_escuro')     # hall envidraçado
    for x in (cx - larg / 2 + 0.08, cx + larg / 2 - 0.08):
        for y in (frente + 0.08, cy + prof / 2 - 0.08):
            L.caixa((0.08, 0.08, 0.38), (x, y, piso), 'concreto')
    L.caixa((0.7, 0.5, 0.04), (cx, frente - 0.12, piso + 0.36), 'concreto_escuro')   # marquise do hall
    n, andar = 10, 0.27
    L.caixa((larg, prof, n * andar), (cx, cy, zt), 'parede')
    L.caixa((larg - 0.2, 0.04, n * andar - 0.06), (cx, frente - 0.01, zt + 0.03), 'vidro_escuro')
    for i in range(n):
        z = zt + i * andar
        L.caixa((larg + 0.04, 0.2, 0.03), (cx, frente - 0.09, z), 'parede')                    # laje da varanda
        R.painel_frente(cx - larg / 2 - 0.02, cx + larg / 2 + 0.02, frente - 0.19, z + 0.03, z + 0.12, 'vidro')
    # Lateral: painel ripado de madeira e faixas de janela
    L.caixa((0.03, 0.3, n * andar - 0.1), (direita + 0.01, cy - 0.25, zt + 0.05), 'madeira')
    for k in range(4):
        L.caixa((0.035, 0.012, n * andar - 0.1), (direita + 0.015, cy - 0.38 + k * 0.085, zt + 0.05), 'madeira_escura')
    L.caixa((0.04, 0.32, n * andar - 0.1), (direita + 0.01, cy + 0.2, zt + 0.05), 'vidro_escuro')
    L.caixa((0.04, 0.32, n * andar - 0.1), (cx - larg / 2 - 0.01, cy, zt + 0.05), 'vidro_escuro')
    for x in (cx - 0.4, cx + 0.4):
        L.caixa((0.3, 0.04, n * andar - 0.1), (x, cy + prof / 2 + 0.01, zt + 0.05), 'vidro_escuro')
    # Cobertura: platibanda, casa de máquinas e caixa d'água
    topo = zt + n * andar
    L.caixa((larg + 0.06, prof + 0.06, 0.08), (cx, cy, topo), 'concreto_escuro')
    L.caixa((0.6, 0.45, 0.28), (cx - 0.2, cy + 0.1, topo + 0.08), 'parede')
    L.caixa((0.64, 0.49, 0.04), (cx - 0.2, cy + 0.1, topo + 0.36), 'concreto_escuro')
    L.caixa((0.3, 0.3, 0.12), (cx + 0.4, cy + 0.1, topo + 0.08), 'metal')

    # Lazer: piscina, espreguiçadeiras, guarda-sol, palmeiras
    L.tanque(1.05, 0.55, 0.06, (-1.05, -0.45, piso + 0.02), cor_agua='agua', cor='parede', parede=0.05, nivel=0.02)
    for x in (-1.45, -1.2, -0.95):
        L.caixa((0.12, 0.26, 0.03), (x, -0.95, piso + 0.02), 'parede', rot=(8, 0, 0))
    L.cano((-0.55, -0.95, piso + 0.02), (-0.55, -0.95, piso + 0.36), 0.01, 'metal', lados=4)
    L.cone(0.2, 0.08, (-0.55, -0.95, piso + 0.32), 'laranja', lados=8)
    for (x, y) in ((-1.55, -1.35), (-0.25, -0.2)):
        R.palmeira((x, y, piso), 0.85)
    # Salão de festas (pergolado) ao lado da piscina
    R.chao(-1.8, -1.3, 0.25, 0.65, piso + 0.004, 'piso')
    for x in (-1.75, -1.35):
        for y in (0.3, 0.6):
            L.caixa((0.04, 0.04, 0.36), (x, y, piso), 'madeira_escura')
    for k in range(3):
        L.caixa((0.5, 0.03, 0.03), (-1.55, 0.3 + k * 0.15, piso + 0.36), 'madeira')
    L.caixa((0.3, 0.16, 0.12), (-1.55, 0.45, piso), 'madeira')                   # mesa

    # Guarita com vidro escuro, cobertura e cancela
    gx, gy = 0.55, -1.5
    L.caixa((0.42, 0.38, 0.34), (gx, gy, piso), 'parede')
    L.caixa((0.43, 0.39, 0.13), (gx, gy, piso + 0.17), 'vidro_escuro')
    L.caixa((0.58, 0.54, 0.04), (gx, gy, piso + 0.34), 'concreto_escuro')
    L.placa(0.12, 0.25, (gx - 0.1, gy - 0.19, piso + 0.125), 'metal_escuro', 'frente')
    L.caixa((0.06, 0.06, 0.16), (gx + 0.32, -1.62, piso), 'amarelo')
    for k, cor in enumerate(('amarelo', 'vermelho', 'amarelo', 'vermelho')):
        L.caixa((0.13, 0.025, 0.025), (gx + 0.42 + k * 0.13, -1.62, piso + 0.13), cor)

    # Estacionamento: carros nas vagas
    R.carro((0.86, -0.38, piso + 0.012), 'telhado_azul', rot=0, comp=0.58, larg=0.3)
    R.carro((1.66, -0.38, piso + 0.012), 'parede', rot=0, comp=0.58, larg=0.3)

    # Muro com grade na frente, muros baixos nos lados e no fundo
    yf = -1.88
    for (x0, x1) in ((-1.9, -0.12), (0.22, 0.92), (1.6, 1.9)):
        L.caixa((x1 - x0, 0.08, 0.12), ((x0 + x1) / 2, yf, piso), 'parede')
        L.caixa((x1 - x0, 0.02, 0.02), ((x0 + x1) / 2, yf, piso + 0.3), 'metal_escuro')
        k = max(1, round((x1 - x0) / 0.6))
        for i in range(k + 1):
            L.caixa((0.02, 0.02, 0.2), (x0 + (x1 - x0) * i / k, yf, piso + 0.12), 'metal_escuro')
    L.caixa((0.04, 3.7, 0.18), (-1.9, 0.0, piso), 'parede')
    L.caixa((0.04, 3.7, 0.18), (1.9, 0.0, piso), 'parede')
    L.caixa((3.84, 0.04, 0.18), (0.0, 1.9, piso), 'parede')
    # Canteiros e arbustos
    for (x, y, cor) in ((-0.3, -1.6, 'verde'), (1.72, -1.6, 'verde'), (0.7, 1.6, 'verde'), (1.2, 1.25, 'verde')):
        L.arbusto((x, y, piso), 0.14, cor)
    L.arvore((1.65, 1.6, piso), 0.9, 'verde')


L.principal(__file__, construir)
