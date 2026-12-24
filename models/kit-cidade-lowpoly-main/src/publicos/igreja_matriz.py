"""Igreja Matriz (2×2): igreja branca de cidade do interior com frontão, duas torres sineiras com sinos e
cruzes, escadaria e adro calçado na frente com árvores, bancos e postes de luz."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def cruz(x, y, z, alt=0.3, cor='dourado'):
    """Cruz simples de duas barras (símbolo, sem texto)."""
    L.caixa((0.035, 0.035, alt), (x, y, z), cor)
    L.caixa((0.16, 0.035, 0.035), (x, y, z + alt * 0.62), cor)


def torre(x, y, piso, h):
    """Torre sineira quadrada com cornija, sineira aberta (sino na frente e do lado) e coruchéu."""
    L.caixa((0.5, 0.5, h), (x, y, piso), 'parede', chanfro=0.02)
    L.caixa((0.54, 0.54, 0.06), (x, y, piso + 1.05), 'creme')          # friso na altura da nave
    L.caixa((0.56, 0.56, 0.07), (x, y, piso + h), 'creme')             # cornija
    zs = piso + 1.32
    L.placa(0.14, 0.22, (x, y - 0.25, piso + 0.62), 'vidro', 'frente')
    L.placa(0.22, 0.34, (x, y - 0.25, zs + 0.17), 'escuro', 'frente')
    L.placa(0.22, 0.34, (x + 0.25, y, zs + 0.17), 'escuro', 'direita')
    L.cilindro(0.08, 0.12, (x, y - 0.27, zs + 0.02), 'dourado', lados=6, r_topo=0.03)   # sino
    L.cilindro(0.08, 0.12, (x + 0.27, y, zs + 0.02), 'dourado', lados=6, r_topo=0.03)
    L.cilindro(0.36, 0.42, (x, y, piso + h + 0.07), 'telhado_azul', lados=4, r_topo=0, rot=(0, 0, 45))
    cruz(x, y, piso + h + 0.47, 0.28)


def construir():
    L.caixa((4.0, 4.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((3.8, 2.0, 0.06), (0, -0.95, 0.08), 'piso')               # adro calçado
    L.caixa((3.8, 0.3, 0.06), (0, 1.75, 0.08), 'piso')                 # calçada dos fundos
    piso = 0.14

    # Nave: corpo branco com barrado creme, telhado de duas águas ao longo de Y
    ny, nd, nw, nh = 0.85, 2.0, 1.4, 1.05
    L.caixa((nw, nd, nh), (0, ny, piso), 'parede', chanfro=0.03)
    L.caixa((nw + 0.04, nd + 0.04, 0.12), (0, ny, piso), 'creme')       # barrado
    L.caixa((nw + 0.06, nd + 0.06, 0.06), (0, ny, piso + nh), 'creme')  # cornija
    L.telhado(nw, nd - 0.2, 0.55, (0, ny + 0.1, piso + nh + 0.06), 'telhado_vermelho', beiral=0.08, eixo='Y')
    L.placa(0.3, 0.42, (0, ny + nd / 2, piso + 0.62), 'vidro', 'tras')                # vitral dos fundos
    frente = ny - nd / 2
    # Janelas altas nas laterais
    L.janelas('direita', nw / 2, piso + 0.6, ny - 0.6, ny + 0.75, 4, 0.16, 0.42, 'vidro', moldura='creme')
    L.janelas('esquerda', -nw / 2, piso + 0.6, ny - 0.6, ny + 0.75, 4, 0.16, 0.42, 'vidro', moldura='creme')

    # Fachada: pilastras, porta, janelas do coro, óculo e frontão com cruz
    for x in (-0.66, 0.66):
        L.caixa((0.1, 0.06, nh), (x, frente - 0.02, piso), 'creme')
    L.placa(0.42, 0.62, (0, frente, piso + 0.21 + 0.31), 'madeira_escura', 'frente')
    L.placa(0.52, 0.06, (0, frente - 0.01, piso + 0.86), 'creme', 'frente')        # verga da porta
    for x in (-0.38, 0.38):
        L.placa(0.16, 0.3, (x, frente, piso + 0.72), 'vidro', 'frente')
    L.prisma([(-0.82, 0), (0.82, 0), (0, 0.58)], 0.1, (0, frente + 0.04, piso + nh), 'creme', eixo='Y')
    L.prisma([(-0.68, 0.05), (0.68, 0.05), (0, 0.5)], 0.06, (0, frente - 0.02, piso + nh), 'parede',
             eixo='Y')                                                                # frontão com moldura
    L.cilindro(0.12, 0.04, (0, frente - 0.02, piso + nh + 0.2), 'vidro', lados=8, rot=(90, 0, 0))  # óculo
    cruz(0, frente + 0.02, piso + nh + 0.52, 0.3)

    # Duas torres sineiras ladeando a fachada
    for x in (-0.95, 0.95):
        torre(x, frente + 0.2, piso, 1.75)

    # Sacristia baixa na lateral direita
    L.caixa((0.42, 0.8, 0.55), (0.91, ny + 0.45, piso), 'parede', chanfro=0.02)
    L.telhado(0.42, 0.8, 0.2, (0.91, ny + 0.45, piso + 0.55), 'telhado_vermelho', beiral=0.05, eixo='Y')
    L.placa(0.2, 0.32, (1.12, ny + 0.35, piso + 0.32), 'madeira_escura', 'direita')

    # Escadaria na frente da porta
    for i, (lw, ld) in enumerate(((1.6, 0.6), (1.35, 0.42), (1.1, 0.24))):
        L.caixa((lw, ld, 0.07), (0, frente - ld / 2, piso + i * 0.07), 'parede')

    # Adro: árvores, bancos, postes de luz e canteiros
    for x in (-1.45, 1.45):
        L.cilindro(0.38, 0.08, (x, -1.25, piso), 'terra', lados=8)
        L.arvore((x, -1.25, piso + 0.08), 0.95, 'verde')
        L.caixa((0.42, 0.12, 0.08), (x * 0.62, -1.5, piso), 'madeira')
        L.caixa((0.42, 0.03, 0.1), (x * 0.62, -1.44, piso + 0.08), 'madeira')
    for x in (-0.7, 0.7):
        L.cano((x, -1.0, piso), (x, -1.0, piso + 0.6), 0.018, 'metal_escuro', lados=4)
        L.caixa((0.08, 0.08, 0.1), (x, -1.0, piso + 0.6), 'amarelo')
    for x in (-1.55, 1.6):
        L.arbusto((x, 1.25, piso), 0.16, 'verde_escuro')


L.principal(__file__, construir)
