"""Curral e Leiteria (2×2): curral de chão batido cercado de madeira com porteira, vacas holandesas malhadas,
cocho coberto com silagem e bebedouro de água limpa; ao fundo, a sala de ordenha de telhado de telha com o
tanque de leite de inox resfriado ao lado, e o silo-trincheira de silagem coberto de lona."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO


def construir():
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((2.3, 2.75, 0.012), (-0.75, -0.55, PISO), 'terra')                               # chão do curral

    # Cerca de madeira do curral (frente, lados) e porteira à direita
    A.cerca([(-1.85, 0.75), (-1.85, -1.85), (0.35, -1.85), (0.35, -0.35)], alt=0.22, postes=3)
    A.cerca([(0.35, 0.25), (0.35, 0.75)], alt=0.22, postes=1)
    A.porteira((0.35, -0.05), larg=0.6, giro=90, alt=0.22)

    # Cocho coberto ao longo da cerca da esquerda: silagem verde no cocho e telhado de uma água
    kx = -1.62
    L.caixa((0.24, 1.6, 0.12), (kx, -0.55, PISO), 'concreto')
    L.caixa((0.18, 1.54, 0.01), (kx, -0.55, PISO + 0.12), 'verde')
    for y in (-1.3, 0.2):
        L.caixa((0.04, 0.04, 0.5), (kx - 0.12, y, PISO), 'madeira_escura')
        L.caixa((0.04, 0.04, 0.42), (kx + 0.12, y, PISO), 'madeira_escura')
    L.caixa((0.42, 1.75, 0.03), (kx, -0.55, PISO + 0.43), 'telhado_vermelho', rot=(0, 12, 0))

    # Bebedouro redondo de concreto com água limpa
    L.cilindro(0.2, 0.14, (-0.05, -1.45, PISO), 'concreto', lados=8)
    L.cilindro(0.17, 0.006, (-0.05, -1.45, PISO + 0.14), 'agua', lados=8)
    L.cano((-0.05, -1.25, PISO + 0.1), (-0.05, -1.25, PISO + 0.02), 0.015, 'cano', lados=4)
    L.cano((-0.05, -1.25, PISO + 0.02), (0.6, -1.25, PISO + 0.02), 0.015, 'cano', lados=4)

    # Vacas no curral
    A.vaca((-0.55, -1.2), giro=200)
    A.vaca((-1.3, -0.6), giro=-80)
    A.vaca((-0.2, -0.25), giro=150, malhada=False)

    # Sala de ordenha ao fundo: paredes brancas, faixa azul, porta larga de entrada das vacas
    ox, oy, w, d, h = -0.75, 1.3, 2.1, 0.95, 0.5
    L.caixa((w, d, h), (ox, oy, PISO), 'parede', chanfro=0.02)
    L.caixa((w + 0.01, d + 0.01, 0.08), (ox, oy, PISO + 0.06), 'telhado_azul')
    L.telhado(w, d, 0.24, (ox, oy, PISO + h), 'telhado_vermelho', beiral=0.1, eixo='X')
    L.placa(0.42, 0.36, (ox - 0.45, oy - d / 2, PISO + 0.36), 'escuro', 'frente')               # entrada
    L.janelas('frente', oy - d / 2, PISO + 0.34, ox + 0.0, ox + 0.9, 2, 0.24, 0.14, cor='vidro')
    L.janelas('tras', oy + d / 2, PISO + 0.34, ox - 0.9, ox + 0.9, 3, 0.24, 0.14, cor='vidro')
    L.caixa((0.5, 0.5, 0.42), (0.6, 1.45, PISO), 'creme')                     # sala do leite
    L.telhado(0.5, 0.5, 0.14, (0.6, 1.45, PISO + 0.42), 'telhado_vermelho', beiral=0.06, eixo='Y')
    L.placa(0.16, 0.3, (0.6, 1.2, PISO + 0.3), 'madeira', 'frente')
    # Tanque de leite de inox deitado, em pés curtos
    L.caixa((0.5, 0.36, 0.03), (1.2, 1.35, PISO), 'concreto')
    for dx in (-0.15, 0.15):
        L.caixa((0.04, 0.2, 0.1), (1.2 + dx, 1.35, PISO + 0.03), 'metal_escuro')
    L.cilindro(0.15, 0.5, (0.95, 1.35, PISO + 0.26), 'metal', lados=8, rot=(0, 90, 0))
    L.cilindro(0.04, 0.05, (1.2, 1.35, PISO + 0.4), 'metal_escuro', lados=6)
    L.cano((0.85, 1.4, PISO + 0.3), (0.95, 1.4, PISO + 0.3), 0.02, 'metal', lados=4)

    # Silo-trincheira de silagem coberto de lona preta, com pneus por cima
    sx, sy = 1.3, -0.55
    for dx in (-0.36, 0.36):
        L.caixa((0.08, 1.5, 0.2), (sx + dx, sy, PISO), 'concreto')
    L.prisma([(-0.32, 0), (0.32, 0), (0.18, 0.2), (-0.18, 0.2)], 1.3, (sx, sy + 0.08, PISO), 'escuro', eixo='Y')
    L.caixa((0.6, 0.12, 0.12), (sx, sy - 0.62, PISO), 'verde')                                 # frente aberta
    for y in (-0.2, 0.3):
        L.caixa((0.14, 0.14, 0.03), (sx, sy + y, PISO + 0.2), 'asfalto', rot=(0, 0, 45))

    A.arvore((1.6, 0.6, PISO), 0.85, 'verde_escuro')
    A.arvore((-1.7, 1.8, PISO), 0.6, 'verde')
    A.arvore((1.0, -1.65, PISO), 0.7, 'verde_escuro')
    A.moita((1.8, -1.8, PISO), 0.13, 'verde')


L.principal(__file__, construir)
