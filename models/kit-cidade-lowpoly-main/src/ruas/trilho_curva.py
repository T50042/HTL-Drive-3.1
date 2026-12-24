"""Trilho de trem em curva (tile 2×2): via férrea ligando as bordas -Y e +X num arco de 90° centrado no canto
(+1, -1), como `asfalto_curva`; lastro de brita, dormentes radiais e trilhos com a mesma bitola da reta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402
import _transporte as T  # noqa: E402


def construir():
    R.base()
    T.trilho_arco(1, -1, 1.0, 90, 180, n=12, dormentes=8)
    L.arbusto((-0.6, 0.6, 0), 0.12, 'verde_escuro')
    L.arbusto((-0.8, 0.25, 0), 0.08, 'folha')
    for (x, y, h) in ((0.82, -0.82, 0.09), (-0.2, 0.82, 0.1), (0.55, -0.75, 0.08)):
        R.capim(x, y, h)


L.principal(__file__, construir)
