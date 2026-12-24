"""Telheiro de madeira: cobertura de telha vermelha em duas águas sobre seis esteios de madeira roliça, chão de
terra batida, mesa comprida com dois bancos, filtro de barro num toco e um monte de lenha empilhada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    larg, prof = 1.0, 0.76
    L.cilindro(0.62, 0.02, (0, 0, 0), 'terra', lados=9, chanfro=0.006)          # terreiro de terra batida
    terreiro = L._objetos[-1]
    terreiro.scale = (1.0, 0.72, 1)
    # Esteios (madeira roliça) e frechais
    ze = 0.5
    for x in (-larg / 2, 0, larg / 2):
        for y in (-prof / 2, prof / 2):
            L.cilindro(0.028, ze, (x, y, 0.02), 'madeira_escura', lados=5)
    for y in (-prof / 2, prof / 2):
        L.caixa((larg + 0.08, 0.05, 0.05), (0, y, ze), 'madeira_escura')
    for x in (-larg / 2, 0, larg / 2):
        L.caixa((0.04, prof + 0.06, 0.04), (x, 0, ze + 0.04), 'madeira')
    # Telhado de telha (duas águas, cumeeira em X) com a cumeeira marcada
    L.telhado(larg, prof, 0.24, (0, 0, ze + 0.06), 'telhado_vermelho', beiral=0.12, eixo='X')
    L.caixa((larg + 0.26, 0.05, 0.03), (0, 0, ze + 0.285), 'terra')
    # Mesa comprida com dois bancos
    L.caixa((0.56, 0.2, 0.025), (0, 0, 0.2), 'madeira', chanfro=0.005)
    for x in (-0.22, 0.22):
        L.caixa((0.04, 0.14, 0.18), (x, 0, 0.02), 'madeira_escura')
    for y in (-0.19, 0.19):
        L.caixa((0.5, 0.08, 0.02), (0, y, 0.12), 'madeira', chanfro=0.004)
        for x in (-0.2, 0.2):
            L.caixa((0.03, 0.06, 0.1), (x, y, 0.02), 'madeira_escura')
    # Filtro de barro num toco e moringa
    L.cilindro(0.06, 0.14, (0.42, 0.22, 0.02), 'madeira_escura', lados=6)
    L.cilindro(0.045, 0.1, (0.42, 0.22, 0.16), 'telhado_vermelho', lados=7, r_topo=0.035)
    L.cilindro(0.04, 0.06, (0.42, 0.22, 0.26), 'telhado_vermelho', lados=7, r_topo=0.025)
    # Lenha empilhada do lado de fora (ponta direita) e banquinho
    for i, (x, z) in enumerate(((0.6, 0.0), (0.66, 0.0), (0.72, 0.0), (0.63, 0.05), (0.69, 0.05))):
        L.cilindro(0.028, 0.3, (x, 0.15, z + 0.028), 'madeira' if i % 2 else 'madeira_escura', lados=5,
                   rot=(90, 0, 0))
    L.cilindro(0.05, 0.09, (-0.38, -0.25, 0.02), 'madeira', lados=6)
    L.arbusto((-0.62, 0.15, 0.015), 0.09, 'verde')


L.principal(__file__, construir)
