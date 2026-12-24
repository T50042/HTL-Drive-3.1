"""Pavilhão Pré-Moldado (2×2): pavilhão moderno de painéis de concreto com pilares aparentes, bloco de escritórios
de dois andares com fachada de vidro e marquise, três docas de carga na lateral com caminhão encostado e estacionamento na frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((2.85, 1.0, 0.01), (-0.55, -1.45, piso), 'asfalto')                  # estacionamento
    L.caixa((1.5, 3.9, 0.01), (1.2, 0.0, piso), 'asfalto')                       # pátio das docas
    for i in range(5):
        L.caixa((0.03, 0.55, 0.004), (-1.8 + i * 0.45, -1.55, piso + 0.01), 'parede')

    # Corpo pré-moldado: painéis claros, pilares escuros, platibanda
    gx, gy, w, d, h = -0.7, 0.55, 2.3, 2.2, 1.0
    L.caixa((w, d, h), (gx, gy, piso), 'concreto', chanfro=0.015)
    L.caixa((w + 0.04, d + 0.04, 0.08), (gx, gy, piso + h), 'parede')
    L.caixa((w - 0.1, d - 0.1, 0.005), (gx, gy, piso + h + 0.08), 'concreto_escuro')      # laje vista de cima
    frente, lado = gy - d / 2, gx + w / 2
    for y in (gy - d / 2 + 0.05, gy + d / 2 - 0.05):                                # pilares da lateral
        L.caixa((0.04, 0.1, h), (lado + 0.02, y, piso), 'concreto_escuro')
    for x in (gx - 0.45, gx + 0.35):                                                 # pilares do fundo
        L.caixa((0.1, 0.04, h), (x, gy + d / 2 + 0.02, piso), 'concreto_escuro')
    L.caixa((0.04, 0.1, h), (gx - w / 2 - 0.02, gy + 0.1, piso), 'concreto_escuro')
    for x in (gx + 0.35, gx + 0.8, lado - 0.05):                                     # pilares da frente
        L.caixa((0.1, 0.04, h), (x, frente - 0.02, piso), 'concreto_escuro')
    L.janelas('frente', frente, piso + 0.82, gx + 0.4, lado - 0.1, 2, 0.32, 0.08)     # faixa de iluminação
    L.janelas('direita', lado, piso + 0.85, gy - 0.9, gy + 0.9, 3, 0.5, 0.08)
    # Equipamentos na laje
    L.caixa((0.3, 0.25, 0.14), (gx + 0.5, gy + 0.4, piso + h + 0.08), 'metal')

    # Bloco de escritórios com fachada de vidro (dois andares) e marquise
    ox, ow, oy, od, oh = -1.25, 1.1, -0.6, 0.5, 0.82
    L.caixa((ow, od, oh), (ox, oy, piso), 'vidro_escuro')
    L.caixa((ow + 0.04, od + 0.04, 0.05), (ox, oy, piso + oh), 'parede')
    L.caixa((ow + 0.02, od + 0.02, 0.04), (ox, oy, piso + 0.4), 'parede')                 # laje do 1º andar
    for i in range(5):                                                               # montantes
        L.caixa((0.025, 0.02, oh), (ox - ow / 2 + 0.05 + i * (ow - 0.1) / 4, oy - od / 2 - 0.01, piso), 'metal')
    L.caixa((0.025, 0.02, oh), (ox + ow / 2 + 0.01, oy, piso), 'metal')
    L.caixa((0.5, 0.3, 0.03), (ox + 0.25, oy - od / 2 - 0.15, piso + 0.36), 'parede')     # marquise
    L.placa(0.22, 0.32, (ox + 0.25, oy - od / 2, piso + 0.16), 'vidro', 'frente', espessura=0.02)
    L.caixa((ow + 0.2, 0.22, 0.04), (ox, oy - od / 2 - 0.15, piso), 'concreto')         # calçada

    # Docas de carga na lateral direita
    L.caixa((0.25, 1.9, 0.16), (lado + 0.125, gy, piso), 'concreto')
    L.caixa((0.03, 1.9, 0.02), (lado + 0.25, gy, piso + 0.14), 'amarelo')
    for y in (gy - 0.65, gy, gy + 0.65):
        L.placa(0.42, 0.5, (lado, y, piso + 0.41), 'metal_escuro', 'direita', espessura=0.02)
        for k in range(2):
            L.caixa((0.01, 0.42, 0.012), (lado + 0.025, y, piso + 0.3 + k * 0.15), 'metal')
        L.caixa((0.06, 0.5, 0.06), (lado + 0.03, y, piso + 0.66), 'escuro')          # abrigo da doca
    I.caminhao(1.22, gy - 0.65, piso, ang=90, cabine='parede', carga='bau', cor_carga='parede')

    # Canteiros, árvores e carros no estacionamento
    L.caixa((0.95, 0.12, 0.05), (-0.15, -0.68, piso), 'verde_escuro')
    I.carro(-1.55, -1.5, piso, ang=180, cor='vermelho')
    I.carro(-0.65, -1.5, piso, ang=180, cor='telhado_azul')
    L.arvore((-1.75, 1.75, piso), 0.7, 'verde')
    L.arvore((0.3, -1.75, piso), 0.6, 'verde_escuro')


L.principal(__file__, construir)
