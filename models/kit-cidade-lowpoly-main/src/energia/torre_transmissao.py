"""Torre de transmissão: torre treliçada de aço da linha de alta tensão, com três pares de mísulas, cadeias de
isoladores e pedaços de cabo saindo para os dois lados — leva a energia das usinas até as subestações da cidade."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _infra as I  # noqa: E402

COR = 'metal_escuro'


def misula(lado, z, alcance, b):
    """Braço treliçado em pirâmide: duas barras de baixo nos cantos da torre e uma de cima, até a ponta."""
    ponta = (lado * alcance, 0, z)
    L.cano((lado * b, -b, z), ponta, 0.014, COR, lados=3)
    L.cano((lado * b, b, z), ponta, 0.014, COR, lados=3)
    L.cano((lado * b, 0, z + 0.2), ponta, 0.014, COR, lados=3)
    return ponta


def construir():
    # Sapatas de concreto nos quatro pés
    b0 = 0.34
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        L.cilindro(0.07, 0.07, (sx * b0, sy * b0, 0), 'concreto', lados=6)
    # Corpo que afina até a cintura e o mastro de cima, onde ficam as mísulas
    I.trelica(0, 0, 0.07, 2.0, b0, 0.13, 4, COR, r=0.024, rd=0.011)
    I.trelica(0, 0, 2.0, 3.3, 0.13, 0.1, 3, COR, r=0.02, rd=0.01)
    # Pico do cabo-guarda (para-raios da linha)
    L.cano((-0.1, 0, 3.3), (0, 0, 3.55), 0.016, COR, lados=3)
    L.cano((0.1, 0, 3.3), (0, 0, 3.55), 0.016, COR, lados=3)
    # Três níveis de mísulas (circuito duplo): a do meio é mais comprida
    for (z, alc) in ((2.15, 0.62), (2.6, 0.82), (3.05, 0.62)):
        b = 0.13 - 0.03 * (z - 2.0) / 1.3
        for lado in (-1, 1):
            px, py, pz = misula(lado, z, alc, b)
            fim = I.isolador((px, py, pz), n=2, r=0.04, passo=0.07, cor='vidro')
            # Cabos (uma fase) saindo para frente e para trás, caindo um pouco (catenária)
            for s in (-1, 1):
                L.cano(fim, (fim[0], s * 0.95, fim[2] - 0.12), 0.009, 'escuro', lados=3)
    # Cabo-guarda no pico
    for s in (-1, 1):
        L.cano((0, 0, 3.55), (0, s * 0.95, 3.45), 0.007, 'escuro', lados=3)
    # Placa de perigo amarela no pé da torre (faixa lisa, sem texto)
    L.placa(0.14, 0.1, (0, -0.3, 0.7), 'amarelo', 'frente', espessura=0.015)


L.principal(__file__, construir)
