"""Rua com ciclovia (tile 2×2): rua de asfalto reta ligando -Y e +Y igual à comum; do lado +X a calçada vira
uma ciclovia vermelha na altura da calçada, atrás do meio-fio, com eixo branco tracejado e uma faixa de grama
com cerca viva; do outro lado, calçada com paraciclo e árvore."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

CICLO = (0.69, 0.93)     # faixa x da ciclovia (do meio-fio até a grama)


def construir():
    R.base()
    M, F, ZC = R.MEIO, R.MEIO_FIO, R.Z_CALCADA
    L.caixa((2 * M, 2, R.Z_ASFALTO), (0, 0, 0), 'asfalto')
    R.tracos_y(-1, 1, 4)
    # Lado -X: calçada comum
    L.caixa((R.CALCADA - F, 2, ZC), (-(M + F + (R.CALCADA - F) / 2), 0, 0), 'piso')
    L.caixa((F, 2, ZC + 0.005), (-(M + F / 2), 0, 0), 'concreto')
    # Lado +X: meio-fio, ciclovia vermelha e faixa de grama até a borda
    L.caixa((F, 2, ZC + 0.005), (M + F / 2, 0, 0), 'concreto')
    a, b = CICLO
    L.caixa((b - a, 2, ZC), ((a + b) / 2, 0, 0), 'vermelho')
    L.caixa((1 - b, 2, ZC - 0.01), ((1 + b) / 2, 0, 0), 'grama')
    for i in range(5):                                      # eixo tracejado (meio vão nas pontas)
        L.caixa((0.015, 0.2, 0.003), ((a + b) / 2, -1 + 0.4 * (i + 0.5), ZC), 'parede')
    for y in (-0.7, 0.05, 0.75):
        L.caixa((0.05, 0.16, 0.05), ((1 + b) / 2, y, ZC - 0.01), 'verde_escuro', chanfro=0.015)
    # Lado -X: paraciclo (três arcos de metal) e uma árvore
    for y in (-0.35, -0.2, -0.05):
        x = -0.86
        L.cano((x - 0.05, y, ZC), (x - 0.05, y, ZC + 0.12), 0.012, 'metal_escuro', lados=4)
        L.cano((x + 0.05, y, ZC), (x + 0.05, y, ZC + 0.12), 0.012, 'metal_escuro', lados=4)
        L.cano((x - 0.05, y, ZC + 0.12), (x + 0.05, y, ZC + 0.12), 0.012, 'metal_escuro', lados=4)
    L.cilindro(0.09, 0.01, (-0.8, 0.55, ZC), 'terra', lados=6)
    L.arvore((-0.8, 0.55, ZC), 0.6, 'verde')


L.principal(__file__, construir)
