"""Casa simples (1×1): casa térrea creme com telhado de duas águas de telha vermelha, varandinha coberta na
frente, porta de madeira, janelas com moldura, muro baixo com portão e um quintal com árvore."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _desgaste as D  # noqa: E402


def construir(parede='creme', telhado='telhado_vermelho', desgaste=None):
    """parede/telhado = cores da PALETA; desgaste = None, 'regular' ou 'precario' (ver src/_desgaste.py).
    Sem argumentos gera o modelo original."""
    precario = desgaste == 'precario'
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    L.caixa((0.3, 0.75, 0.015), (0.1, -0.55, piso), 'piso')            # caminho até a porta
    # Corpo da casa
    cx, cy, larg, prof, alt = 0.05, 0.2, 1.2, 0.95, 0.62
    L.caixa((larg, prof, alt), (cx, cy, piso), parede, chanfro=0.02)
    L.caixa((larg + 0.04, prof + 0.04, 0.05), (cx, cy, piso), 'concreto_escuro')   # rodapé
    L.telhado(larg, prof, 0.42, (cx, cy, piso + alt), telhado, beiral=0.1)
    frente = cy - prof / 2
    L.placa(0.2, 0.38, (0.1, frente, piso + 0.21), 'madeira_escura', 'frente')
    L.janelas('frente', frente, piso + 0.36, -0.5, -0.15, 1, 0.22, 0.2, moldura='parede')
    L.janelas('frente', frente, piso + 0.36, 0.35, 0.6, 1, 0.2, 0.2, moldura='parede')
    L.janelas('direita', cx + larg / 2, piso + 0.36, cy - 0.3, cy + 0.3, 2, 0.2, 0.2, moldura='parede')
    # Varandinha: piso, dois pilares e telhadinho
    L.caixa((0.6, 0.3, 0.04), (0.1, frente - 0.15, piso), 'pedra')
    for x in (-0.17, 0.37):
        L.caixa((0.04, 0.04, 0.42), (x, frente - 0.27, piso + 0.04), 'madeira')
    L.caixa((0.7, 0.36, 0.03), (0.1, frente - 0.16, piso + 0.46), telhado, rot=(-12, 4 if precario else 0, 0))
    # Chaminé
    L.caixa((0.12, 0.12, 0.3), (-0.3, cy + 0.15, piso + alt + 0.15), 'parede', chanfro=0.01)
    # Muro baixo com portão aberto na frente
    m = 0.9
    L.caixa((0.62, 0.05, 0.12), (-0.58, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.52, 0.05, 0.12), (0.63, -m, piso), 'parede', chanfro=0.008)
    L.caixa((0.05, 1.8, 0.12), (-m, 0, piso), 'parede', chanfro=0.008)
    L.caixa((0.05, 1.8, 0.12), (m, 0, piso), 'parede', chanfro=0.008)
    if precario:
        D.portao_caido((0.28, -0.72, piso), 0.3, 0.12, rot_z=20)
    else:
        L.caixa((0.3, 0.02, 0.1), (0.27, -m + 0.11, piso), 'metal_escuro', rot=(0, 0, 50))   # portão aberto
    # Quintal
    L.arvore((-0.6, -0.55, piso), 0.7, 'verde')
    L.arbusto((0.65, -0.65, piso), 0.12, 'verde_escuro')
    if not precario:
        L.esfera(0.025, (0.62, -0.72, piso + 0.12), 'flor_rosa')

    # Estado de conservação
    if desgaste:
        z = piso + 0.36
        vaos = {'frente': [(0.0, 0.2, piso, piso + 0.4), (-0.475, -0.175, z - 0.14, z + 0.14),
                           (0.335, 0.615, z - 0.14, z + 0.14)],
                'direita': [(-0.09, 0.19, z - 0.14, z + 0.14), (0.21, 0.49, z - 0.14, z + 0.14)]}
        D.paredes(desgaste, (cx, cy), larg, prof, piso, alt, parede, vaos=vaos, semente='casa_simples',
                  reboco={'frente': 2, 'direita': 2})
        D.telhado(desgaste, larg, prof, 0.42, (cx, cy, piso + alt), telhado, beiral=0.1, semente='casa_simples')
    if precario:
        D.janela_tapada('frente', frente, 0.475, piso + 0.36, 0.28, 0.28)
        D.janela_tapada('direita', cx + larg / 2, 0.35, piso + 0.36, 0.28, 0.28, semente=1)
        for p in ((-0.78, -0.2), (0.75, -0.35), (0.78, 0.75), (-0.35, -0.78), (-0.15, -0.4), (0.78, 0.2)):
            D.mato((p[0], p[1], piso), 0.22, semente='casa_simples')
        D.entulho((0.55, -0.4, piso), semente='casa_simples')
        D.entulho((-0.45, 0.8, piso), 0.9, semente='casa_simples')


L.principal(__file__, construir)
