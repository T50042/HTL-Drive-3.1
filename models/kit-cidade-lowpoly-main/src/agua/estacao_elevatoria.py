"""Estação Elevatória de Esgoto (1×1): o esgoto marrom chega pelo canal com grade (que segura o lixo grosso),
cai no poço de concreto com tampa e talha amarela para tirar as bombas submersas, e o cano de recalque marrom
sobe o barranco até a caixa lá no alto, de onde o esgoto segue descendo até a ETE; casinha do quadro elétrico
de telhado verde e gradil em volta. Ela existe onde o esgoto não consegue descer sozinho até a estação de
tratamento (a bomba de água, de telhado azul, empurra água limpa para as casas)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

PISO = 0.08


def construir():
    L.caixa((2.0, 2.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((1.5, 1.35, 0.02), (-0.2, -0.27, 0.06), 'concreto')

    # 1) Chegada: canal aberto vindo da esquerda, com grade de barras e o cesto do lixo retirado
    L.tanque(0.7, 0.3, 0.14, (-0.62, -0.62, PISO), 'chorume', 'concreto_escuro', parede=0.05, nivel=0.05)
    for i in range(5):
        L.caixa((0.02, 0.2, 0.14), (-0.42 + i * 0.03, -0.62, PISO + 0.03), 'metal_escuro', rot=(0, 20, 0))
    L.caixa((0.18, 0.16, 0.1), (-0.72, -0.95 + 0.17, PISO), 'metal_escuro')    # cesto
    for (dx, cor) in ((-0.03, 'vermelho'), (0.04, 'amarelo')):
        L.caixa((0.06, 0.06, 0.04), (-0.72 + dx, -0.78, PISO + 0.1), cor)

    # 2) Poço úmido: anel de concreto, metade com tampa, guias das bombas e talha amarela
    wx, wy, r = -0.3, 0.05, 0.36
    L.tanque_redondo(r, 0.2, (wx, wy, PISO), 'chorume', 'concreto', lados=10, borda=0.07, nivel=0.06)
    L.caixa((0.3, 0.56, 0.03), (wx + 0.14, wy, PISO + 0.17), 'metal_escuro')    # tampa
    L.cano((-0.3, -0.25, PISO + 0.2), (-0.27, -0.15, PISO + 0.2), 0.05, 'chorume', lados=6)  # tubo do canal
    for s in (-1, 1):                                                           # talha (pórtico de içamento)
        L.cano((wx - 0.26, wy + s * 0.3, PISO), (wx - 0.08, wy + s * 0.3, PISO + 0.62), 0.025, 'amarelo', lados=4)
        L.cano((wx + 0.1, wy + s * 0.3, PISO), (wx - 0.08, wy + s * 0.3, PISO + 0.62), 0.025, 'amarelo', lados=4)
    L.cano((wx - 0.08, wy - 0.32, PISO + 0.62), (wx - 0.08, wy + 0.32, PISO + 0.62), 0.03, 'amarelo', lados=4)
    L.caixa((0.08, 0.08, 0.07), (wx - 0.08, wy, PISO + 0.52), 'metal_escuro')
    L.cano((wx - 0.08, wy, PISO + 0.52), (wx - 0.08, wy, PISO + 0.24), 0.008, 'escuro', lados=3)

    # 3) Recalque: cano marrom sai do poço, passa pelo registro e sobe o barranco até a caixa no alto
    m = 'marrom'
    L.cano((wx + 0.15, wy + 0.1, PISO + 0.17), (wx + 0.15, wy + 0.1, PISO + 0.4), 0.05, m)
    L.cano((wx + 0.15, wy + 0.1, PISO + 0.4), (0.25, wy + 0.1, PISO + 0.4), 0.05, m)
    L.cilindro(0.09, 0.05, (0.05, wy + 0.1, PISO + 0.4), 'vermelho', lados=6, rot=(0, 90, 0))  # registro
    L.cano((0.25, wy + 0.1, PISO + 0.4), (0.5, 0.5, PISO + 0.7), 0.05, m)
    # Barranco gramado nos fundos à direita com a caixa de chegada (o esgoto segue por gravidade)
    L.caixa((0.68, 0.68, 0.38), (0.55, 0.55, 0.06), 'terra', chanfro=0.04)
    L.caixa((0.64, 0.64, 0.04), (0.55, 0.55, 0.44), 'grama')
    L.caixa((0.32, 0.32, 0.26), (0.62, 0.62, 0.48), 'concreto', chanfro=0.015)
    L.caixa((0.34, 0.34, 0.03), (0.62, 0.62, 0.74), 'metal_escuro')
    L.arbusto((0.36, 0.82, 0.48), 0.1, 'verde')

    # 4) Casinha do quadro elétrico (telhado verde, como a ETE), com porta, veneziana e painel externo
    cx, cy, w, d, h = 0.45, -0.5, 0.62, 0.55, 0.48
    L.caixa((w, d, h), (cx, cy, PISO), 'creme', chanfro=0.02)
    L.caixa((w + 0.05, d + 0.05, 0.05), (cx, cy, PISO), 'concreto_escuro')
    L.telhado(w, d, 0.18, (cx, cy, PISO + h), 'telhado_verde', beiral=0.06, eixo='X')
    L.placa(0.18, 0.3, (cx - 0.12, cy - d / 2, PISO + 0.32), 'madeira_escura', 'frente')
    L.placa(0.16, 0.12, (cx + 0.15, cy - d / 2, PISO + 0.34), 'vidro', 'frente')
    L.placa(0.2, 0.12, (cx + w / 2, cy, PISO + 0.34), 'metal_escuro', 'direita')      # veneziana
    L.caixa((0.16, 0.06, 0.22), (cx - 0.36 - 0.05, cy - 0.1, PISO + 0.12), 'metal')  # painel externo
    L.placa(0.12, 0.03, (cx - 0.41, cy - 0.13, PISO + 0.3), 'amarelo', 'frente', espessura=0.01)

    # Gradil em volta, portão na frente, árvore de canto
    L.cerca(-0.94, -0.94, 0.94, 0.94, alt=0.26, cor='metal_escuro')
    L.caixa((0.04, 0.04, 0.3), (-0.05, -0.94, 0.06), 'metal_escuro')
    L.caixa((0.3, 0.025, 0.04), (0.12, -0.95, 0.3), 'amarelo')
    L.arvore((-0.78, 0.75, 0.06), 0.55, 'verde_escuro')


L.principal(__file__, construir)
