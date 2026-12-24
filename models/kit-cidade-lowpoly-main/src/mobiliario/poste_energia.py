"""Poste de energia: poste de madeira com base de concreto, cruzeta com mão-francesa, isoladores brancos,
transformador cinza com placa amarela e pontas de fio saindo para os dois lados."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    h = 2.05
    L.cilindro(0.12, 0.08, (0, 0, 0), 'concreto', lados=8, r_topo=0.1, chanfro=0.01)
    L.cilindro(0.055, h - 0.08, (0, 0, 0.08), 'madeira', lados=6, r_topo=0.042)
    # Cruzeta (ao longo de X) com mão-francesa e três isoladores
    zc = h - 0.16
    L.caixa((0.78, 0.07, 0.07), (0, 0, zc), 'madeira_escura')
    L.cano((-0.24, 0, zc), (0, 0, zc - 0.26), 0.014, 'madeira_escura', lados=4)
    L.cano((0.24, 0, zc), (0, 0, zc - 0.26), 0.014, 'madeira_escura', lados=4)
    for x in (-0.33, -0.13, 0.33):
        L.cilindro(0.028, 0.09, (x, 0, zc + 0.07), 'parede', lados=6)
    # Transformador pendurado na frente do poste
    zt = h - 0.78
    L.caixa((0.05, 0.1, 0.05), (0, -0.07, zt + 0.2), 'metal_escuro')
    L.cilindro(0.11, 0.28, (0, -0.15, zt), 'metal', lados=8)
    L.cilindro(0.115, 0.03, (0, -0.15, zt + 0.28), 'metal_escuro', lados=8)
    L.caixa((0.08, 0.015, 0.08), (0, -0.265, zt + 0.1), 'amarelo')
    for x in (-0.05, 0.05):
        L.cilindro(0.018, 0.07, (x, -0.15, zt + 0.31), 'parede', lados=4)
    L.cano((0.05, -0.15, zt + 0.38), (0.33, 0, zc + 0.15), 0.006, 'escuro', lados=3)       # ligação
    # Pontas de fio caindo de leve para os dois lados (seguem para os postes vizinhos)
    for x in (-0.33, -0.13, 0.33):
        L.cano((x, 0, zc + 0.15), (x, -0.4, zc + 0.08), 0.007, 'escuro', lados=3)
        L.cano((x, 0, zc + 0.15), (x, 0.4, zc + 0.08), 0.007, 'escuro', lados=3)


L.principal(__file__, construir)
