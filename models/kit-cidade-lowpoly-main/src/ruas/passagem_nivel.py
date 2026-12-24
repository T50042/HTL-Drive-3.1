"""Passagem de nível (tile 2×2): a via férrea ligando -Y e +Y cruza a rua de asfalto que liga -X e +X; placas de
concreto entre os trilhos na travessia, cancelas listradas abaixadas e sinais com cruz de santo André e luzes
vermelhas nas calçadas, cruz branca pintada e linha de retenção nas duas mãos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402
import _transporte as T  # noqa: E402

VAO = 0.45          # meia largura do vão da calçada por onde passa o trilho


def construir():
    R.base()
    M, F, ZC, ZA = R.MEIO, R.MEIO_FIO, R.Z_CALCADA, R.Z_ASFALTO
    # Rua ao longo de X: asfalto e calçadas interrompidas no vão do trilho
    L.caixa((2, 2 * M, ZA), (0, 0, 0), 'asfalto')
    larg = 1 - VAO
    for sx in (-1, 1):
        xc = sx * (VAO + larg / 2)
        for sy in (-1, 1):
            L.caixa((larg, R.CALCADA - F, ZC), (xc, sy * (M + F + (R.CALCADA - F) / 2), 0), 'piso')
            L.caixa((larg, F, ZC + 0.005), (xc, sy * (M + F / 2), 0), 'concreto')
            L.caixa((0.04, R.CALCADA - F, ZC + 0.005), (sx * (VAO + 0.02), sy * (M + F + (R.CALCADA - F) / 2), 0),
                    'concreto')
    # Via férrea: lastro e dormentes só fora da rua; trilhos contínuos
    for sy in (-1, 1):
        T.lastro_y(*sorted((sy * M, sy * 1.0)))
    T.dormentes_y(-1, 1, pular=lambda y: abs(y) < M)
    T.trilhos_y(-1, 1)
    # Placas de concreto da travessia (topo logo abaixo do trilho) com rampinhas dos dois lados
    zt = T.Z_TRILHO + T.ALT_TRILHO - 0.006
    L.caixa((0.6, 2 * M, zt - ZA), (0, 0, ZA), 'concreto')
    for sx in (-1, 1):
        L.prisma([(sx * 0.3, ZA), (sx * 0.44, ZA), (sx * 0.3, zt)], 2 * M, (0, 0, 0), 'concreto_escuro', eixo='Y')
    # Pintura: faixa amarela fora da travessia, linha de retenção e cruz branca em cada mão
    for sx in (-1, 1):
        L.caixa((0.25, 0.04, 0.004), (sx * 0.75, 0, ZA), 'amarelo')
    for (sx, sy) in ((-1, -1), (1, 1)):          # mão para +X anda em y < 0; para -X, em y > 0
        L.caixa((0.04, M - 0.06, 0.004), (sx * 0.55, sy * (M / 2 + 0.01), ZA), 'parede')
        for ang in (32, -32):
            L.caixa((0.36, 0.035, 0.004), (sx * 0.8, sy * 0.32, ZA), 'parede', rot=(0, 0, ang))
    # Cancelas (abaixadas sobre a mão que chega) e sinais luminosos
    T.cancela(-0.58, -0.84, 0.6, 90, z=ZC)
    T.cancela(0.58, 0.84, 0.6, -90, z=ZC)
    T.sinal_ferroviario(-0.85, -0.84, -90, z=ZC)
    T.sinal_ferroviario(0.85, 0.84, 90, z=ZC)


L.principal(__file__, construir)
