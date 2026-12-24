"""Palafitas (1×1, sobre a água): duas casas de madeira em cima de estacas no rio, uma verde-água com telhado de
zinco e outra de madeira crua com telha de barro, varandinhas de tábua, passarela de tábuas ligando as casas à
margem, canoa amarrada, varal e vasos de planta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _residencial as R  # noqa: E402



def casco(x, y, meia, larg, z, h, cor):
    """Contorno de canoa visto de cima (pontuda nas duas pontas, ao longo de Y), extrudado em Z."""
    lado = []
    for i in range(7):
        t = -1 + 2 * i / 6
        lado.append((larg * (1 - t ** 2) ** 0.6, t * meia))
    perfil = lado + [(-a, b) for (a, b) in reversed(lado[1:-1])]
    perfil = [(x + a, y + b) for (a, b) in perfil]
    return L.prisma(perfil, h, (0, 0, z), cor, eixo='Z')


def estacas(x0, x1, y0, y1, z, nx=2, ny=2):
    for i in range(nx):
        for j in range(ny):
            x = x0 + (x1 - x0) * i / max(nx - 1, 1)
            y = y0 + (y1 - y0) * j / max(ny - 1, 1)
            L.cilindro(0.025, z, (x, y, 0), 'madeira_escura', lados=5)


def casa(cx, cy, larg, prof, zd, parede, telha, eixo, tabuas):
    """Casa de madeira sobre a plataforma (piso em zd): paredes, tábuas verticais, porta, janela e telhado."""
    alt = 0.42
    L.caixa((larg, prof, alt), (cx, cy, zd), parede, chanfro=0.01)
    L.telhado(larg, prof, 0.24, (cx, cy, zd + alt), telha, beiral=0.07, eixo=eixo)
    frente, direita = cy - prof / 2, cx + larg / 2
    for i in range(1, tabuas):                                   # mata-juntas na frente e na lateral
        u = cx - larg / 2 + larg * i / tabuas
        R.viga('frente', frente, (u, zd + 0.01), (u, zd + alt - 0.01), larg=0.018, esp=0.01, cor='madeira_escura')
    for i in range(1, 4):
        u = cy - prof / 2 + prof * i / 4
        R.viga('direita', direita, (u, zd + 0.01), (u, zd + alt - 0.01), larg=0.018, esp=0.01, cor='madeira_escura')
    return frente, direita, alt


def construir():
    # Rio ocupando o lote, margem de barro com capim atrás
    L.caixa((2.0, 2.0, 0.06), (0, 0, 0), 'agua')
    L.caixa((2.0, 0.42, 0.14), (0, 0.79, 0), 'terra', chanfro=0.015)
    L.caixa((2.0, 0.34, 0.03), (0, 0.83, 0.14), 'grama')
    zd = 0.3

    # Casa 1 (esquerda, na frente): verde-água, zinco, varandinha na frente
    cx, cy = -0.5, -0.2
    estacas(cx - 0.4, cx + 0.4, cy - 0.5, cy + 0.32, zd, 3, 2)
    L.caixa((0.86, 0.9, 0.035), (cx, cy - 0.09, zd - 0.035), 'madeira', chanfro=0.006)          # plataforma
    f1, d1, alt = casa(cx, cy + 0.05, 0.72, 0.56, zd, 'verde_agua', 'metal', 'X', 5)
    L.placa(0.16, 0.32, (cx + 0.15, f1, zd + 0.16), 'madeira_escura', 'frente')
    L.placa(0.18, 0.15, (cx - 0.16, f1, zd + 0.27), 'escuro', 'frente')                        # janela aberta
    L.placa(0.09, 0.17, (cx - 0.3, f1 - 0.01, zd + 0.27), 'madeira', 'frente', espessura=0.015)  # folha da janela
    L.placa(0.16, 0.14, (d1, cy + 0.05, zd + 0.26), 'escuro', 'direita')
    for x in (cx - 0.41, cx + 0.41):                                                              # guarda-corpo
        L.caixa((0.025, 0.025, 0.2), (x, cy - 0.52, zd), 'madeira_escura')
    L.caixa((0.84, 0.025, 0.025), (cx, cy - 0.52, zd + 0.18), 'madeira_escura')
    L.caixa((0.025, 0.3, 0.025), (cx - 0.41, cy - 0.38, zd + 0.18), 'madeira_escura')
    # varal com roupa na varanda
    L.cano((cx - 0.38, cy - 0.45, zd), (cx - 0.38, cy - 0.45, zd + 0.34), 0.008, 'madeira_escura', lados=4)
    L.cano((cx - 0.38, cy - 0.45, zd + 0.33), (cx - 0.05, cy - 0.45, zd + 0.33), 0.004, 'escuro', lados=3)
    for (dx, cor) in ((-0.3, 'vermelho'), (-0.18, 'amarelo'), (-0.08, 'telhado_azul')):
        L.caixa((0.07, 0.01, 0.09), (cx + dx + 0.06, cy - 0.45, zd + 0.24), cor)
    L.caixa((0.1, 0.1, 0.07), (cx + 0.32, cy - 0.42, zd), 'telhado_vermelho')                  # vaso
    L.arbusto((cx + 0.32, cy - 0.42, zd + 0.07), 0.07, 'verde')

    # Casa 2 (direita, atrás): madeira crua, telha de barro, caixa d'água
    cx2, cy2 = 0.47, 0.12
    estacas(cx2 - 0.32, cx2 + 0.32, cy2 - 0.36, cy2 + 0.3, zd + 0.04, 2, 2)
    L.caixa((0.7, 0.72, 0.035), (cx2, cy2 - 0.04, zd + 0.005), 'madeira_escura', chanfro=0.006)
    f2, d2, _ = casa(cx2, cy2 + 0.04, 0.6, 0.54, zd + 0.04, 'madeira', 'telhado_vermelho', 'Y', 4)
    L.placa(0.15, 0.32, (cx2 - 0.13, f2, zd + 0.2), 'madeira_escura', 'frente')
    L.placa(0.16, 0.14, (cx2 + 0.13, f2, zd + 0.31), 'escuro', 'frente')
    L.placa(0.17, 0.14, (d2, cy2 + 0.04, zd + 0.3), 'escuro', 'direita')
    L.placa(0.08, 0.16, (d2 + 0.005, cy2 - 0.1, zd + 0.3), 'madeira_escura', 'direita', espessura=0.015)
    L.placa(0.16, 0.14, (cx2 - 0.1, cy2 + 0.31, zd + 0.3), 'escuro', 'tras')
    L.placa(0.16, 0.14, (cx + 0.1, cy + 0.33, zd + 0.27), 'escuro', 'tras')
    R.caixa_dagua((cx2 + 0.22, cy2 + 0.42, zd), r=0.09, h=0.11)
    L.caixa((0.2, 0.18, 0.02), (cx2 + 0.22, cy2 + 0.42, zd - 0.02), 'madeira_escura')
    estacas(cx2 + 0.14, cx2 + 0.3, cy2 + 0.36, cy2 + 0.48, zd - 0.02, 2, 1)

    # Passarela de tábuas da margem até as casas
    px, w = 0.02, 0.2
    for y in (-0.55, -0.2, 0.15, 0.5):
        for s in (-1, 1):
            L.cilindro(0.02, zd - 0.01, (px + s * 0.08, y, 0), 'madeira_escura', lados=5)
    L.caixa((w, 1.3, 0.02), (px, -0.07, zd - 0.03), 'madeira')
    for i in range(7):
        L.caixa((w + 0.02, 0.025, 0.012), (px, -0.65 + i * 0.2, zd - 0.01), 'madeira_escura')
    L.caixa((w, 0.3, 0.02), (px, 0.7, 0.2), 'madeira', rot=(-22, 0, 0))                      # rampa até a margem
    # Ponta da passarela com a canoa amarrada
    L.caixa((w, 0.12, 0.02), (px, -0.78, zd - 0.03), 'madeira')
    L.cilindro(0.02, 0.06, (px + 0.08, -0.8, zd - 0.01), 'madeira_escura', lados=5)
    casco(0.5, -0.6, 0.34, 0.08, 0.04, 0.035, 'madeira_escura')
    casco(0.5, -0.6, 0.37, 0.1, 0.075, 0.035, 'vermelho')
    L.caixa((0.14, 0.03, 0.01), (0.5, -0.6, 0.1), 'madeira')
    L.cano((0.5, -0.32, 0.1), (px + 0.08, -0.79, zd + 0.04), 0.004, 'creme', lados=3)             # corda
    # Capim e árvore na margem
    L.arvore((-0.7, 0.74, 0.17), 0.75, 'verde_escuro')
    L.arbusto((0.75, 0.8, 0.17), 0.12, 'verde')
    for x in (-0.3, 0.3, 0.55):
        L.cone(0.04, 0.12, (x, 0.66, 0.17), 'cana', lados=4)


L.principal(__file__, construir)
