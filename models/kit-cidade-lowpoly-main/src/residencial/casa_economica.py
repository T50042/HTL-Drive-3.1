"""Casa econômica (1×1): casinha térrea de tijolo sem reboco, com pilares e cinta de concreto aparentes, telha de
fibrocimento de uma água, puxadinho de laje com a caixa d'água azul e ferros de espera, janelas simples com
grade, varal, pilha de tijolos e cerquinha de arame no quintal de terra."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402



def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    L.caixa((0.75, 0.55, 0.01), (-0.1, -0.55, piso), 'terra')               # terreiro batido na frente
    L.caixa((0.18, 0.3, 0.012), (-0.2, -0.95 + 0.15, piso), 'terra')         # trilha até a rua
    # Corpo de tijolo: parede da frente mais baixa (telhado de uma água caindo para a frente)
    cx, cy, larg, prof = -0.2, 0.25, 0.8, 0.7
    h0, h1 = 0.46, 0.56
    p = prof / 2
    L.prisma([(-p, 0), (p, 0), (p, h1), (-p, h0)], larg, (cx, cy, piso), 'tijolo', eixo='X')
    L.caixa((larg + 0.03, prof + 0.03, 0.07), (cx, cy, piso), 'concreto_escuro')      # chapisco no rodapé
    # Pilares de concreto nos cantos
    for sx in (-1, 1):
        for sy, h in ((-1, h0), (1, h1)):
            L.caixa((0.07, 0.07, h), (cx + sx * (larg / 2 - 0.02), cy + sy * (p - 0.02), piso), 'concreto')
    # Telha de fibrocimento de uma água, com as ondas marcadas
    ang = math.degrees(math.atan((h1 - h0) / prof))
    zt = piso + (h0 + h1) / 2
    L.caixa((larg + 0.14, prof + 0.22, 0.025), (cx, cy, zt), 'lona_cinza', rot=(ang, 0, 0))
    for i in range(5):
        x = cx - larg / 2 + 0.03 + i * (larg - 0.06) / 4
        L.caixa((0.02, prof + 0.22, 0.012), (x, cy, zt + 0.024), 'concreto_escuro', rot=(ang, 0, 0))
    frente = cy - p
    L.placa(0.18, 0.36, (cx - 0.2, frente, piso + 0.18), 'madeira', 'frente')            # porta
    for x in (cx + 0.18,):
        L.placa(0.22, 0.18, (x, frente, piso + 0.34), 'vidro', 'frente')
        for dx in (-0.06, 0.0, 0.06):
            L.placa(0.012, 0.18, (x + dx, frente - 0.02, piso + 0.34), 'metal_escuro', 'frente', espessura=0.012)
    L.placa(0.16, 0.15, (cx - larg / 2, cy + 0.12, piso + 0.36), 'vidro', 'esquerda')
    # Puxadinho de laje (banheiro) com caixa d'água azul aparente
    ax, ay, al, ap, ah = cx + larg / 2 + 0.19, cy + 0.06, 0.4, 0.5, 0.42
    L.caixa((al, ap, ah), (ax, ay, piso), 'tijolo')
    L.caixa((al + 0.04, ap + 0.04, 0.06), (ax, ay, piso), 'concreto_escuro')
    L.caixa((al + 0.04, ap + 0.04, 0.05), (ax, ay, piso + ah), 'concreto')                # laje
    L.placa(0.12, 0.1, (ax + al / 2, ay - 0.05, piso + 0.36), 'vidro', 'direita')          # basculante
    L.placa(0.12, 0.012, (ax + al / 2 + 0.01, ay - 0.05, piso + 0.31), 'metal_escuro', 'direita', espessura=0.012)
    zl = piso + ah + 0.05
    L.caixa((0.3, 0.3, 0.03), (ax - 0.02, ay + 0.04, zl), 'concreto_escuro')               # base da caixa
    L.cilindro(0.11, 0.15, (ax - 0.02, ay + 0.04, zl + 0.03), 'cano', lados=10, r_topo=0.135)
    L.cilindro(0.14, 0.03, (ax - 0.02, ay + 0.04, zl + 0.18), 'telhado_azul', lados=10, r_topo=0.11)
    L.cano((ax - 0.12, ay + 0.04, zl + 0.08), (ax - 0.12, ay + 0.04, zl - 0.02), 0.012, 'cano', lados=4)
    for dx, dy in ((-1, -1), (1, -1), (1, 1)):                                          # ferros de espera
        x, y = ax + dx * (al / 2 - 0.01), ay + dy * (ap / 2 - 0.01)
        L.cano((x, y, zl), (x, y, zl + 0.12), 0.008, 'metal_escuro', lados=4)
    # Pilha de tijolos e varal no quintal
    L.caixa((0.22, 0.12, 0.05), (0.62, -0.25, piso), 'tijolo')
    L.caixa((0.16, 0.12, 0.05), (0.62, -0.25, piso + 0.05), 'tijolo')
    for x in (0.3, 0.8):
        L.cano((x, -0.62, piso), (x, -0.62, piso + 0.42), 0.012, 'madeira', lados=4)
    L.caixa((0.5, 0.008, 0.008), (0.55, -0.62, piso + 0.4), 'metal_escuro')
    for x, cor, h in ((0.4, 'vermelho', 0.12), (0.54, 'telhado_azul', 0.16), (0.68, 'amarelo', 0.1)):
        L.caixa((0.09, 0.012, h), (x, -0.62, piso + 0.4 - h), cor)
    # Cerquinha de arame com mourões de madeira (aberta na trilha)
    m = 0.9
    for (x0, x1) in ((-m, -0.32), (-0.08, m)):
        for z in (0.08, 0.16):
            L.caixa((x1 - x0, 0.01, 0.01), ((x0 + x1) / 2, -m, piso + z), 'metal_escuro')
    for x in (-m, -0.6, -0.32, -0.08, 0.3, m):
        L.caixa((0.035, 0.035, 0.22), (x, -m, piso), 'madeira')
    for s in (-1, 1):
        for z in (0.08, 0.16):
            L.caixa((0.01, 2 * m, 0.01), (s * m, 0, piso + z), 'metal_escuro')
        for y in (-0.3, 0.3, m):
            L.caixa((0.035, 0.035, 0.22), (s * m, y, piso), 'madeira')
    # Quintal
    L.arvore((-0.7, -0.25, piso), 0.6, 'verde')
    L.arbusto((0.75, 0.75, piso), 0.12, 'verde_escuro')
    L.arbusto((-0.62, 0.75, piso), 0.1, 'folha')


L.principal(__file__, construir)
