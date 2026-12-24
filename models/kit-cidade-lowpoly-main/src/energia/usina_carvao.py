"""Usina a Carvão (2×2): pátio cheio de montes de carvão, vagões carregados nos trilhos, esteira coberta até a
caldeira escura, filtro e chaminé alta listrada soltando fumaça preta, sala das turbinas com janelas acesas e
transformador — a fonte de energia que mais polui."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _montes as M  # noqa: E402

PISO = 0.08


def vagao(x, y):
    """Vagão de carvão (gôndola) cheio, sobre dois truques."""
    L.caixa((0.78, 0.36, 0.26), (x, y, PISO + 0.1), 'metal_escuro')
    L.caixa((0.8, 0.38, 0.04), (x, y, PISO + 0.32), 'marrom')                                     # borda
    M.monte(0.36, 0.16, 0.12, (x, y, PISO + 0.34), 'escuro', lados=6, aneis=2, semente=int(x * 10) + 7)
    for dx in (-0.25, 0.25):
        L.caixa((0.2, 0.3, 0.1), (x + dx, y, PISO + 0.02), 'escuro')


def esteira(p0, p1, larg=0.22, alt=0.16):
    """Galeria coberta da esteira, reta de p0 até p1 (pontos no eixo da esteira)."""
    dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
    plano = math.hypot(dx, dy)
    comp = math.hypot(plano, dz)
    incl = math.degrees(math.atan2(dz, plano))
    giro = -math.degrees(math.atan2(dx, dy))
    meio = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2 - alt / 2)
    L.caixa((larg, comp, alt), meio, 'metal', rot=(incl, 0, giro))
    L.caixa((larg + 0.04, comp, 0.03), (meio[0], meio[1], meio[2] + alt / 2 + 0.07), 'metal_escuro',
            rot=(incl, 0, giro))
    for t in (0.33, 0.66):                                                                          # cavaletes
        x, y, z = p0[0] + dx * t, p0[1] + dy * t, p0[2] + dz * t - alt / 2
        L.cano((x - 0.08, y, PISO), (x - 0.08, y, z), 0.02, 'metal_escuro', lados=4)
        L.cano((x + 0.08, y, PISO), (x + 0.08, y, z), 0.02, 'metal_escuro', lados=4)


def construir():
    L.caixa((4.0, 4.0, PISO), (0, 0, 0), 'concreto_escuro', chanfro=0.02)
    # Pátio de carvão (frente à esquerda): chão manchado e três montes
    L.caixa((2.0, 1.7, 0.015), (-0.95, -0.55, PISO), 'terra')
    M.monte(0.62, 0.52, 0.55, (-1.3, -0.35, PISO), 'escuro', semente=11)
    M.monte(0.45, 0.4, 0.4, (-0.5, -0.9, PISO), 'escuro', semente=12, giro=20)
    M.monte(0.36, 0.32, 0.3, (-1.55, -1.05, PISO), 'escuro', lados=7, semente=13)
    # Trilhos na frente com dois vagões carregados
    L.caixa((4.0, 0.42, 0.03), (0, -1.68, PISO), 'pedra')
    for y in (-1.79, -1.57):
        L.caixa((4.0, 0.04, 0.03), (0, y, PISO + 0.03), 'metal')
    vagao(0.55, -1.68)
    vagao(1.45, -1.68)
    # Moega (onde o carvão cai na esteira) e esteira coberta até o alto da caldeira
    L.caixa((0.42, 0.42, 0.3), (-0.4, -0.25, PISO), 'metal_escuro')
    L.cilindro(0.2, 0.14, (-0.4, -0.25, PISO + 0.3), 'escuro', lados=4, r_topo=0.3, rot=(0, 0, 45))
    esteira((-0.4, -0.15, PISO + 0.42), (0.0, 0.6, PISO + 1.55))
    # Caldeira: prédio alto escuro com frisos, faixas de janelas acesas e lanternim
    cx, cy, w, d, h = 0.6, 1.05, 1.3, 1.2, 1.95
    L.caixa((w, d, h), (cx, cy, PISO), 'metal_escuro', chanfro=0.03)
    frente, direita = cy - d / 2, cx + w / 2
    for i in range(4):
        L.caixa((0.04, 0.03, h), (cx - w / 2 + 0.2 + i * 0.3, frente - 0.015, PISO), 'escuro')
        L.caixa((0.03, 0.04, h), (direita + 0.015, cy - d / 2 + 0.2 + i * 0.27, PISO), 'escuro')
    for z in (0.75, 1.45):
        L.caixa((w - 0.2, 0.03, 0.12), (cx + 0.05, frente - 0.02, PISO + z), 'amarelo')
        L.caixa((0.03, d - 0.25, 0.12), (direita + 0.02, cy, PISO + z), 'amarelo')
    L.placa(0.42, 0.5, (cx + 0.3, frente - 0.03, PISO + 0.25), 'escuro', 'frente')
    L.caixa((w + 0.06, d + 0.06, 0.06), (cx, cy, PISO + h), 'escuro')
    L.caixa((0.5, d - 0.2, 0.22), (cx + 0.2, cy, PISO + h + 0.06), 'metal_escuro')                 # lanternim
    L.caixa((0.52, d - 0.18, 0.04), (cx + 0.2, cy, PISO + h + 0.28), 'escuro')
    # Sala das turbinas (direita), mais baixa, com janelas acesas
    tx, ty, tw, td, th = 1.55, 0.75, 0.75, 1.5, 1.05
    L.caixa((tw, td, th), (tx, ty, PISO), 'concreto')
    L.caixa((tw + 0.06, td + 0.06, 0.05), (tx, ty, PISO + th), 'metal_escuro')
    L.janelas('direita', tx + tw / 2, PISO + 0.7, ty - 0.55, ty + 0.55, 3, 0.22, 0.26, cor='amarelo')
    L.janelas('frente', ty - td / 2, PISO + 0.7, tx - 0.2, tx + 0.2, 1, 0.24, 0.26, cor='amarelo')
    # Filtro de fumaça e duto até a chaminé (fundo à esquerda)
    fx, fy = -0.45, 1.35
    L.caixa((0.6, 0.6, 1.1), (fx, fy, PISO + 0.3), 'metal')
    for dx in (-0.15, 0.15):
        L.cilindro(0.04, 0.3, (fx + dx, fy, PISO), 'metal_escuro', lados=4, r_topo=0.18, rot=(0, 0, 45))
    L.cano((cx - w / 2, cy + 0.3, PISO + 1.6), (fx + 0.3, fy, PISO + 1.25), 0.1, 'metal_escuro', lados=8)
    L.cano((fx - 0.3, fy, PISO + 1.15), (-1.3, fy, PISO + 1.15), 0.1, 'metal_escuro', lados=8)
    # Chaminé alta listrada, boca enegrecida e fumaça preta subindo e se espalhando
    hx, hy, hh = -1.4, 1.35, 3.6
    L.cilindro(0.34, hh, (hx, hy, PISO), 'concreto', lados=10, r_topo=0.22)
    for z, cor in ((2.55, 'vermelho'), (3.1, 'vermelho')):
        r = 0.34 - 0.12 * z / hh + 0.012
        L.cilindro(r, 0.22, (hx, hy, PISO + z), cor, lados=10, r_topo=r - 0.008)
    L.cilindro(0.235, 0.1, (hx, hy, PISO + hh - 0.05), 'escuro', lados=10)
    for i, (dx, dz, r, cor) in enumerate(((0.02, 0.22, 0.27, 'escuro'), (0.22, 0.48, 0.33, 'escuro'),
                                          (0.5, 0.7, 0.37, 'escuro'), (0.85, 0.82, 0.36, 'concreto_escuro'),
                                          (1.18, 0.86, 0.28, 'concreto_escuro'))):
        L.esfera(r, (hx + dx, hy - 0.05 * i, PISO + hh + dz), cor, escala=(1.1, 1, 0.75))
    # Transformador (frente à direita): base de brita, cerca baixa, dois trafos e pórtico de saída
    gx, gy = 1.45, -0.6
    L.caixa((0.95, 0.8, 0.03), (gx, gy, PISO), 'pedra')
    for (x0, y0, x1, y1) in ((-0.47, -0.4, 0.47, -0.4), (0.47, -0.4, 0.47, 0.4)):
        L.caixa((abs(x1 - x0) or 0.025, abs(y1 - y0) or 0.025, 0.025), (gx + (x0 + x1) / 2, gy + (y0 + y1) / 2,
                PISO + 0.2), 'metal')
    for x0, y0 in ((-0.47, -0.4), (0.47, -0.4), (0.47, 0.4)):
        L.caixa((0.04, 0.04, 0.24), (gx + x0, gy + y0, PISO), 'metal')
    for dx in (-0.2, 0.2):
        L.caixa((0.3, 0.26, 0.3), (gx + dx, gy - 0.05, PISO + 0.03), 'metal')
        L.caixa((0.34, 0.06, 0.22), (gx + dx, gy - 0.2, PISO + 0.06), 'metal_escuro')               # radiador
        for bx in (-0.08, 0.08):
            L.caixa((0.04, 0.04, 0.12), (gx + dx + bx, gy - 0.02, PISO + 0.33), 'vermelho')         # isoladores
    for dx in (-0.35, 0.35):
        L.cano((gx + dx, gy + 0.3, PISO), (gx + dx, gy + 0.3, PISO + 0.75), 0.025, 'metal_escuro', lados=4)
    L.caixa((0.8, 0.05, 0.05), (gx, gy + 0.3, PISO + 0.72), 'metal_escuro')
    L.cano((gx, gy + 0.3, PISO + 0.74), (gx, ty - td / 2, PISO + 0.9), 0.012, 'escuro', lados=4)  # cabo


L.principal(__file__, construir)
