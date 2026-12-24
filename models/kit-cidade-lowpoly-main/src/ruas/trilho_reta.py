"""Trilho de trem reto (tile 2×2): via férrea ligando as bordas -Y e +Y sobre o bloco de grama; lastro de brita
em dois degraus, dez dormentes de madeira e dois trilhos de aço, com capim e um marco de quilometragem na beira."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402
import _transporte as T  # noqa: E402


def construir():
    R.base()
    T.trilho_y()
    for (x, y, h) in ((-0.7, -0.55, 0.1), (0.75, 0.3, 0.12), (-0.78, 0.65, 0.09), (0.62, -0.8, 0.08)):
        R.capim(x, y, h)
    L.caixa((0.06, 0.06, 0.14), (0.62, -0.15, 0), 'parede', chanfro=0.01)          # marco
    L.caixa((0.065, 0.065, 0.03), (0.62, -0.15, 0.11), 'amarelo')
    L.esfera(0.04, (-0.55, 0.15, 0), 'pedra', escala=(1.2, 1, 0.6))


L.principal(__file__, construir)
