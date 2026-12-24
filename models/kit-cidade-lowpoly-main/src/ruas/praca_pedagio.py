"""Praça de pedágio (tile 2×2): rua de asfalto reta ligando -Y e +Y com uma ilha central de concreto e duas
cabines de cobrança costas com costas (uma para cada mão), cancelas listradas abaixadas, cobertura branca e azul
atravessando a pista sobre pilares, luzes verdes de pista livre e linhas de parada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import lib_ruas as R  # noqa: E402
import _transporte as T  # noqa: E402

ILHA = (0.13, 0.62)       # meia largura e meio comprimento da ilha
Z_COB = 0.66              # base da cobertura


def construir():
    R.base()
    R.rua_y(faixa=False)
    R.tracos_y(-1, -0.5, 1)
    R.tracos_y(0.5, 1, 1)
    ZA, ZC = R.Z_ASFALTO, R.Z_CALCADA
    iw, il = ILHA
    # Ilha com bicos zebrados amarelo e preto
    L.caixa((2 * iw, 2 * il, 0.08), (0, 0, 0), 'concreto', chanfro=0.01)
    for s in (-1, 1):
        for k in range(3):
            L.caixa((2 * iw + 0.01, 0.05, 0.082), (0, s * (il - 0.025 - k * 0.1), 0), 'amarelo' if k % 2 == 0 else 'escuro')
    zi = 0.08
    # Cabines (a de y > 0 atende a mão x < 0, que anda para -Y; a de y < 0 atende x > 0, que anda para +Y)
    for (sy, lado) in ((1, -1), (-1, 1)):
        yc = sy * 0.17
        L.caixa((0.2, 0.26, 0.36), (0, yc, zi), 'parede', chanfro=0.012)
        L.caixa((0.012, 0.2, 0.14), (lado * 0.104, yc, zi + 0.16), 'vidro')              # guichê
        L.caixa((0.2, 0.012, 0.14), (0, yc + sy * 0.132, zi + 0.16), 'vidro')             # janela do fundo
        L.caixa((0.24, 0.3, 0.03), (0, yc, zi + 0.36), 'telhado_azul')
        L.caixa((0.06, 0.1, 0.02), (lado * 0.13, yc, zi + 0.12), 'escuro')               # balcão
        L.caixa((0.5, 0.035, 0.004), (lado * 0.38, yc + sy * 0.16, ZA), 'parede')         # linha de parada
    # Cancelas depois das cabines
    T.cancela(-iw + 0.04, -0.5, 0.48, 180, z=zi)
    T.cancela(iw - 0.04, 0.5, 0.48, 0, z=zi)
    # Cobertura sobre pilares (calçadas e ilha)
    for x in (-0.86, 0, 0.86):
        for y in (-0.36, 0.36):
            if x == 0:
                L.caixa((0.06, 0.06, Z_COB - zi), (x, y, zi), 'metal')
            else:
                L.caixa((0.07, 0.07, Z_COB - ZC), (x, y, ZC), 'metal')
    L.caixa((1.96, 0.86, 0.05), (0, 0, Z_COB), 'parede', chanfro=0.01)
    L.caixa((1.98, 0.88, 0.07), (0, 0, Z_COB + 0.05), 'telhado_azul')
    for sy in (-1, 1):
        L.caixa((1.98, 0.012, 0.02), (0, sy * 0.445, Z_COB + 0.075), 'amarelo')          # friso
    # Luzes de pista livre (quadrado verde) viradas para quem chega em cada mão
    L.caixa((0.09, 0.012, 0.06), (0.36, -0.446, Z_COB + 0.055), 'verde')
    L.caixa((0.09, 0.012, 0.06), (-0.36, 0.446, Z_COB + 0.055), 'verde')
    L.caixa((0.09, 0.012, 0.06), (-0.36, -0.446, Z_COB + 0.055), 'vermelho')
    L.caixa((0.09, 0.012, 0.06), (0.36, 0.446, Z_COB + 0.055), 'vermelho')
    # Cones e arbustos nas calçadas
    for (x, y) in ((0.86, -0.8), (-0.86, 0.8)):
        L.cone(0.035, 0.1, (x, y, ZC), 'laranja', lados=6)
    for (x, y) in ((-0.86, -0.75), (0.86, 0.75)):
        L.arbusto((x, y, ZC), 0.08, 'verde_escuro')


L.principal(__file__, construir)
