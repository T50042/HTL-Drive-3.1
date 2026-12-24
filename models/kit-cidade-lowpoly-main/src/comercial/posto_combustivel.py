"""Posto de combustível (1×1): cobertura metálica branca de grande vão sobre dois pilares, com a borda em faixas
vermelha e laranja, uma ilha com duas bombas, calibrador de pneus, totem de preços liso, lojinha de conveniência
nos fundos e pista de concreto com as tampas dos tanques."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def bomba(x, y, z):
    """Bomba de combustível: gabinete branco com visor, faixa de cor e mangueira dos dois lados."""
    L.caixa((0.16, 0.1, 0.32), (x, y, z), 'parede', chanfro=0.01)
    L.caixa((0.17, 0.11, 0.05), (x, y, z + 0.32), 'vermelho')
    for s in (-1, 1):
        L.placa(0.1, 0.06, (x, y + s * 0.05, z + 0.24), 'escuro', 'frente' if s < 0 else 'tras', espessura=0.01)
        L.placa(0.12, 0.03, (x, y + s * 0.05, z + 0.12), 'laranja', 'frente' if s < 0 else 'tras', espessura=0.01)
    for sx in (-1, 1):
        L.cano((x + sx * 0.085, y, z + 0.22), (x + sx * 0.11, y - 0.03, z + 0.05), 0.008, 'escuro', lados=4)


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'asfalto', chanfro=0.02)
    piso = 0.08
    L.caixa((1.5, 1.05, 0.008), (-0.15, -0.3, piso), 'concreto')           # pista de concreto sob a cobertura
    for x in (-0.55, -0.35, 0.25):                                       # tampas dos tanques
        L.cilindro(0.05, 0.01, (x, 0.42, piso), 'metal_escuro', lados=8)
    # Ilha com duas bombas ao longo de X
    L.caixa((1.3, 0.24, 0.05), (-0.15, -0.3, piso), 'amarelo', chanfro=0.01)
    L.caixa((1.3, 0.2, 0.012), (-0.15, -0.3, piso + 0.05), 'concreto')
    bomba(-0.42, -0.3, piso + 0.062)
    bomba(0.12, -0.3, piso + 0.062)
    # Pilares e cobertura de grande vão com a borda em faixas
    for x in (-0.72, 0.42):
        L.caixa((0.1, 0.1, 0.71), (x, -0.3, piso + 0.062), 'parede', chanfro=0.01)
    cz = piso + 0.82
    L.caixa((1.55, 1.05, 0.04), (-0.13, -0.3, cz - 0.04), 'metal')                 # forro
    L.caixa((1.6, 1.1, 0.14), (-0.13, -0.3, cz), 'parede', chanfro=0.01)
    L.caixa((1.48, 0.98, 0.01), (-0.13, -0.3, cz + 0.14), 'metal')                  # telha metálica de cima
    for k in range(5):
        L.caixa((0.02, 0.98, 0.012), (-0.73 + k * 0.3, -0.3, cz + 0.145), 'metal_escuro')
    for y, face in ((-0.855, 'frente'), (0.255, 'tras')):
        L.placa(1.6, 0.05, (-0.13, y, cz + 0.105), 'vermelho', face, espessura=0.02)
        L.placa(1.6, 0.03, (-0.13, y, cz + 0.055), 'laranja', face, espessura=0.02)
    for x, face in ((0.675, 'direita'), (-0.935, 'esquerda')):
        L.placa(1.1, 0.05, (x, -0.3, cz + 0.105), 'vermelho', face, espessura=0.02)
        L.placa(1.1, 0.03, (x, -0.3, cz + 0.055), 'laranja', face, espessura=0.02)
    for x in (-0.6, -0.15, 0.3):                                       # luminárias sob a cobertura
        L.caixa((0.2, 0.06, 0.012), (x, -0.55, cz - 0.052), 'flor_amarela')
        L.caixa((0.2, 0.06, 0.012), (x, -0.05, cz - 0.052), 'flor_amarela')
    # Loja de conveniência nos fundos, à direita
    lx, ly = 0.42, 0.62
    L.caixa((0.95, 0.5, 0.5), (lx, ly, piso), 'parede', chanfro=0.015)
    L.caixa((0.99, 0.54, 0.1), (lx, ly, piso + 0.5), 'vermelho', chanfro=0.008)
    L.placa(0.99, 0.03, (lx, ly - 0.27, piso + 0.53), 'laranja', 'frente', espessura=0.02)
    L.placa(0.6, 0.3, (lx - 0.1, ly - 0.25, piso + 0.2), 'vidro', 'frente')
    L.placa(0.16, 0.36, (lx + 0.32, ly - 0.25, piso + 0.18), 'vidro_escuro', 'frente')
    L.placa(0.3, 0.26, (lx + 0.475, ly - 0.05, piso + 0.25), 'vidro', 'direita')
    L.caixa((0.22, 0.1, 0.12), (-0.2, 0.62, piso), 'metal')
    L.placa(0.18, 0.36, (lx + 0.25, ly + 0.25, piso + 0.18), 'metal_escuro', 'tras')               # porta dos fundos
    L.janelas('tras', ly + 0.25, piso + 0.34, lx - 0.4, lx, 1, 0.2, 0.14, moldura='concreto')
    L.caixa((0.16, 0.08, 0.1), (lx - 0.05, ly + 0.29, piso + 0.05), 'concreto')                   # ar-condicionado                # gelo/freezer nos fundos
    L.caixa((0.18, 0.06, 0.14), (lx - 0.35, ly - 0.3, piso), 'telhado_azul')         # expositor de óleo
    # Calibrador de pneus e água, perto da saída
    L.caixa((0.12, 0.12, 0.03), (0.78, -0.2, piso), 'concreto')
    L.caixa((0.05, 0.05, 0.3), (0.78, -0.2, piso + 0.03), 'amarelo')
    L.caixa((0.09, 0.06, 0.09), (0.78, -0.22, piso + 0.27), 'vermelho')
    L.placa(0.05, 0.04, (0.78, -0.25, piso + 0.32), 'escuro', 'frente', espessura=0.01)
    L.cano((0.81, -0.22, piso + 0.28), (0.86, -0.3, piso + 0.08), 0.007, 'escuro', lados=4)
    # Totem de preços (painéis lisos) na esquina da frente
    tx, ty = 0.8, -0.78
    L.caixa((0.08, 0.08, 0.9), (tx, ty, piso), 'metal_escuro')
    L.caixa((0.28, 0.06, 0.24), (tx, ty, piso + 0.82), 'vermelho', chanfro=0.008)
    L.placa(0.2, 0.06, (tx, ty - 0.03, piso + 0.98), 'laranja', 'frente', espessura=0.01)
    for k in range(3):
        L.placa(0.22, 0.04, (tx, ty - 0.03, piso + 0.68 - k * 0.07), 'parede', 'frente', espessura=0.02)
        L.placa(0.08, 0.028, (tx + 0.06, ty - 0.045, piso + 0.68 - k * 0.07), 'escuro', 'frente', espessura=0.01)
    L.caixa((0.24, 0.05, 0.25), (tx, ty, piso + 0.48), 'parede')
    # Canteiros e faixas de entrada
    L.caixa((0.3, 0.2, 0.05), (-0.75, 0.75, piso), 'grama')
    L.arbusto((-0.78, 0.75, piso + 0.05), 0.1, 'verde')
    L.caixa((0.25, 0.25, 0.05), (tx, ty, piso), 'grama')
    L.arvore((-0.55, 0.72, piso), 0.55, 'verde_escuro')
    for x in (-0.9, 0.6):
        L.caixa((0.04, 0.3, 0.004), (x, -0.78, piso), 'parede')


L.principal(__file__, construir)
