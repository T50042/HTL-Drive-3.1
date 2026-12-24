"""Ferro-Velho (2×2): depósito de sucata com pilhas de metal enferrujado, carcaças de carro empilhadas, fardos
de lata prensada, guindaste amarelo com eletroímã que gira para pegar a sucata (gira_1), galpão de chapa
ondulada e a balança na entrada, onde a sucata é pesada antes de seguir para as siderúrgicas virar aço novo."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

PISO = 0.08


def carcaca(x, y, z, cor, ang=0.0):
    """Carro velho sem rodas: lataria, cabine e vidros escuros (quebrados)."""
    L.caixa((0.4, 0.82, 0.13), (x, y, z), cor, rot=(0, 0, ang))
    a = math.radians(ang)
    perfil = [(-0.18, 0), (0.2, 0), (0.16, 0.11), (-0.1, 0.11)]
    L.prisma(perfil, 0.36, (x, y, z + 0.13), 'escuro', eixo='X', rot=(0, 0, ang))
    L.caixa((0.37, 0.24, 0.02), (x - 0.03 * math.sin(a) * 0, y + 0.03, z + 0.24), cor, rot=(0, 0, ang))


def pilha(x, y, r, h, rnd, cor='marrom'):
    """Monte de sucata: cone enferrujado com chapas, vigas e canos espetados."""
    L.cilindro(r, h, (x, y, PISO), cor, lados=6, r_topo=r * 0.2)
    for i in range(6):
        ang = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0.2, 0.8) * r
        z = PISO + h * (1 - d / r) * 0.95
        cor_p = ('metal', 'metal_escuro', 'laranja', 'telhado_azul', 'metal', 'vermelho')[i]
        L.caixa((0.16, 0.05, 0.12), (x + d * math.cos(ang), y + d * math.sin(ang), z - 0.04), cor_p,
                rot=(rnd.uniform(-35, 35), rnd.uniform(-35, 35), math.degrees(ang)))
    for i in range(3):
        ang = rnd.uniform(0, 2 * math.pi)
        p0 = (x + 0.3 * r * math.cos(ang), y + 0.3 * r * math.sin(ang), PISO + h * 0.6)
        p1 = (x + 0.9 * r * math.cos(ang + 0.4), y + 0.9 * r * math.sin(ang + 0.4), PISO + h * 0.9)
        L.cano(p0, p1, 0.022, 'metal_escuro', lados=4)


def construir():
    rnd = random.Random(11)
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((3.8, 3.55, 0.02), (0, 0.13, 0.06), 'piso')                        # pátio de terra batida
    L.caixa((4.0, 0.28, 0.02), (0, -1.86, 0.06), 'concreto')                   # calçada

    # Muro de chapa nos fundos e à esquerda; alambrado na frente e à direita
    L.caixa((3.8, 0.05, 0.42), (0, 1.88, PISO), 'metal_escuro')
    L.caixa((0.05, 3.5, 0.42), (-1.88, 0.15, PISO), 'metal_escuro')
    for i in range(7):
        L.caixa((0.06, 0.06, 0.42), (-1.6 + i * 0.55, 1.84, PISO), 'marrom')   # pilares enferrujados
    L.cerca(-1.88, -1.6, 1.88, 1.88, alt=0.3, cor='metal', postes=False)

    # Galpão de chapa ondulada (fundos à esquerda), aberto na frente com sucata guardada
    gx, gy, w, d, h = -1.1, 1.15, 1.35, 1.1, 0.72
    L.caixa((w, d, h), (gx, gy, PISO), 'metal', chanfro=0.02)
    L.telhado(w, d, 0.24, (gx, gy, PISO + h), 'metal_escuro', beiral=0.08, eixo='X')
    for i in range(6):                                                         # nervuras da chapa
        L.caixa((0.03, 0.02, h - 0.04), (gx - w / 2 + 0.12 + i * 0.22, gy - d / 2 - 0.01, PISO), 'metal_escuro')
    L.placa(0.72, 0.5, (gx - 0.12, gy - d / 2 - 0.02, PISO + 0.26), 'escuro', 'frente')
    L.caixa((0.3, 0.14, 0.12), (gx - 0.12, gy - d / 2 + 0.02, PISO), 'marrom')
    L.placa(0.3, 0.12, (gx + w / 2, gy, PISO + 0.5), 'vidro', 'direita')

    # Pilhas de sucata e fardos de lata prensada
    pilha(1.05, 0.9, 0.7, 0.55, rnd)
    pilha(0.95, -0.45, 0.5, 0.36, rnd, 'metal_escuro')
    for i, cor in enumerate(('telhado_azul', 'vermelho', 'metal', 'amarelo', 'verde_garrafa')):
        bx = -0.35 + (i % 3) * 0.27
        bz = PISO + (0.2 if i >= 3 else 0)
        L.caixa((0.24, 0.24, 0.2), (bx + (0.13 if i >= 3 else 0), 1.6, bz), cor)

    # Carcaças de carro: três empilhadas à esquerda e uma no chão
    for k, (cor, ang) in enumerate((('telhado_azul', 4), ('creme', -8), ('telhado_vermelho', 6))):
        carcaca(-1.35, -0.35, PISO + k * 0.27, cor, ang)
    carcaca(-0.55, -1.15, PISO, 'verde', 75)

    # Guindaste de esteira com eletroímã (a parte de cima gira: gira_1)
    cx, cy = 0.05, 0.35
    for s in (-1, 1):
        L.caixa((0.14, 0.7, 0.14), (cx + s * 0.2, cy, PISO), 'escuro', chanfro=0.03)
    L.caixa((0.28, 0.3, 0.06), (cx, cy, PISO + 0.14), 'metal_escuro')
    z0 = PISO + 0.2
    giram = [  # a primeira peça define o chanfro do conjunto: começa por uma sem chanfro
        L.caixa((0.5, 0.56, 0.22), (cx, cy - 0.04, z0), 'amarelo'),                           # casa de máquinas
        L.caixa((0.22, 0.22, 0.24), (cx - 0.13, cy - 0.2, z0 + 0.22), 'amarelo'),              # cabine
        L.placa(0.18, 0.13, (cx - 0.13, cy - 0.31, z0 + 0.38), 'vidro', 'frente'),
        L.caixa((0.48, 0.12, 0.18), (cx, cy + 0.26, z0 + 0.02), 'metal_escuro'),               # contrapeso
    ]
    ponta = (cx + 0.55, cy - 0.6, z0 + 1.3)                                                   # lança
    for s in (-1, 1):
        giram.append(L.cano((cx + 0.08 + s * 0.08, cy - 0.12, z0 + 0.2), ponta, 0.03, 'amarelo', lados=4))
    giram.append(L.cano((cx, cy + 0.05, z0 + 0.22), (cx + 0.1, cy + 0.05, z0 + 0.55), 0.025, 'metal_escuro', lados=4))
    giram.append(L.cano((cx + 0.1, cy + 0.05, z0 + 0.55), ponta, 0.01, 'escuro', lados=3))   # cabo de sustentação
    giram.append(L.cano(ponta, (ponta[0], ponta[1], z0 + 0.62), 0.012, 'escuro', lados=3))  # cabo do ímã
    giram.append(L.cilindro(0.2, 0.07, (ponta[0], ponta[1], z0 + 0.55), 'metal_escuro', lados=8))   # eletroímã
    giram.append(L.cilindro(0.08, 0.05, (ponta[0], ponta[1], z0 + 0.62), 'escuro', lados=6))
    giram.append(L.caixa((0.18, 0.05, 0.05), (ponta[0] + 0.02, ponta[1], z0 + 0.5), 'laranja', rot=(0, 0, 30)))
    L.animar(giram, 'gira_1', (cx, cy, z0))

    # Balança rodoviária na entrada (frente à direita) com a guarita do pesador
    L.caixa((0.62, 1.1, 0.04), (0.95, -1.2, 0.06), 'metal_escuro')
    L.caixa((0.66, 0.06, 0.05), (0.95, -0.62, 0.06), 'amarelo')
    L.caixa((0.66, 0.06, 0.05), (0.95, -1.78, 0.06), 'amarelo')
    bx, by = 1.6, -1.05
    L.caixa((0.42, 0.45, 0.42), (bx, by, PISO), 'creme', chanfro=0.02)
    L.caixa((0.52, 0.55, 0.05), (bx, by, PISO + 0.42), 'telhado_vermelho')
    L.placa(0.3, 0.14, (bx - 0.21, by, PISO + 0.32), 'vidro', 'esquerda')
    L.placa(0.16, 0.28, (bx + 0.05, by - 0.225, PISO + 0.3), 'madeira_escura', 'frente')
    L.arbusto((-1.4, -1.85, 0.06), 0.13, 'verde')
    L.arvore((-1.75, -1.75, 0.06), 0.5, 'verde_escuro')


L.principal(__file__, construir)
