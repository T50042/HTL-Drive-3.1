"""Quiosque com churrasqueira: área de lazer de piso cerâmico com telhado de quatro águas sobre quatro pilares
brancos, laterais abertas, churrasqueira de tijolo com coifa e chaminé branca atravessando o telhado, bancada com pia
e mesa com dois bancos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    larg, prof = 1.1, 0.86
    L.caixa((larg + 0.1, prof + 0.1, 0.04), (0, 0, 0), 'pedra', chanfro=0.01)
    z0 = 0.04
    # Pilares e vigas
    zp = 0.52
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.caixa((0.06, 0.06, zp), (sx * (larg / 2 - 0.03), sy * (prof / 2 - 0.03), z0), 'parede', chanfro=0.006)
    L.caixa((larg, prof, 0.05), (0, 0, z0 + zp), 'madeira')                           # forro/vigamento
    L.telhado4(larg, prof, 0.3, (0, 0, z0 + zp + 0.05), 'telhado_vermelho', beiral=0.13)
    # Churrasqueira de tijolo nos fundos, à esquerda: base, boca, coifa e chaminé
    cx, cy = -0.3, prof / 2 - 0.13
    L.caixa((0.34, 0.2, 0.26), (cx, cy, z0), 'telhado_vermelho', chanfro=0.006)
    L.caixa((0.38, 0.24, 0.03), (cx, cy - 0.01, z0 + 0.26), 'concreto')
    L.placa(0.24, 0.12, (cx, cy - 0.1, z0 + 0.2), 'escuro', 'frente', espessura=0.01)         # boca
    L.placa(0.22, 0.012, (cx, cy - 0.105, z0 + 0.22), 'metal', 'frente', espessura=0.012)      # grelha
    L.placa(0.24, 0.06, (cx, cy - 0.1, z0 + 0.07), 'escuro', 'frente', espessura=0.01)        # lenheiro
    L.caixa((0.34, 0.06, 0.14), (cx, cy + 0.07, z0 + 0.29), 'telhado_vermelho')                # costas
    L.cilindro(0.23, 0.16, (cx, cy, z0 + 0.43), 'parede', lados=4, r_topo=0.08, rot=(0, 0, 45))  # coifa
    L.caixa((0.12, 0.12, 0.5), (cx, cy, z0 + 0.58), 'parede', chanfro=0.006)                    # chaminé rebocada
    L.caixa((0.16, 0.16, 0.03), (cx, cy, z0 + 1.08), 'concreto_escuro')
    L.caixa((0.13, 0.13, 0.04), (cx, cy, z0 + 0.96), 'telhado_vermelho')                         # friso de tijolo
    # Bancada com pia, à direita do fundo
    bx = 0.22
    L.caixa((0.5, 0.18, 0.22), (bx, cy, z0), 'parede')
    L.caixa((0.54, 0.2, 0.025), (bx, cy - 0.005, z0 + 0.22), 'pedra')
    L.caixa((0.16, 0.12, 0.01), (bx + 0.08, cy - 0.01, z0 + 0.243), 'metal')
    L.cano((bx + 0.08, cy + 0.07, z0 + 0.245), (bx + 0.08, cy + 0.03, z0 + 0.32), 0.008, 'metal', lados=4)
    L.placa(0.12, 0.14, (bx - 0.12, cy - 0.09, z0 + 0.11), 'madeira', 'frente', espessura=0.01)
    L.placa(0.12, 0.14, (bx + 0.02, cy - 0.09, z0 + 0.11), 'madeira', 'frente', espessura=0.01)
    # Mesa com dois bancos no meio
    L.caixa((0.5, 0.22, 0.025), (0, -0.12, z0 + 0.2), 'madeira', chanfro=0.005)
    for x in (-0.2, 0.2):
        L.caixa((0.04, 0.16, 0.2), (x, -0.12, z0), 'madeira_escura')
    for y in (-0.31, 0.07):
        L.caixa((0.46, 0.08, 0.02), (0, y, z0 + 0.12), 'madeira', chanfro=0.004)
        for x in (-0.18, 0.18):
            L.caixa((0.03, 0.06, 0.12), (x, y, z0), 'madeira_escura')
    # Caixa térmica e vaso na beirada
    L.caixa((0.12, 0.08, 0.08), (0.45, -0.3, z0), 'telhado_azul', chanfro=0.008)
    L.caixa((0.12, 0.08, 0.015), (0.45, -0.3, z0 + 0.08), 'parede')
    L.cilindro(0.05, 0.08, (-0.58, -0.45, z0), 'concreto_escuro', lados=6)
    L.arbusto((-0.58, -0.45, z0 + 0.08), 0.08, 'folha')


L.principal(__file__, construir)
