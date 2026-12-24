"""Rotatória (tile 2×2): liga as quatro bordas; anel de asfalto em volta de uma ilha central redonda gramada com
meio-fio, árvore, arbustos e flores, linhas brancas de dê a preferência e divisores amarelos nos quatro braços,
cantos de calçada com meio-fio em L."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

ILHA = 0.4          # raio da ilha (meio-fio incluso)


def construir():
    R.base()
    M, F, ZC, ZA = R.MEIO, R.MEIO_FIO, R.Z_CALCADA, R.Z_ASFALTO
    # Asfalto em cruz (igual ao cruzamento): o anel de raio < 0,92 cabe inteiro nele
    L.caixa((2 * M, 2, ZA), (0, 0, 0), 'asfalto')
    for s in (-1, 1):
        L.caixa((1 - M, 2 * M, ZA), (s * (1 + M) / 2, 0, 0), 'asfalto')
    # Cantos de calçada com meio-fio em L e um arbusto
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.caixa((1 - M - F, 1 - M - F, ZC), (sx * (M + F + 1) / 2, sy * (M + F + 1) / 2, 0), 'piso')
            L.caixa((F, 1 - M, ZC + 0.005), (sx * (M + F / 2), sy * (M + 1) / 2, 0), 'concreto')
            L.caixa((1 - M - F, F, ZC + 0.005), (sx * (M + F + 1) / 2, sy * (M + F / 2), 0), 'concreto')
            L.cilindro(0.09, 0.03, (sx * 0.86, sy * 0.86, ZC), 'grama', lados=6)
            L.arbusto((sx * 0.86, sy * 0.86, ZC + 0.03), 0.08, 'verde_escuro' if sx == sy else 'folha')
    # Ilha central: meio-fio, grama, árvore, arbustos e flores
    L.cilindro(ILHA, 0.08, (0, 0, 0), 'concreto', lados=14)
    L.cilindro(ILHA - 0.04, 0.085, (0, 0, 0), 'grama', lados=14)
    L.arvore((0, 0, 0.085), 0.75, 'verde_escuro')
    for i in range(4):
        a = math.radians(45 + 90 * i)
        L.arbusto((0.24 * math.cos(a), 0.24 * math.sin(a), 0.085), 0.07, 'verde')
        a2 = math.radians(90 * i)
        L.esfera(0.025, (0.26 * math.cos(a2), 0.26 * math.sin(a2), 0.11), 'flor_rosa' if i % 2 else 'flor_amarela')
    # Faixa branca tracejada no meio do anel
    n = 16
    for i in range(n):
        a0 = 360 * i / n
        R.anel(0, 0, 0.64, 0.67, a0 + 5, a0 + 15, ZA, ZA + 0.004, 'parede', n=1)
    # Braços: divisor amarelo e linha de dê a preferência (tracejada) na mão que entra
    for k in range(4):
        rz = 90 * k
        c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))

        def p(u, v):            # u ao longo do braço (para fora), v para o lado
            return (u * c - v * s, u * s + v * c)
        L.caixa((0.18, 0.035, 0.004), (*p(0.9, 0), ZA), 'amarelo', rot=(0, 0, rz))
        for j in range(3):
            v = 0.1 + j * 0.2                         # mão direita de quem entra (vindo de fora)
            L.caixa((0.035, 0.12, 0.004), (*p(0.84, v), ZA), 'parede', rot=(0, 0, rz))


L.principal(__file__, construir)
