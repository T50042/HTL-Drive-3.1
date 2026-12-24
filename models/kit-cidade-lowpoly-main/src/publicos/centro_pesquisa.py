"""Centro de Pesquisa (2×2): laboratórios creme com telhado em shed terracota (dentes com vidro virado para a
frente) ligados por passarela de vidro, torre de observatório com cúpula aberta e telescópio, radiotelescópio de
prato inclinado e estacionamento coberto por painéis solares."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def laboratorio(cx, cy, w, d, h, piso, dentes):
    """Bloco creme com janelas em fita, brises de madeira e telhado em shed (cumeeiras ao longo de X)."""
    L.caixa((w, d, h), (cx, cy, piso), 'creme', chanfro=0.03)
    frente, direita = cy - d / 2, cx + w / 2
    L.caixa((w + 0.02, 0.04, 0.2), (cx, frente - 0.005, piso + h * 0.5), 'vidro')
    L.caixa((0.04, d - 0.3, 0.2), (direita + 0.005, cy, piso + h * 0.5), 'vidro')
    for i in range(int(w / 0.3)):
        x = cx - w / 2 + 0.15 + i * 0.3
        L.caixa((0.04, 0.06, 0.3), (x, frente - 0.03, piso + h * 0.5 - 0.05), 'madeira')
    L.caixa((w + 0.06, d + 0.06, 0.05), (cx, cy, piso + h), 'concreto_escuro')
    t = d / dentes
    z = piso + h + 0.05
    for i in range(dentes):
        y0 = cy - d / 2 + i * t
        # dente: face vertical de vidro na frente, água inclinada caindo para o fundo
        L.prisma([(0, 0), (t, 0), (0, 0.3)], w, (cx, y0, z), 'telhado_vermelho', eixo='X')
        L.caixa((w - 0.04, 0.025, 0.22), (cx, y0 - 0.012, z + 0.02), 'vidro')
    return frente


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    L.caixa((3.7, 3.1, 0.05), (0, 0.3, piso), 'piso')
    piso += 0.05
    # Laboratórios em shed: principal (fundo) e baixo (direita), com passarela de vidro
    frente = laboratorio(-0.55, 1.05, 2.3, 1.2, 0.85, piso, 3)
    laboratorio(1.25, 0.05, 1.1, 1.5, 0.6, piso, 3)
    L.caixa((0.5, 0.32, 0.22), (0.5, 0.75, piso + 0.36), 'vidro_escuro', chanfro=0.01)
    L.caixa((0.54, 0.36, 0.04), (0.5, 0.75, piso + 0.58), 'concreto_escuro')
    # Entrada com marquise
    L.placa(0.36, 0.36, (-0.2, frente, piso + 0.19), 'vidro_escuro', 'frente')
    L.caixa((0.7, 0.34, 0.04), (-0.2, frente - 0.17, piso + 0.4), 'telhado_vermelho', chanfro=0.01)
    # Torre do observatório (frente à esquerda): cilindro branco, cúpula com fenda e telescópio
    ox, oy, oh = -1.45, -0.25, 1.05
    L.cilindro(0.4, oh, (ox, oy, piso), 'parede', lados=12, chanfro=0.01)
    L.cilindro(0.43, 0.05, (ox, oy, piso + oh), 'concreto_escuro', lados=12)
    L.placa(0.2, 0.34, (ox, oy - 0.39, piso + 0.18), 'madeira_escura', 'frente')
    L.placa(0.14, 0.14, (ox + 0.2, oy - 0.34, piso + 0.7), 'vidro', 'frente')
    L.cupula(0.42, (ox, oy, piso + oh + 0.05), 'metal', lados=12, aneis=3)
    L.caixa((0.14, 0.46, 0.32), (ox, oy - 0.12, piso + oh + 0.12), 'escuro', rot=(-30, 0, 0))  # fenda aberta
    L.cano((ox, oy - 0.08, piso + oh + 0.15), (ox, oy - 0.42, piso + oh + 0.36), 0.045, 'metal_escuro', lados=6)
    # Radiotelescópio (frente à direita): pedestal, garfo e prato inclinado para o céu
    rx, ry = 1.15, -1.2
    L.caixa((0.36, 0.36, 0.08), (rx, ry, piso), 'concreto_escuro')
    L.cilindro(0.09, 0.5, (rx, ry, piso + 0.08), 'parede', lados=8)
    for dx in (-0.2, 0.2):
        L.caixa((0.05, 0.08, 0.22), (rx + dx, ry, piso + 0.52), 'metal_escuro')
    L.caixa((0.45, 0.1, 0.06), (rx, ry, piso + 0.52), 'metal_escuro')
    prato = L.cupula(1.0, (0, 0, 0), 'parede', lados=12, aneis=2, nome='prato')
    prato.scale = (0.55, 0.55, 0.22)
    prato.rotation_euler = (math.radians(215), 0, 0)
    pz = piso + 0.74
    prato.location = (rx, ry, pz)
    n = (0, -math.sin(math.radians(35)), math.cos(math.radians(35)))
    L.cano((rx, ry, pz), (rx, ry + n[1] * 0.42, pz + n[2] * 0.42), 0.015, 'metal_escuro', lados=4)
    L.cilindro(0.05, 0.08, (rx, ry + n[1] * 0.42, pz + n[2] * 0.42 - 0.04), 'metal_escuro', lados=6)
    # Estacionamento coberto por painéis solares
    L.caixa((1.7, 0.85, 0.008), (-0.8, -1.4, piso), 'asfalto')
    for x in (-1.5, -0.1):
        L.cano((x, -1.15, piso), (x, -1.15, piso + 0.5), 0.025, 'metal_escuro', lados=4)
    L.caixa((1.75, 0.7, 0.03), (-0.8, -1.38, piso + 0.5), 'painel_solar', rot=(-12, 0, 0))
    L.caixa((1.8, 0.06, 0.04), (-0.8, -1.15, piso + 0.48), 'metal_escuro')
    for i, cor in enumerate(('vermelho', 'telhado_azul')):
        x = -1.2 + i * 0.6
        L.caixa((0.28, 0.5, 0.12), (x, -1.45, piso + 0.04), cor, chanfro=0.02)
        L.caixa((0.24, 0.28, 0.1), (x, -1.43, piso + 0.16), 'vidro_escuro', chanfro=0.015)
    L.arvore((0.35, -1.5, piso), 0.75, 'verde')
    L.arvore((1.7, 1.55, piso), 0.7, 'verde_escuro', tipo='pinheiro')
    L.arbusto((-1.75, 0.55, piso), 0.14, 'folha')
    L.arbusto((0.4, 0.2, piso), 0.12, 'verde')


L.principal(__file__, construir)
