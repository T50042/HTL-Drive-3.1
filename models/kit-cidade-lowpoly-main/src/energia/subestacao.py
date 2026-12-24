"""Subestação Elétrica (2×2): pátio de brita cercado por alambrado, com dois pórticos treliçados que recebem a
linha de alta tensão, barramentos e isoladores, dois transformadores grandes separados por parede corta-fogo e a
casa de comando — aqui a tensão da linha é baixada para chegar aos postes da cidade."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _infra as I  # noqa: E402

PISO = 0.08
FASES = (-0.7, 0.0, 0.7)
Z_BARRA = 1.28


def portico(y, x0=-1.5, x1=1.5, alt=1.72):
    """Pórtico: duas colunas treliçadas e a viga treliçada por cima."""
    for x in (x0, x1):
        I.trelica(x, y, PISO, alt, 0.1, 0.07, 3, 'metal_escuro', r=0.022, rd=0.01, faces='f', lados_m=3)
    zb, zt = alt - 0.16, alt
    for z in (zb, zt):
        L.cano((x0, y, z), (x1, y, z), 0.022, 'metal_escuro', lados=3)
    n = 5
    for i in range(n):
        xa = x0 + (x1 - x0) * i / n
        xb = x0 + (x1 - x0) * (i + 1) / n
        a, b = ((xa, y, zb), (xb, y, zt)) if i % 2 == 0 else ((xa, y, zt), (xb, y, zb))
        L.cano(a, b, 0.01, 'metal_escuro', lados=3)
    return zb


def transformador(x, y):
    """Transformador de potência: tanque, radiadores, buchas, conservador de óleo e faixa amarela."""
    L.caixa((0.78, 0.6, 0.06), (x, y, PISO), 'concreto')                       # base
    z = PISO + 0.06
    L.caixa((0.56, 0.42, 0.46), (x, y, z), 'metal_escuro', chanfro=0.02)
    L.caixa((0.57, 0.43, 0.06), (x, y, z + 0.3), 'amarelo')
    for s in (-1, 1):                                                            # radiadores
        L.caixa((0.06, 0.34, 0.36), (x + s * 0.31, y, z + 0.04), 'metal')
    L.cilindro(0.07, 0.4, (x - 0.12, y + 0.16, z + 0.53), 'metal', lados=6, rot=(0, 90, 0))
    topos = []
    for dx in (-0.17, 0.0, 0.17):                                                # buchas de porcelana
        L.cilindro(0.04, 0.3, (x + dx, y - 0.06, z + 0.46), 'marrom', lados=5, r_topo=0.025)
        topos.append((x + dx, y - 0.06, z + 0.76))
    return topos


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((3.76, 3.2, 0.02), (0, 0.3, 0.06), 'pedra')                          # pátio de brita
    L.caixa((4.0, 0.3, 0.02), (0, -1.85, 0.06), 'concreto')                     # calçada
    L.caixa((0.6, 0.45, 0.02), (0.75, -1.5, 0.06), 'asfalto')                   # acesso ao portão

    # Pórticos de entrada (fundos) e de saída (meio), barramentos e isoladores
    yt, yf = 1.45, 0.35
    portico(yt)
    zb = portico(yf)
    for x in FASES:
        bt = I.isolador((x, yt, zb), n=1, r=0.05, passo=0.16, cor='vidro', lados=4)
        bf = I.isolador((x, yf, zb), n=1, r=0.05, passo=0.16, cor='vidro', lados=4)
        L.cano(bt, bf, 0.02, 'metal', lados=3)                                   # barramento (tubo)
        L.cano(bt, (x, 1.98, zb + 0.15), 0.009, 'escuro', lados=3)               # linha chegando de fora
        # Chave seccionadora: pedestal de concreto com isolador de pé, no meio do barramento
        L.caixa((0.12, 0.12, 0.5), (x, 0.9, PISO), 'concreto')
        L.cilindro(0.045, 0.3, (x, 0.9, PISO + 0.5), 'vidro', lados=4, r_topo=0.03)
        L.cano((x, 0.9, PISO + 0.8), (x, 0.9, bt[2]), 0.01, 'metal', lados=3)

    # Dois transformadores e a parede corta-fogo entre eles
    t1 = transformador(-0.15, -0.55)
    t2 = transformador(1.15, -0.55)
    L.caixa((0.1, 0.8, 0.95), (0.5, -0.5, PISO), 'concreto')
    for topo in t1 + t2:                                                         # descidas até as buchas
        x = min(FASES, key=lambda f: abs(f - topo[0]))
        L.cano((x, yf, zb - 0.2), topo, 0.008, 'escuro', lados=3)

    # Casa de comando (painéis e proteção) com ar-condicionado
    cx, cy, w, d, h = -1.3, -0.6, 0.8, 0.7, 0.58
    L.caixa((w, d, h), (cx, cy, PISO), 'parede', chanfro=0.02)
    L.caixa((w + 0.06, d + 0.06, 0.06), (cx, cy, PISO), 'concreto_escuro')
    L.caixa((w + 0.08, d + 0.08, 0.06), (cx, cy, PISO + h), 'metal_escuro')
    L.caixa((w + 0.01, d + 0.01, 0.07), (cx, cy, PISO + h - 0.13), 'amarelo')
    L.placa(0.2, 0.34, (cx - 0.2, cy - d / 2, PISO + 0.36), 'escuro', 'frente')
    L.placa(0.26, 0.16, (cx + 0.17, cy - d / 2, PISO + 0.34), 'vidro', 'frente')
    L.placa(0.3, 0.16, (cx + w / 2, cy, PISO + 0.34), 'vidro', 'direita')
    L.caixa((0.2, 0.1, 0.14), (cx + 0.15, cy + d / 2 + 0.05, PISO + 0.12), 'metal')  # ar-condicionado

    # Alambrado em volta do pátio, com postes intermediários e portão
    L.cerca(-1.88, -1.28, 1.88, 1.9, alt=0.3, cor='metal')
    for x in (-0.63, 0.5, 1.0):
        L.caixa((0.04, 0.04, 0.33), (x, -1.28, 0.06), 'metal')
    L.caixa((0.04, 0.04, 0.33), (1.88, 0.3, 0.06), 'metal')
    L.caixa((0.5, 0.03, 0.04), (0.75, -1.3, 0.3), 'amarelo')                    # portão
    L.placa(0.18, 0.12, (-0.2, -1.3, 0.28), 'amarelo', 'frente', espessura=0.015)  # placa de perigo

    # Arbustos e árvores na faixa da frente
    for (x, y, r) in ((-1.6, -1.55, 0.16),):
        L.arbusto((x, y, 0.06), r, 'verde')
    L.arvore((1.8, -1.6, 0.06), 0.55, 'verde_escuro')


L.principal(__file__, construir)
