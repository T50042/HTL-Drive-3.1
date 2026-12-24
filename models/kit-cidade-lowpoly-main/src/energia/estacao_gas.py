"""Base de Gás (2×2): base de armazenamento e distribuição de gás com duas esferas brancas sobre pernas, dois
tanques horizontais deitados em berços, tubulações amarelas (a cor do gás) ligando tudo ao duto que segue para
a cidade e a casa de controle — o gás guardado aqui chega às casas e indústrias pelos canos."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _infra as I  # noqa: E402

PISO = 0.08
ZD = PISO + 0.1  # altura do duto principal, sobre os dormentes


def esfera_gas(x, y, r=0.62):
    """Esfera de armazenamento: casco branco, pernas em volta do equador, escada e plataforma no topo."""
    zc = PISO + 0.5 + r
    I.esfera_uv(r, (x, y, zc), 'parede', gomos=10, aneis=6)
    for i in range(6):
        a = math.radians(30 + 60 * i)
        px, py = x + 0.93 * r * math.cos(a), y + 0.93 * r * math.sin(a)
        L.cano((px, py, PISO), (px, py, zc), 0.035, 'metal_escuro', lados=3)
        L.caixa((0.1, 0.1, 0.04), (px, py, PISO), 'concreto')
    L.cilindro(0.17, 0.04, (x, y, zc + r - 0.03), 'metal_escuro', lados=6)        # plataforma
    L.cano((x + r * 0.95, y - 0.35, PISO), (x + 0.16, y - 0.06, zc + r), 0.02, 'amarelo', lados=3)  # escada
    # Bocal de baixo, descendo até o duto principal
    L.cano((x, y, zc - r + 0.05), (x, y, ZD), 0.05, 'amarelo')
    L.cano((x, y, ZD), (x, 0.0, ZD), 0.05, 'amarelo')
    L.cilindro(0.08, 0.05, (x, y, ZD + 0.18), 'vermelho', lados=6)                 # válvula


def tanque_deitado(xc, y, comp=1.2, r=0.19):
    """Tanque horizontal (cilindro deitado em X com tampos abaulados) sobre dois berços de concreto."""
    z = PISO + 0.08 + r
    for dx in (-0.35, 0.35):
        L.caixa((0.12, 0.32, 0.12), (xc + dx * comp / 1.2, y, PISO), 'concreto')
    L.cilindro(r, comp, (xc - comp / 2, y, z), 'parede', lados=8, rot=(0, 90, 0))
    L.cilindro(r, 0.1, (xc + comp / 2, y, z), 'parede', lados=8, r_topo=r * 0.5, rot=(0, 90, 0))
    L.cilindro(r, 0.1, (xc - comp / 2, y, z), 'parede', lados=8, r_topo=r * 0.5, rot=(0, -90, 0))
    L.cilindro(r + 0.005, 0.06, (xc - 0.05, y, z), 'amarelo', lados=8, rot=(0, 90, 0))  # faixa
    return z + r


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((3.7, 3.5, 0.02), (0, 0.15, 0.06), 'concreto')
    L.caixa((4.0, 0.3, 0.02), (0, -1.85, 0.06), 'concreto_escuro')               # calçada

    # Duto principal amarelo sobre dormentes, saindo pela direita para a cidade
    L.cano((-1.0, 0.0, ZD), (2.0, 0.0, ZD), 0.06, 'amarelo')
    for x in (-0.25, 1.25):
        L.caixa((0.08, 0.22, 0.06), (x, 0.0, PISO), 'concreto_escuro')
    L.cilindro(0.1, 0.05, (1.75, 0.0, ZD), 'vermelho', lados=6, rot=(0, 90, 0))   # válvula de bloqueio

    esfera_gas(-1.0, 0.95)
    esfera_gas(0.55, 0.95)

    # Tanques horizontais e a linha que os liga ao duto
    for (y, xs) in ((-0.42, 1.0), (-0.95, 1.1)):
        topo = tanque_deitado(0.9, y)
        L.cano((xs, y, topo), (xs, y, topo + 0.12), 0.035, 'amarelo', lados=5)
        L.cano((xs, y, topo + 0.12), (1.6, y, topo + 0.12), 0.035, 'amarelo', lados=5)
    L.cano((1.6, -0.95, PISO + 0.58), (1.6, 0.0, PISO + 0.58), 0.04, 'amarelo', lados=5)
    L.cano((1.6, 0.0, PISO + 0.58), (1.6, 0.0, ZD), 0.04, 'amarelo', lados=5)
    # Respiro (vent) alto com chapéu
    L.cano((0.15, -0.2, PISO), (0.15, -0.2, PISO + 1.0), 0.03, 'metal_escuro', lados=5)
    L.cilindro(0.06, 0.04, (0.15, -0.2, PISO + 1.0), 'vermelho', lados=5)

    # Casa de controle (frente-esquerda)
    cx, cy, w, d, h = -1.15, -0.75, 0.95, 0.7, 0.55
    L.caixa((w, d, h), (cx, cy, PISO), 'parede', chanfro=0.02)
    L.caixa((w + 0.06, d + 0.06, 0.06), (cx, cy, PISO), 'concreto_escuro')
    L.caixa((w + 0.01, d + 0.01, 0.08), (cx, cy, PISO + 0.43), 'amarelo')
    L.telhado(w, d, 0.2, (cx, cy, PISO + h), 'telhado_azul', beiral=0.06, eixo='X')
    L.placa(0.2, 0.32, (cx - 0.25, cy - d / 2, PISO + 0.34), 'escuro', 'frente')
    L.janelas('frente', cy - d / 2, PISO + 0.28, cx - 0.05, cx + 0.45, 2, 0.18, 0.14)
    L.placa(0.28, 0.14, (cx + w / 2, cy, PISO + 0.28), 'vidro', 'direita')

    # Cerca, portão e verde
    L.cerca(-1.9, -1.62, 1.9, 1.92, alt=0.28, cor='metal')
    L.caixa((0.6, 0.03, 0.04), (0.5, -1.64, 0.26), 'amarelo')                    # portão
    L.arvore((-1.75, -1.82, 0.06), 0.45, 'verde_escuro')
    for (x, r) in ((1.55, 0.13),):
        L.arbusto((x, -1.8, 0.06), r, 'verde')


L.principal(__file__, construir)
