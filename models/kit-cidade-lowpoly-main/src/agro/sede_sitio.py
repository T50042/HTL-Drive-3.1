"""Sede de Sítio (2×2): casa sede branca de janelas azuis com varanda em volta sob o telhado de telha de quatro
águas e chaminé do fogão a lenha, poço com sarilho, galinheiro com cercadinho e galinhas, horta de canteiros,
pomar de laranjas e limões, mangueira grande, cerca de arame em volta e porteira de madeira na entrada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO


def construir():
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((0.45, 1.75, 0.01), (0.3, -1.05, PISO), 'terra')                                 # caminho
    L.caixa((1.1, 0.45, 0.01), (0.3, -0.12, PISO), 'terra')                                  # terreiro

    # Casa sede com varanda em volta
    hx, hy, w, d, h = -0.45, 0.6, 1.3, 0.9, 0.52
    L.caixa((w + 0.5, d + 0.5, 0.06), (hx, hy, PISO), 'telhado_vermelho')                    # piso da varanda
    L.caixa((w, d, h), (hx, hy, PISO + 0.06), 'parede', chanfro=0.02)
    L.caixa((w + 0.01, d + 0.01, 0.1), (hx, hy, PISO + 0.06), 'creme')                       # barrado
    for (dx, dy) in ((-1, -1), (1, -1), (1, 1), (-1, 1), (0, -1), (0, 1)):
        L.caixa((0.05, 0.05, h), (hx + dx * (w / 2 + 0.2), hy + dy * (d / 2 + 0.2), PISO + 0.06), 'madeira')
    for s in (-1, 1):                                                                        # guarda-corpo
        L.caixa((w / 2 - 0.05, 0.03, 0.03), (hx + s * (w / 4 + 0.15), hy - d / 2 - 0.2, PISO + 0.24), 'madeira')
    L.telhado4(w + 0.4, d + 0.4, 0.42, (hx, hy, PISO + 0.06 + h), 'telhado_vermelho', beiral=0.08)
    L.placa(0.2, 0.36, (hx + 0.05, hy - d / 2, PISO + 0.42), 'madeira_escura', 'frente')
    for x in (hx - 0.38, hx + 0.42):
        L.placa(0.22, 0.2, (x, hy - d / 2, PISO + 0.44), 'telhado_azul', 'frente')
        L.placa(0.16, 0.16, (x, hy - d / 2 - 0.02, PISO + 0.42), 'vidro', 'frente', espessura=0.02)
    L.placa(0.22, 0.2, (hx + w / 2, hy, PISO + 0.44), 'telhado_azul', 'direita')
    L.placa(0.22, 0.2, (hx - 0.3, hy + d / 2, PISO + 0.44), 'telhado_azul', 'tras')
    L.caixa((0.14, 0.14, 0.42), (hx - 0.4, hy + 0.3, PISO + 0.06 + h), 'parede')              # chaminé
    L.caixa((0.17, 0.17, 0.04), (hx - 0.4, hy + 0.3, PISO + 0.48 + h), 'telhado_vermelho')

    # Poço com telhadinho e sarilho
    px, py = 1.15, 0.05
    L.cilindro(0.17, 0.16, (px, py, PISO), 'pedra', lados=6)
    L.cilindro(0.13, 0.005, (px, py, PISO + 0.16), 'agua_funda', lados=6)
    for dx in (-0.17, 0.17):
        L.caixa((0.035, 0.035, 0.36), (px + dx, py, PISO + 0.12), 'madeira_escura')
    L.telhado(0.44, 0.3, 0.1, (px, py, PISO + 0.48), 'telhado_vermelho', beiral=0.03, eixo='X')
    L.cilindro(0.03, 0.34, (px - 0.17, py, PISO + 0.38), 'madeira', lados=5, rot=(0, 90, 0))
    L.caixa((0.06, 0.06, 0.07), (px + 0.03, py, PISO + 0.26), 'madeira')                     # balde

    # Galinheiro com cercadinho de tela e galinhas
    gx, gy = 1.3, -1.25
    for dx in (-0.18, 0.18):
        L.caixa((0.03, 0.03, 0.1), (gx + dx, gy + 0.25, PISO), 'madeira_escura')
    L.caixa((0.45, 0.36, 0.26), (gx, gy + 0.25, PISO + 0.1), 'madeira')
    L.telhado(0.45, 0.36, 0.12, (gx, gy + 0.25, PISO + 0.36), 'telhado_vermelho', beiral=0.05, eixo='X')
    L.placa(0.1, 0.1, (gx - 0.1, gy + 0.07, PISO + 0.26), 'escuro', 'frente')
    L.caixa((0.06, 0.22, 0.02), (gx - 0.1, gy - 0.02, PISO + 0.06), 'madeira_escura', rot=(25, 0, 0))   # rampa
    A.cerca([(gx - 0.45, gy + 0.08), (gx - 0.45, gy - 0.4), (gx + 0.45, gy - 0.4), (gx + 0.45, gy + 0.08)],
            alt=0.16, postes=1, fios=2, fio_cor='metal')
    for (x, y, cor) in ((gx - 0.2, gy - 0.18, 'parede'), (gx + 0.12, gy - 0.25, 'laranja'),
                        (gx + 0.25, gy - 0.05, 'parede')):
        L.caixa((0.06, 0.09, 0.06), (x, y, PISO), cor)
        L.caixa((0.03, 0.03, 0.04), (x, y - 0.05, PISO + 0.05), 'vermelho')

    # Horta: dois canteiros elevados
    for i, x in enumerate((-1.45, -0.95)):
        L.caixa((0.36, 0.75, 0.07), (x, -1.1, PISO), 'madeira')
        L.caixa((0.32, 0.71, 0.01), (x, -1.1, PISO + 0.07), 'terra')
        for j in range(4):
            cor = ('folha', 'verde', 'verde_escuro')[(i + j) % 3]
            L.cone(0.06, 0.09 + 0.03 * (j % 2), (x, -1.38 + j * 0.19, PISO + 0.08), cor, lados=4)

    # Pomar ao fundo à direita e a mangueira grande à esquerda
    for (x, y, fruta) in ((0.85, 1.0, 'laranja'), (1.5, 1.0, 'flor_amarela'), (0.85, 1.6, 'flor_amarela'),
                          (1.5, 1.6, 'laranja')):
        A.fruteira((x, y, PISO), 0.6, 'verde_escuro' if fruta == 'laranja' else 'verde', fruta)
    A.arvore((-1.55, 1.5, PISO), 1.0, 'verde_escuro')

    # Cerca de arame em volta e porteira na entrada
    m = 1.92
    A.cerca([(0.0, -m), (-m, -m), (-m, m), (m, m), (m, -m), (0.6, -m)], alt=0.2, postes=2, fios=2,
            fio_cor='metal_escuro')
    A.porteira((0.3, -m), larg=0.6, alt=0.2)

    A.moita((-1.75, -0.2, PISO), 0.12, 'folha')


L.principal(__file__, construir)
