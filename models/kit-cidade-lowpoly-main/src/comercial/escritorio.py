"""Prédio de escritórios (1×1): torre escalonada de vidro fumê com lajes douradas e aletas metálicas, embasamento de
concreto de dois andares com marquise em balanço, coroamento inclinado de vidro, terraço com árvore no recuo e
bicicletário na calçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def bloco(cx, cy, larg, prof, z, andares, andar, aletas):
    """Volume de vidro fumê com laje dourada em cada andar e aletas metálicas na frente e na direita."""
    L.caixa((larg, prof, andares * andar), (cx, cy, z), 'escuro', chanfro=0.01)
    for i in range(andares + 1):
        L.caixa((larg + 0.04, prof + 0.04, 0.035), (cx, cy, z + i * andar - 0.0175), 'dourado')
    frente, direita = cy - prof / 2, cx + larg / 2
    for i in range(aletas):
        x = cx - larg / 2 + larg * (i + 0.5) / aletas
        L.caixa((0.03, 0.05, andares * andar), (x, frente - 0.02, z), 'metal')
    for i in range(max(aletas - 1, 2)):
        y = cy - prof / 2 + prof * (i + 0.5) / max(aletas - 1, 2)
        L.caixa((0.05, 0.03, andares * andar), (direita + 0.02, y, z), 'metal')
    return z + andares * andar


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'piso', chanfro=0.02)
    piso = 0.08
    andar = 0.34
    # Embasamento de concreto (dois andares): térreo de vidro recuado e faixa de janelas em cima
    ex, ey, el, ep = 0.0, 0.12, 1.5, 1.35
    L.caixa((el, ep, 0.68), (ex, ey, piso), 'concreto', chanfro=0.015)
    frente_e = ey - ep / 2
    L.placa(1.1, 0.36, (0.1, frente_e, piso + 0.2), 'vidro_escuro', 'frente')
    for x in (-0.3, 0.1, 0.5):
        L.caixa((0.06, 0.06, 0.4), (x, frente_e - 0.03, piso), 'concreto_escuro')
    L.caixa((el + 0.02, 0.04, 0.14), (ex, frente_e - 0.02, piso + 0.48), 'escuro')            # fita de janelas
    L.caixa((0.04, ep - 0.2, 0.14), (ex + el / 2 + 0.02, ey, piso + 0.48), 'escuro')
    L.caixa((el + 0.06, ep + 0.06, 0.04), (ex, ey, piso + 0.68), 'concreto_escuro')
    # Marquise em balanço sobre a entrada
    L.caixa((0.9, 0.34, 0.04), (0.1, frente_e - 0.17, piso + 0.42), 'dourado', chanfro=0.01)
    # Torre escalonada: corpo de quatro andares e recuo de dois andares
    z = piso + 0.72
    z = bloco(0.08, 0.22, 1.15, 1.0, z, 4, andar, 5)
    z = bloco(-0.05, 0.34, 0.85, 0.75, z + 0.02, 2, andar, 4)
    # Coroamento: vidro inclinado (cai para a frente) com moldura escura
    cx, cy, lg, pr = -0.05, 0.34, 0.85, 0.75
    perfil = [(-pr / 2, 0), (pr / 2, 0), (pr / 2, 0.42), (-pr / 2, 0.12)]
    L.prisma(perfil, lg, (cx, cy, z), 'vidro_escuro', eixo='X', chanfro=0.01)
    L.prisma([(-pr / 2 - 0.03, 0), (pr / 2 + 0.03, 0), (pr / 2 + 0.03, 0.45), (pr / 2 - 0.02, 0.45),
              (pr / 2 - 0.02, 0.04), (-pr / 2 - 0.03, 0.04)], lg + 0.04, (cx, cy, z), 'metal_escuro', eixo='X')
    L.cano((cx + 0.3, cy + 0.2, z + 0.4), (cx + 0.3, cy + 0.2, z + 0.7), 0.012, 'metal', lados=4)  # para-raios
    # Terraço no recuo da torre: canteiro com árvore pequena e casa de máquinas
    zt = piso + 0.72 + 4 * andar + 0.02
    L.caixa((0.25, 0.22, 0.06), (0.5, -0.17, zt), 'terra')
    L.arvore((0.5, -0.17, zt + 0.06), 0.4, 'verde')
    L.arbusto((0.3, -0.2, zt + 0.02), 0.08, 'folha')
    # Calçada: árvore, floreira e bicicletário
    L.arvore((-0.75, -0.72, piso), 0.6, 'verde')
    L.caixa((0.5, 0.18, 0.08), (-0.35, -0.82, piso), 'madeira')
    L.arbusto((-0.35, -0.82, piso + 0.08), 0.09, 'verde_escuro')
    for x in (0.45, 0.6, 0.75):
        L.cano((x, -0.82, piso), (x, -0.82, piso + 0.12), 0.012, 'amarelo', lados=4)


L.principal(__file__, construir)
