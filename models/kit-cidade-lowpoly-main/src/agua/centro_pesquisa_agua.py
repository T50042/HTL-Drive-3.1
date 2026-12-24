"""Centro de Pesquisas Hídricas (3×3): laboratório de concreto e madeira com telhado borboleta que junta a chuva
numa cisterna azul, estufa de vidro de plantas aquáticas, canal de ondas comprido com pá geradora, tanques de
experimento com águas de cores diferentes e estação meteorológica."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.caixa((6.0, 6.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((5.4, 3.3, 0.04), (0, -1.15, 0.08), 'piso')   # pátio dos experimentos
    piso = 0.12

    # 1) Laboratório comprido (fundo): concreto, faixa de vidro com brises de madeira e faixa turquesa
    bx, by, w, d, h = -0.6, 1.6, 4.2, 1.9, 1.05
    L.caixa((w, d, h), (bx, by, piso), 'concreto', chanfro=0.04)
    frente, direita = by - d / 2, bx + w / 2
    L.placa(w - 0.3, 0.42, (bx, frente, piso + 0.72), 'vidro', 'frente')
    for i in range(7):
        L.caixa((0.06, 0.08, 0.46), (bx - 1.5 + i * 0.5, frente - 0.04, piso + 0.5), 'madeira')
    L.placa(w + 0.02, 0.1, (bx, frente - 0.01, piso + 0.38), 'agua', 'frente', espessura=0.05)
    L.placa(0.7, 0.32, (bx - 1.1, frente, piso + 0.16), 'vidro_escuro', 'frente')               # entrada
    L.caixa((1.0, 0.5, 0.05), (bx - 1.1, frente - 0.25, piso + 0.34), 'madeira', chanfro=0.01)  # marquise
    L.placa(d - 0.5, 0.3, (direita, by, piso + 0.65), 'vidro', 'direita')
    # Telhado borboleta (em V): as duas águas descem para a calha do meio
    z = piso + h
    p = d / 2 + 0.12
    L.prisma([(-p, 0), (0, 0), (-p, 0.55)], w - 0.02, (bx, by, z), 'concreto')                 # oitões
    L.prisma([(0, 0), (p, 0), (p, 0.55)], w - 0.02, (bx, by, z), 'concreto')
    L.prisma([(-p, 0.55), (0, 0.0), (0, 0.06), (-p, 0.61)], w + 0.16, (bx, by, z), 'telhado_verde', eixo='X')
    L.prisma([(0, 0.0), (p, 0.55), (p, 0.61), (0, 0.06)], w + 0.16, (bx, by, z), 'telhado_verde', eixo='X')
    L.caixa((w + 0.3, 0.14, 0.06), (bx + 0.07, by, z + 0.02), 'metal_escuro')                     # calha
    # Cisterna azul que recebe a chuva da calha
    cx, cy = 2.05, 1.6
    L.cano((direita + 0.15, by, z + 0.05), (cx, cy, z + 0.05), 0.05, 'cano', lados=6)
    L.cilindro(0.45, 1.05, (cx, cy, piso), 'cano', lados=12)
    L.cilindro(0.47, 0.06, (cx, cy, piso + 1.05), 'parede', lados=10)
    L.cilindro(0.47, 0.06, (cx, cy, piso + 0.45), 'parede', lados=10)
    L.cano((cx - 0.3, cy - 0.33, piso + 0.15), (cx - 0.3, cy - 0.75, piso + 0.15), 0.04, 'metal', lados=6)
    L.cilindro(0.06, 0.04, (cx - 0.3, cy - 0.75, piso + 0.15), 'vermelho', lados=6, rot=(90, 0, 0))  # registro

    # 2) Estufa de plantas aquáticas (direita, à frente da cisterna): vidro com estrutura e caixas de plantas
    ex, ey, ew, ed, eh = 1.95, -0.05, 1.3, 1.1, 0.5
    L.caixa((ew + 0.06, ed + 0.06, 0.08), (ex, ey, piso), 'concreto_escuro')
    L.caixa((ew, ed, eh), (ex, ey, piso + 0.08), 'vidro')
    L.telhado(ew, ed, 0.38, (ex, ey, piso + 0.08 + eh), 'vidro', beiral=0.03, eixo='Y')
    for i in range(3):
        x = ex - ew / 2 + 0.05 + i * (ew - 0.1) / 2
        L.caixa((0.035, ed + 0.04, 0.035), (x, ey, piso + 0.08 + eh), 'parede')
        L.caixa((0.035, 0.035, eh), (x, ey - ed / 2 - 0.01, piso + 0.08), 'parede')
    L.prisma([(-ew / 2 - 0.03, 0), (ew / 2 + 0.03, 0), (0, 0.4)], 0.04, (ex, ey - ed / 2 - 0.01, piso + 0.08 + eh),
             'parede', eixo='Y')
    L.placa(0.3, 0.36, (ex, ey - ed / 2 - 0.035, piso + 0.44), 'metal_escuro', 'frente')
    for (dx, cor) in ((-0.45, 'folha'), (0.42, 'verde')):
        L.caixa((0.3, 0.3, 0.1), (ex + dx, ey - ed / 2 - 0.25, piso), 'madeira')
        L.arbusto((ex + dx, ey - ed / 2 - 0.25, piso + 0.1), 0.12, cor)

    # 3) Canal de ondas: tanque comprido com parede de vidro, pá geradora amarela e espuma das ondas
    kx, ky, kl, kw = -1.0, -0.4, 3.4, 0.5
    L.tanque(kl, kw, 0.34, (kx, ky, piso), 'agua_funda', 'concreto', parede=0.06, nivel=0.08)
    L.placa(kl - 0.3, 0.2, (kx + 0.1, ky - kw / 2, piso + 0.27), 'vidro', 'frente', espessura=0.03)
    L.caixa((0.32, kw + 0.1, 0.5), (kx - kl / 2 - 0.1, ky, piso), 'amarelo', chanfro=0.02)      # pá e motor
    L.caixa((0.22, kw - 0.14, 0.04), (kx - kl / 2 + 0.12, ky, piso + 0.3), 'metal_escuro')
    for i in range(3):
        L.prisma([(-0.07, 0), (0.07, 0), (0.02, 0.05)], kw - 0.14, (kx - 0.6 + i * 0.8, ky, piso + 0.26),
                 'parede', eixo='Y')                                                                # cristas
    L.cano((kx + kl / 2 - 0.2, ky + kw / 2, piso + 0.2), (kx + kl / 2 - 0.2, frente, piso + 0.2), 0.05)

    # 4) Tanques de experimento: água limpa, turva e com plantas, cada um com sonda amarela
    for i, (cor, plantas) in enumerate((('agua', False), ('agua_suja', False), ('agua_funda', True))):
        tx, ty = -1.9 + i * 1.3, -1.95
        L.tanque(1.0, 0.9, 0.3, (tx, ty, piso), cor, 'concreto', parede=0.08, nivel=0.07)
        if plantas:
            L.arbusto((tx - 0.2, ty + 0.1, piso + 0.18), 0.13, 'folha')
            L.cone(0.08, 0.35, (tx + 0.15, ty - 0.15, piso + 0.18), 'verde', lados=5)
        L.cano((tx + 0.32, ty + 0.3, piso + 0.3), (tx + 0.32, ty + 0.3, piso + 0.62), 0.025, 'metal', lados=4)
        L.caixa((0.14, 0.08, 0.1), (tx + 0.32, ty + 0.3, piso + 0.56), 'amarelo')

    # 5) Estação meteorológica, banco e árvores
    mx, my = 2.15, -1.95
    L.caixa((0.5, 0.5, 0.03), (mx, my, piso), 'concreto_escuro')
    L.cano((mx, my, piso), (mx, my, piso + 1.5), 0.03, 'metal', lados=5)
    for (dx, dy) in ((0.14, 0), (-0.07, 0.12), (-0.07, -0.12)):
        L.cano((mx, my, piso + 1.5), (mx + dx, my + dy, piso + 1.5), 0.012, 'metal_escuro', lados=3)
        L.esfera(0.04, (mx + dx, my + dy, piso + 1.5), 'amarelo')
    L.caixa((0.22, 0.22, 0.25), (mx, my, piso + 0.8), 'parede')
    L.caixa((0.5, 0.15, 0.08), (1.2, -2.6, piso), 'madeira')
    L.arvore((2.6, 2.6, piso), 0.9, 'verde')
    L.arvore((-2.65, -2.65, piso), 0.9, 'verde_escuro', tipo='pinheiro')
    L.arvore((-2.7, 0.3, piso), 0.8, 'verde')


L.principal(__file__, construir)
