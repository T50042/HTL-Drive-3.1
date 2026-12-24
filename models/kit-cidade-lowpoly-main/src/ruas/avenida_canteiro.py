"""Avenida com canteiro central (tile 2×2): liga -Y e +Y com a mesma largura de asfalto (1,3) e as calçadas da
rua comum, mas dividida em duas pistas por um canteiro estreito gramado com meio-fio, arbustos e um poste de
luz de dois braços; linhas brancas contínuas na beira do canteiro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

CANTEIRO = 0.1       # meia largura do canteiro (meio-fio incluso)


def construir():
    R.base()
    R.rua_y(faixa=False)
    ZA = R.Z_ASFALTO
    # Canteiro central de ponta a ponta (encaixa com outra avenida; numa rua comum ele termina na borda)
    L.caixa((2 * CANTEIRO, 2, 0.08), (0, 0, 0), 'concreto')
    L.caixa((2 * CANTEIRO - 0.05, 2, 0.085), (0, 0, 0), 'grama')
    for s in (-1, 1):
        L.caixa((0.025, 2, 0.004), (s * (CANTEIRO + 0.04), 0, ZA), 'parede')        # linha de bordo
    for (y, cor) in ((-0.75, 'verde_escuro'), (-0.4, 'folha'), (0.45, 'verde_escuro'), (0.8, 'folha')):
        L.arbusto((0, y, 0.085), 0.07, cor)
    # Poste de dois braços no meio do canteiro
    L.cilindro(0.025, 0.72, (0, 0, 0.085), 'metal_escuro', lados=6)
    for s in (-1, 1):
        L.caixa((0.28, 0.025, 0.025), (s * 0.13, 0, 0.78), 'metal_escuro')
        L.caixa((0.1, 0.06, 0.03), (s * 0.25, 0, 0.765), 'flor_amarela')
    # Flores na base do poste
    for (x, y) in ((0.04, 0.12), (-0.03, -0.12)):
        L.esfera(0.022, (x, y, 0.1), 'flor_rosa')


L.principal(__file__, construir)
