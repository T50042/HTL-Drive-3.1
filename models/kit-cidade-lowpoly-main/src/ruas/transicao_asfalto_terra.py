"""Transição de asfalto para terra (tile 2×2): a rua de asfalto com calçadas chega pela borda -Y e termina numa
beirada irregular com buracos, virando estrada de terra (mesma largura, marcas de pneu e capim) até a borda +Y;
placa amarela de aviso e cerca de madeira rural do lado da terra."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402

FIM_CALCADA = -0.4      # onde terminam as calçadas


def construir():
    R.base()
    M, F, ZC, ZA = R.MEIO, R.MEIO_FIO, R.Z_CALCADA, R.Z_ASFALTO
    # Estrada de terra por baixo, do meio do tile até +Y (perfil igual ao de terra_reta)
    L.caixa((2 * M, 1.2, 0.02), (0, 0.4, 0), 'terra')
    for x in (-0.33, 0.33):
        L.caixa((0.14, 0.85, 0.004), (x, 0.575, 0.02), 'composto')
    L.caixa((0.18, 0.75, 0.006), (0, 0.625, 0.02), 'verde_escuro')
    # Asfalto com a ponta irregular
    borda = [(0.65, 0.02), (0.48, 0.16), (0.3, 0.0), (0.12, 0.13), (-0.08, -0.03), (-0.28, 0.1), (-0.46, -0.04),
             (-0.65, 0.08)]
    R.poligono([(-M, -1), (M, -1)] + borda, 0, ZA, 'asfalto')
    R.tracos_y(-1, 0, 2)
    for (x, y, sx, sy) in ((0.38, -0.15, 0.14, 0.1), (-0.2, -0.3, 0.1, 0.08), (-0.45, -0.12, 0.08, 0.06)):
        L.caixa((sx, sy, 0.003), (x, y, ZA), 'escuro')                     # buracos remendados
    # Calçadas até FIM_CALCADA, com meio-fio e tampa no fim
    comp = FIM_CALCADA + 1
    cy = (FIM_CALCADA - 1) / 2
    for s in (-1, 1):
        L.caixa((R.CALCADA - F, comp, ZC), (s * (M + F + (R.CALCADA - F) / 2), cy, 0), 'piso')
        L.caixa((F, comp, ZC + 0.005), (s * (M + F / 2), cy, 0), 'concreto')
        L.caixa((R.CALCADA, F, ZC + 0.005), (s * (M + R.CALCADA / 2), FIM_CALCADA - F / 2, 0), 'concreto')
    # Placa de aviso (losango amarelo sem texto) para quem vai para +Y
    L.cilindro(0.018, 0.38, (0.8, -0.6, ZC), 'metal_escuro', lados=5)
    L.caixa((0.15, 0.012, 0.15), (0.8, -0.62, ZC + 0.3), 'escuro', rot=(0, 45, 0))
    L.caixa((0.12, 0.014, 0.12), (0.8, -0.63, ZC + 0.315), 'amarelo', rot=(0, 45, 0))
    # Cerca rural de madeira dos dois lados da terra
    for s in (-1, 1):
        for i in range(4):
            L.caixa((0.04, 0.04, 0.2), (s * 0.86, 0.1 + i * 0.28, 0), 'madeira_escura')
        for z in (0.08, 0.16):
            L.caixa((0.02, 0.86, 0.02), (s * 0.86, 0.52, z), 'madeira')
    for (x, y, h) in ((-0.78, -0.2, 0.1), (0.75, -0.15, 0.12), (-0.72, 0.5, 0.09), (0.74, 0.8, 0.1), (0.5, 0.35, 0.07)):
        R.capim(x, y, h)
    for (x, y) in ((0.15, 0.45), (-0.4, 0.75)):
        L.esfera(0.035, (x, y, 0.02), 'pedra', escala=(1.2, 1, 0.6))


L.principal(__file__, construir)
