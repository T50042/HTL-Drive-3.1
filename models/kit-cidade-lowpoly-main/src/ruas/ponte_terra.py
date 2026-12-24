"""Ponte de madeira (tile 2×2, substitui um tile de água): leito e água iguais ao tile `agua` e, por cima, um
tabuleiro de tábuas ligando -Y e +Y na altura da estrada de terra, com rodeiros para os pneus, guarda-corpo
rústico de madeira, vigas e estacas de tronco descendo até o leito; vitórias-régias na água."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

TOPO = 0.02           # topo das tábuas = topo da estrada de terra
LARG = 0.72           # meia largura do tabuleiro


def construir():
    R.agua_fundo()
    L.caixa((2, 2, R.Z_AGUA - R.Z_LEITO), (0, 0, R.Z_LEITO), 'agua')
    # Tabuleiro de tábuas, juntas escuras atravessadas e rodeiros na linha dos pneus de terra_reta
    L.caixa((2 * LARG, 2, 0.05), (0, 0, TOPO - 0.05), 'madeira')
    for i in range(10):
        L.caixa((2 * LARG, 0.018, 0.003), (0, -1 + 0.2 * (i + 0.5), TOPO), 'madeira_escura')
    for x in (-0.33, 0.33):
        L.caixa((0.16, 2, 0.012), (x, 0, TOPO), 'madeira')
    # Vigas longitudinais, travessas e estacas de tronco
    for x in (-0.5, 0.5):
        L.caixa((0.1, 2, 0.07), (x, 0, TOPO - 0.12), 'madeira_escura')
    for y in (-0.55, 0.55):
        L.caixa((1.5, 0.1, 0.06), (0, y, TOPO - 0.18), 'madeira_escura')
        for x in (-0.6, -0.2, 0.2, 0.6):
            L.cilindro(0.045, TOPO - 0.12 - R.Z_LEITO, (x, y, R.Z_LEITO), 'madeira_escura', lados=6)
    # Guarda-corpo rústico: postes, corrimão e travessas em X entre os postes
    for s in (-1, 1):
        x = s * (LARG - 0.03)
        for i in range(5):
            L.caixa((0.05, 0.05, 0.22), (x, -0.9 + i * 0.45, TOPO), 'madeira_escura')
        L.caixa((0.045, 2, 0.035), (x, 0, TOPO + 0.2), 'madeira')
        for i in range(4):
            yc = -0.675 + i * 0.45
            for ang in (22, -22):
                L.caixa((0.02, 0.48, 0.025), (x, yc, TOPO + 0.09), 'madeira', rot=(ang, 0, 0))
    # Vitórias-régias e uma flor
    for (x, y, r) in ((-0.88, -0.35, 0.07), (-0.82, -0.18, 0.05), (0.86, 0.55, 0.065), (0.9, -0.7, 0.05)):
        L.cilindro(r, 0.006, (x, y, R.Z_AGUA), 'verde', lados=6)
    L.esfera(0.02, (-0.88, -0.35, R.Z_AGUA + 0.01), 'flor_rosa')


L.principal(__file__, construir)
