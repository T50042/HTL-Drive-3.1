"""Estação de trem (2×2): estação de cidade do interior creme com telhado de quatro águas de telha, frontão com
relógio sem números e janelas altas, plataforma elevada com faixa amarela e cobertura de zinco sobre colunas de ferro,
via férrea ao longo do lote com uma locomotiva vermelha e um vagão de passageiros parados, sinal ferroviário."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _transporte as T  # noqa: E402

XV = -1.0              # eixo da via (no glTF, x = +1: a coluna de tiles +X do lote)
Z_PLAT = 0.16          # topo da plataforma
BORDA = -0.68          # borda da plataforma (do lado da via)


def trem():
    """Locomotiva vermelha (frente para -Y) e vagão verde atrás, sobre os trilhos."""
    zt = T.Z_TRILHO + T.ALT_TRILHO
    larg = 0.46
    # Truques (rodeiros) escuros sobre os trilhos
    for (y0, y1) in ((-1.75, -0.85), (-0.75, 0.95)):
        for y in (y0 + 0.18, y1 - 0.18):
            L.caixa((0.38, 0.26, 0.08), (XV, y, zt), 'escuro')
    # Locomotiva: corpo, cabine elevada na frente, janelas, faixa e farol
    L.caixa((larg, 0.9, 0.3), (XV, -1.3, zt + 0.07), 'vermelho', chanfro=0.02)
    L.caixa((larg + 0.01, 0.92, 0.04), (XV, -1.3, zt + 0.14), 'amarelo')
    L.caixa((larg, 0.3, 0.16), (XV, -1.58, zt + 0.37), 'vermelho', chanfro=0.015)
    L.caixa((larg - 0.08, 0.012, 0.08), (XV, -1.735, zt + 0.43), 'vidro')
    for s in (-1, 1):
        L.caixa((0.012, 0.18, 0.08), (XV + s * (larg / 2 + 0.003), -1.58, zt + 0.43), 'vidro')
    L.caixa((larg + 0.02, 0.34, 0.03), (XV, -1.58, zt + 0.53), 'escuro')
    L.caixa((0.08, 0.012, 0.05), (XV, -1.756, zt + 0.22), 'flor_amarela')
    L.caixa((0.22, 0.5, 0.06), (XV, -1.15, zt + 0.37), 'metal_escuro')                 # radiador no teto
    # Vagão de passageiros
    L.caixa((larg, 1.66, 0.4), (XV, 0.1, zt + 0.07), 'verde')
    for s in (-1, 1):
        L.caixa((0.012, 1.4, 0.12), (XV + s * (larg / 2 + 0.003), 0.1, zt + 0.27), 'vidro')
    L.prisma([(-larg / 2 - 0.01, 0), (larg / 2 + 0.01, 0), (larg / 2 - 0.08, 0.06), (-larg / 2 + 0.08, 0.06)], 1.66,
             (XV, 0.1, zt + 0.47), 'metal_escuro', eixo='Y')


def construir():
    # Lote: faixa de grama da via (nível dos tiles) e pátio de concreto da estação
    L.caixa((2 + BORDA, 4, 0.004), ((-2 + BORDA) / 2, 0, 0), 'grama')
    L.caixa((2 - BORDA, 4, 0.08), ((2 + BORDA) / 2, 0, 0), 'piso')
    T.trilho_y(-2, 2, x=XV)
    trem()
    # Plataforma elevada com faixa amarela e beirada clara
    L.caixa((0.95, 3.5, Z_PLAT), (BORDA + 0.475, 0.05, 0), 'concreto')
    L.caixa((0.05, 3.5, 0.004), (BORDA + 0.06, 0.05, Z_PLAT), 'amarelo')
    L.prisma([(-1.95, 0), (-1.7, 0), (-1.7, Z_PLAT)], 0.9, (BORDA + 0.5, 0, 0), 'concreto', eixo='X')   # rampa
    # Cobertura da plataforma: colunas de ferro e meia-água encostada no prédio
    for y in (-1.5, -0.5, 0.5, 1.5):
        L.cilindro(0.03, 0.44, (-0.42, y, Z_PLAT), 'metal_escuro', lados=6)
        L.caixa((0.04, 0.04, 0.12), (-0.42, y, Z_PLAT + 0.36), 'metal_escuro', rot=(0, 45, 0))
    L.prisma([(-0.74, 0.58), (0.08, 0.64), (0.08, 0.67), (-0.74, 0.61)], 3.3, (0, 0, 0), 'metal', eixo='Y')
    L.caixa((0.03, 3.3, 0.05), (-0.74, 0, 0.54), 'telhado_verde')                             # lambrequim
    # Prédio da estação
    x0, x1, y0, y1, h = 0.08, 1.3, -1.0, 1.0, 0.62
    bx, by, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    L.caixa((w, d, h), (bx, by, 0.08), 'creme', chanfro=0.015)
    L.caixa((w + 0.03, d + 0.03, 0.06), (bx, by, 0.08), 'madeira_escura')               # rodapé
    L.caixa((w + 0.04, d + 0.04, 0.04), (bx, by, 0.08 + h - 0.04), 'parede')            # cornija
    L.telhado4(w, d, 0.32, (bx, by, 0.08 + h), 'telhado_vermelho', beiral=0.08)
    # Frontão central na fachada da rua (+X) com relógio
    L.caixa((0.14, 0.62, 0.84), (x1 + 0.05, 0, 0.08), 'creme')
    L.prisma([(-0.36, 0), (0.36, 0), (0, 0.2)], 0.18, (x1 + 0.05, 0, 0.92), 'parede', eixo='X')
    L.placa(0.17, 0.17, (x1 + 0.12, 0, 0.75), 'parede', 'direita', espessura=0.02)
    L.placa(0.13, 0.13, (x1 + 0.135, 0, 0.75), 'escuro', 'direita', espessura=0.01)
    L.placa(0.012, 0.06, (x1 + 0.142, 0, 0.77), 'parede', 'direita', espessura=0.005)
    L.placa(0.05, 0.012, (x1 + 0.142, 0.02, 0.75), 'parede', 'direita', espessura=0.005)
    L.placa(0.2, 0.34, (x1 + 0.12, 0, 0.27), 'madeira_escura', 'direita', espessura=0.02)  # porta principal
    for face, plano in (('direita', x1), ('esquerda', x0)):
        for (a, b) in ((y0 + 0.1, -0.33), (0.33, y1 - 0.1)):
            L.janelas(face, plano, 0.38, a, b, 2, 0.13, 0.26, cor='vidro_escuro', moldura='parede')
    L.placa(0.2, 0.34, (x0, 0, 0.36), 'madeira_escura', 'esquerda', espessura=0.02)     # porta da plataforma
    L.janelas('frente', y0, 0.38, x0 + 0.2, x1 - 0.2, 2, 0.13, 0.26, cor='vidro_escuro', moldura='parede')
    # Pátio da rua: bancos, poste, árvores e canteiros
    L.caixa((0.3, 0.08, 0.06), (-0.3, 0.9, Z_PLAT), 'madeira')                          # banco na plataforma
    L.caixa((0.3, 0.08, 0.06), (-0.3, -0.9, Z_PLAT), 'madeira')
    L.cilindro(0.02, 0.6, (1.75, -0.6, 0.08), 'metal_escuro', lados=5)
    L.esfera(0.05, (1.75, -0.6, 0.7), 'flor_amarela')
    for (x, y, cor) in ((1.7, 1.55, 'verde'), (1.65, -1.55, 'verde_escuro')):
        L.caixa((0.4, 0.4, 0.05), (x, y, 0.08), 'grama')
        L.arvore((x, y, 0.13), 0.75, cor)
    for (x, y) in ((0.6, -1.55), (0.6, 1.5)):
        L.arbusto((x, y, 0.08), 0.12, 'verde_escuro')
    # Sinal ferroviário na ponta da via e capim
    L.cilindro(0.02, 0.5, (-1.62, -1.85, 0), 'metal_escuro', lados=5)
    L.caixa((0.08, 0.04, 0.17), (-1.62, -1.87, 0.42), 'escuro')
    L.caixa((0.05, 0.01, 0.05), (-1.62, -1.892, 0.52), 'verde')
    L.caixa((0.05, 0.01, 0.05), (-1.62, -1.892, 0.45), 'vermelho')
    for (x, y) in ((-1.75, 0.6), (-1.7, -0.9), (-0.55, 1.88)):
        L.cone(0.04, 0.1, (x, y, 0), 'verde', lados=4)


L.principal(__file__, construir)
