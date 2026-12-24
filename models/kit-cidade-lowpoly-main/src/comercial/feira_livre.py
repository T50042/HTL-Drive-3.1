"""Feira livre (2×2): rua fechada com duas fileiras de barracas de lona colorida (quatro águas e duas águas),
bancas com caixotes de frutas e verduras, uma kombi de feirante com a tampa traseira aberta, banca de chão
com guarda-sol, calçadas com árvores e poste."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402

PISO = 0.08


def barraca(xc, yc, s, lona, frutas, quatro_aguas=True, comp=1.0, fundo=0.56):
    """Barraca de feira com a frente virada para +X (s = 1) ou -X (s = -1): banca, caixotes, varas e lona."""
    xf = xc + s * (fundo / 2 + 0.1)            # beirada da banca (passa um pouco da lona, lado do corredor)
    # Banca forrada (bancada com toalha) e o feirante guarda caixotes atrás
    L.caixa((0.3, comp - 0.1, 0.2), (xf - s * 0.17, yc, PISO), 'madeira_escura')
    L.caixa((0.32, comp - 0.08, 0.02), (xf - s * 0.17, yc, PISO + 0.2), 'madeira')
    n = len(frutas)
    for i, cor in enumerate(frutas):
        y = yc - (comp - 0.2) / 2 + (comp - 0.2) * (i + 0.5) / n
        L.caixa((0.24, (comp - 0.2) / n - 0.04, 0.045), (xf - s * 0.16, y, PISO + 0.22), cor)    # monte de fruta
    L.caixa((0.14, 0.2, 0.12), (xc - s * 0.18, yc + 0.25, PISO), 'madeira')
    # Varas (canos de ferro) e lona
    alt = 0.56
    for dx in (-fundo / 2 + 0.02, fundo / 2 - 0.02):
        for dy in (-comp / 2 + 0.03, comp / 2 - 0.03):
            L.cilindro(0.012, alt, (xc + dx, yc + dy, PISO), 'metal_escuro', lados=3)
    if quatro_aguas:
        L.telhado4(fundo, comp, 0.16, (xc, yc, PISO + alt), lona, beiral=0.05)
    else:
        L.telhado(fundo, comp, 0.16, (xc, yc, PISO + alt), lona, beiral=0.05, eixo='Y')
    L.caixa((0.02, comp + 0.1, 0.07), (xc + s * (fundo / 2 + 0.05), yc, PISO + alt - 0.07), lona)   # aba da frente


def kombi(x, y, cor='telhado_azul'):
    """Kombi de feirante de duas cores (frente para -Y) com a tampa traseira levantada."""
    larg, comp = 0.42, 0.86
    L.caixa((larg, comp, 0.2), (x, y, PISO + 0.07), cor)
    L.caixa((larg, comp - 0.04, 0.18), (x, y + 0.01, PISO + 0.27), 'parede', chanfro=0.03)
    y0, y1 = y - comp / 2, y + comp / 2
    L.caixa((larg - 0.08, 0.012, 0.11), (x, y0 - 0.004, PISO + 0.31), 'vidro')                # para-brisa
    L.prisma([(-0.1, 0.07), (0.1, 0.07), (0, 0)], 0.014, (x, y0 - 0.005, PISO + 0.17), cor, eixo='Y',
             rot=(0, 0, 0))                                                                    # o "V" da frente
    for sx in (-1, 1):
        L.caixa((0.012, comp - 0.25, 0.1), (x + sx * (larg / 2 + 0.002), y + 0.06, PISO + 0.31), 'vidro')
        L.caixa((0.05, 0.012, 0.03), (x + sx * 0.14, y0 - 0.006, PISO + 0.12), 'flor_amarela')  # faróis
        for yy in (y0 + 0.17, y1 - 0.15):
            L.cilindro(0.075, 0.05, (x + sx * 0.185 - (0.05 if sx < 0 else 0), yy, PISO + 0.075), 'escuro', lados=6,
                       rot=(0, 90, 0))
    L.caixa((larg + 0.01, 0.035, 0.04), (x, y0 + 0.01, PISO + 0.06), 'escuro')
    # tampa traseira levantada e caixotes no porta-malas
    L.caixa((larg - 0.04, 0.22, 0.015), (x, y1 + 0.1, PISO + 0.44), 'parede', rot=(-15, 0, 0))
    C.caixote(x, y1 - 0.08, PISO + 0.27, 'laranja', larg=0.16, prof=0.1, alt=0.04)


def construir():
    L.caixa((3.9, 3.9, 0.08), (0, 0, 0), 'concreto', chanfro=0.02)
    # Rua (asfalto) com meio-fio, calçadas dos dois lados
    L.caixa((2.9, 3.9, 0.006), (0, 0, PISO), 'asfalto')
    for x in (-1.47, 1.47):
        L.caixa((0.06, 3.9, 0.03), (x, 0, PISO), 'concreto_escuro')
    # Fileira da esquerda (frente para +X) e da direita (frente para -X)
    fr = [('vermelho', 'laranja', 'amarelo'), ('verde', 'folha', 'verde_escuro'), ('vermelho', 'flor_amarela', 'roxo'),
          ('laranja', 'verde', 'vermelho'), ('amarelo', 'folha', 'laranja')]
    barraca(-0.85, -1.25, 1, 'laranja', fr[0], True)
    barraca(-0.85, 0.0, 1, 'telhado_azul', fr[1], False)
    barraca(-0.85, 1.25, 1, 'amarelo', fr[2], True)
    barraca(0.85, -1.25, -1, 'vermelho', fr[3], False)
    barraca(0.85, 0.0, -1, 'verde', fr[4], True)
    # Kombi do feirante estacionada atrás da última barraca
    kombi(0.95, 1.3)
    # Banca de chão com lona azul, caixotes e guarda-sol listrado
    L.caixa((0.5, 0.42, 0.008), (0.15, 1.35, PISO + 0.006), 'telhado_azul')
    for i, cor in enumerate(('verde', 'vermelho', 'amarelo', 'folha')):
        C.caixote(0.03 + (i % 2) * 0.24, 1.25 + (i // 2) * 0.2, PISO + 0.014, cor, larg=0.18, prof=0.14, alt=0.05)
    C.guarda_sol(-0.1, 1.55, PISO, r=0.3, alt=0.52, cor='vermelho')
    C.guarda_sol(0.1, -0.62, PISO, r=0.26, alt=0.5, cor='flor_amarela')
    for i, cor in enumerate(('laranja', 'verde')):
        C.caixote(0.0 + i * 0.2, -0.7, PISO + 0.006, cor, larg=0.16, prof=0.12, alt=0.05)
    # Carrinho de mão e caixotes vazios empilhados no corredor
    L.caixa((0.18, 0.12, 0.06), (-0.2, -1.6, PISO + 0.05), 'madeira')
    L.caixa((0.18, 0.12, 0.06), (-0.2, -1.6, PISO + 0.11), 'madeira')
    L.caixa((0.16, 0.24, 0.06), (0.25, 0.45, PISO + 0.06), 'metal', rot=(0, 0, 10))
    L.cilindro(0.04, 0.025, (0.23, 0.31, PISO + 0.04), 'escuro', lados=6, rot=(0, 90, 0))
    # Calçadas: árvores e poste
    for (x, y) in ((-1.72, -1.1), (-1.72, 1.2), (1.72, -0.4)):
        L.arvore((x, y, PISO), 0.75, 'verde' if y < 1 else 'verde_escuro')
    L.cilindro(0.03, 1.1, (1.72, 1.4, PISO), 'metal_escuro', lados=5)
    L.caixa((0.3, 0.05, 0.04), (1.6, 1.4, PISO + 1.08), 'metal_escuro')
    L.caixa((0.1, 0.07, 0.03), (1.47, 1.4, PISO + 1.05), 'flor_amarela')


L.principal(__file__, construir)
