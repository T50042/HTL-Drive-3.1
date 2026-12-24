"""Sobrado (1×1): casa de dois pavimentos rebocada e pintada de creme, com frisos brancos, telhado de quatro
águas de telha vermelha, sacada com guarda-corpo de ferro sobre a entrada, janelas com venezianas de madeira,
garagem com portão de madeira e muro com gradil e portões."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def janela_veneziana(x, y, z, larg=0.18, alt=0.22, face='frente'):
    """Janela com moldura branca e as duas folhas de veneziana de madeira abertas dos lados."""
    L.janelas(face, y if face in ('frente', 'tras') else x, z,
              x if face in ('frente', 'tras') else y, x if face in ('frente', 'tras') else y, 1, larg, alt,
              moldura='parede')
    for s in (-1, 1):
        if face in ('frente', 'tras'):
            L.placa(larg / 2, alt, (x + s * (larg * 0.75 + 0.05), y, z), 'madeira', face, espessura=0.02)
        else:
            L.placa(larg / 2, alt, (x, y + s * (larg * 0.75 + 0.05), z), 'madeira', face, espessura=0.02)


def grade(x0, x1, y, z0, alt, passo=0.08):
    """Gradil de ferro: travessas em cima e embaixo e barras verticais."""
    L.caixa((x1 - x0, 0.02, 0.02), ((x0 + x1) / 2, y, z0), 'metal_escuro')
    L.caixa((x1 - x0, 0.02, 0.02), ((x0 + x1) / 2, y, z0 + alt - 0.02), 'metal_escuro')
    n = max(1, int(round((x1 - x0) / passo)))
    for i in range(1, n):
        L.caixa((0.012, 0.012, alt), (x0 + i * (x1 - x0) / n, y, z0), 'metal_escuro')


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    # Corpo de dois pavimentos
    x0, x1, y0, y1, h = -0.72, 0.26, -0.15, 0.68, 0.5
    cx, cy, larg, prof = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    L.caixa((larg, prof, 2 * h), (cx, cy, piso), 'creme', chanfro=0.02)
    L.caixa((larg + 0.04, prof + 0.04, 0.05), (cx, cy, piso), 'concreto_escuro')
    L.caixa((larg + 0.04, prof + 0.04, 0.04), (cx, cy, piso + h - 0.02), 'parede')                # friso
    L.caixa((larg + 0.04, prof + 0.04, 0.04), (cx, cy, piso + 2 * h - 0.04), 'parede')            # cimalha
    L.telhado4(larg, prof, 0.32, (cx, cy, piso + 2 * h), 'telhado_vermelho', beiral=0.1)
    # Térreo: porta de entrada sob a sacada e janela da sala
    L.placa(0.2, 0.38, (-0.3, y0, piso + 0.2), 'madeira_escura', 'frente')
    L.caixa((0.28, 0.12, 0.025), (-0.3, y0 - 0.06, piso), 'pedra')
    janela_veneziana(0.02, y0, piso + 0.3)
    janela_veneziana(-0.62, y0, piso + 0.3, larg=0.12)
    # Sacada do andar de cima: laje em balanço, guarda-corpo de ferro e porta-janela
    sx0, sx1, sp = -0.58, -0.02, 0.24
    L.caixa((sx1 - sx0, sp, 0.045), ((sx0 + sx1) / 2, y0 - sp / 2, piso + h - 0.02), 'parede')
    L.placa(0.3, 0.36, (-0.3, y0, piso + h + 0.2), 'madeira', 'frente')
    L.placa(0.24, 0.3, (-0.3, y0 - 0.03, piso + h + 0.19), 'vidro', 'frente', espessura=0.02)
    grade(sx0 + 0.01, sx1 - 0.01, y0 - sp + 0.01, piso + h + 0.02, 0.2, passo=0.09)
    for x in (sx0 + 0.01, sx1 - 0.01):
        L.caixa((0.02, sp, 0.02), (x, y0 - sp / 2, piso + h + 0.2), 'metal_escuro')
        L.caixa((0.012, 0.012, 0.2), (x, y0 - sp / 2, piso + h + 0.02), 'metal_escuro')
    L.arbusto((sx1 - 0.08, y0 - 0.1, piso + h + 0.03), 0.06, 'verde')                          # vaso
    janela_veneziana(0.12, y0, piso + h + 0.25, larg=0.12)
    # Laterais e fundo
    for z in (piso + 0.3, piso + h + 0.25):
        janela_veneziana(x0, cy, z, larg=0.16, face='esquerda')
    janela_veneziana(-0.3, y1, piso + h + 0.25, face='tras')
    L.placa(0.18, 0.36, (0.05, y1, piso + 0.18), 'madeira', 'tras')
    # Garagem com telhado de quatro águas e portão de madeira
    gx0, gx1, gy0, gy1, gh = 0.26, 0.86, -0.08, 0.6, 0.46
    gx, gy = (gx0 + gx1) / 2, (gy0 + gy1) / 2
    L.caixa((gx1 - gx0, gy1 - gy0, gh), (gx, gy, piso), 'creme', chanfro=0.015)
    L.caixa((gx1 - gx0 + 0.04, gy1 - gy0 + 0.04, 0.05), (gx, gy, piso), 'concreto_escuro')
    L.caixa((gx1 - gx0 + 0.04, gy1 - gy0 + 0.04, 0.035), (gx, gy, piso + gh - 0.035), 'parede')
    L.telhado4(gx1 - gx0, gy1 - gy0, 0.2, (gx, gy, piso + gh), 'telhado_vermelho', beiral=0.06)
    L.placa(0.46, 0.36, (gx, gy0, piso + 0.2), 'madeira', 'frente')
    for i in range(4):
        L.placa(0.46, 0.012, (gx, gy0 - 0.02, piso + 0.06 + i * 0.09), 'madeira_escura', 'frente', espessura=0.01)
    janela_veneziana(gx1, gy + 0.1, piso + 0.3, larg=0.14, face='direita')
    # Entrada de carro, caminho e jardim
    L.caixa((0.6, 0.8, 0.014), (gx, -0.5, piso), 'concreto')
    L.caixa((0.22, 0.7, 0.014), (-0.3, -0.55, piso), 'piso')
    L.caixa((0.4, 0.16, 0.07), (-0.66, -0.3, piso), 'madeira')
    L.arbusto((-0.74, -0.3, piso + 0.07), 0.08, 'verde')
    L.arbusto((-0.58, -0.3, piso + 0.07), 0.07, 'folha')
    L.esfera(0.025, (-0.66, -0.37, piso + 0.13), 'flor_rosa')
    L.arvore((-0.68, -0.66, piso), 0.6, 'verde')
    # Muro com gradil, portão de carro e portãozinho
    m, hm = 0.91, 0.14
    for (a, b) in ((-0.95, -0.42), (-0.18, -0.05)):
        L.caixa((b - a, 0.06, hm), ((a + b) / 2, -m, piso), 'creme')
        L.caixa((b - a, 0.07, 0.02), ((a + b) / 2, -m, piso + hm), 'parede')
        grade(a, b, -m, piso + hm + 0.02, 0.12, passo=0.13)
    for x in (-0.42, -0.18, -0.05, 0.91):
        L.caixa((0.07, 0.07, 0.3), (x, -m, piso), 'parede')
    grade(-0.38, -0.22, -m, piso + 0.02, 0.24, passo=0.05)                                     # portãozinho
    grade(0.0, 0.86, -m, piso + 0.02, 0.26, passo=0.11)                                        # portão de carro
    for s in (-1, 1):
        L.caixa((0.05, 2 * m - 0.03, hm), (s * 0.925, 0.015, piso), 'creme')
    L.caixa((1.85, 0.05, hm), (0, 0.925, piso), 'creme')


L.principal(__file__, construir)
