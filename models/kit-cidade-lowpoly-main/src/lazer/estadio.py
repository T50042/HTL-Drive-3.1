"""Estádio (4×4): campo listrado com linhas e traves cercado por pista vermelha, arquibancadas em degraus nos
quatro lados e nos cantos, tribuna principal coberta, placar, quatro torres de refletores e portões de entrada."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def degraus(n, d, h):
    """Perfil em degraus (u = distância para fora a partir da beira do campo, v = altura)."""
    pts = [(0.0, 0.0)]
    for i in range(n):
        pts += [(i * d, (i + 1) * h), ((i + 1) * d, (i + 1) * h)]
    pts.append((n * d, 0.0))
    return pts


def arquibancada(n, d, h, comp, pos, cor, lado):
    """Arquibancada em degraus. lado: '+Y', '-Y', '+X', '-X' = para onde ela sobe (para fora do campo)."""
    perfil = degraus(n, d, h)
    if lado in ('-Y', '-X'):
        perfil = [(-u, v) for (u, v) in perfil]
    eixo = 'X' if lado in ('+Y', '-Y') else 'Y'
    return L.prisma(perfil, comp, pos, cor, eixo=eixo)


def trave(x, z, sx):
    for y in (-0.36, 0.36):
        L.cano((x, y, z), (x, y, z + 0.32), 0.025, 'parede', lados=4)
    L.cano((x, -0.36, z + 0.32), (x, 0.36, z + 0.32), 0.025, 'parede', lados=4)
    L.caixa((0.22, 0.72, 0.012), (x + sx * 0.11, 0, z + 0.3), 'metal', rot=(0, sx * 50, 0))   # rede


def torre_refletor(x, y, z, alt=2.9):
    """Torre de refletores: mastro treliçado simplificado e painel de luzes virado para o meio do campo."""
    L.caixa((0.26, 0.26, 0.1), (x, y, z), 'concreto')
    L.cilindro(0.07, alt, (x, y, z + 0.1), 'metal_escuro', lados=4, r_topo=0.045, rot=(0, 0, 45))
    ang = math.degrees(math.atan2(-x, y))                 # frente local (-Y) olhando o centro
    a = math.radians(ang)
    fx, fy = math.sin(a), -math.cos(a)                    # direção para o centro (-Y local girado)
    zt = z + 0.1 + alt - 0.15
    L.caixa((0.62, 0.12, 0.42), (x, y, zt), 'metal_escuro', rot=(0, 0, ang))
    L.caixa((0.54, 0.04, 0.34), (x + fx * 0.07, y + fy * 0.07, zt + 0.04), 'amarelo', rot=(0, 0, ang))


def construir():
    L.caixa((8.0, 8.0, 0.08), (0, 0, 0), 'grama', chanfro=0.03)
    L.caixa((7.8, 7.8, 0.04), (0, 0, 0.08), 'piso')                  # esplanada em volta
    z0 = 0.12

    # Pista vermelha, gramado listrado, linhas e traves
    L.caixa((5.8, 4.3, 0.025), (0, 0, z0), 'telhado_vermelho')
    zc = z0 + 0.025
    L.caixa((5.0, 3.4, 0.02), (0, 0, zc), 'verde')
    zl = zc + 0.02
    for k in range(5):
        L.caixa((0.5, 3.4, 0.006), (-2.0 + k * 1.0, 0, zl), 'grama')
    for dy in (-1.6, 1.6):
        L.caixa((4.7, 0.035, 0.008), (0, dy, zl), 'parede')
    for sx in (-1, 1):
        L.caixa((0.035, 3.2, 0.008), (sx * 2.35, 0, zl), 'parede')
        for dy in (-0.75, 0.75):
            L.caixa((0.55, 0.035, 0.008), (sx * 2.075, dy, zl), 'parede')
        L.caixa((0.035, 1.5, 0.008), (sx * 1.8, 0, zl), 'parede')
        trave(sx * 2.35, zl, sx)
    L.caixa((0.035, 3.2, 0.008), (0, 0, zl), 'parede')
    L.anel(0.45, 0.415, 0.008, (0, 0, zl), 'parede', lados=10)

    # Arquibancadas: principal alta no fundo (+Y), baixa na frente, médias nas cabeceiras e nos cantos
    arquibancada(5, 0.3, 0.2, 5.6, (0, 2.15, z0), 'telhado_azul', '+Y')
    arquibancada(3, 0.3, 0.15, 5.6, (0, -2.15, z0), 'telhado_azul', '-Y')
    for sx, lado in ((1, '+X'), (-1, '-X')):
        arquibancada(3, 0.3, 0.18, 4.3, (sx * 2.9, 0, z0), 'vermelho', lado)
    # Blocos de canto (escadas e acessos), com faixa amarela e porta escura
    cantos = []
    for sx in (-1, 1):
        for sy, y0, y1, h in ((1, 2.15, 3.75, 0.95), (-1, -3.15, -2.15, 0.6)):
            cx, cy = sx * 3.4, (y0 + y1) / 2
            L.caixa((1.1, y1 - y0, h), (cx, cy, z0), 'concreto')
            L.caixa((1.12, y1 - y0 + 0.02, 0.08), (cx, cy, z0 + h - 0.2), 'amarelo')
            L.placa(0.3, 0.36, (cx + sx * 0.55, cy, z0 + 0.18), 'escuro', 'direita' if sx > 0 else 'esquerda')
            cantos.append((cx + sx * 0.15, cy + sy * 0.25, z0 + h))

    # Fachadas externas (concreto com faixa) e portões de entrada
    L.caixa((5.8, 0.1, 1.05), (0, 3.7, z0), 'concreto')
    L.caixa((5.82, 0.12, 0.08), (0, 3.7, z0 + 0.7), 'telhado_azul')
    L.caixa((5.8, 0.1, 0.5), (0, -3.1, z0), 'concreto')
    for sx in (-1, 1):
        L.caixa((0.1, 4.3, 0.6), (sx * 3.85, 0, z0), 'concreto')
        L.caixa((0.12, 4.32, 0.07), (sx * 3.85, 0, z0 + 0.4), 'vermelho')
        L.placa(0.4, 0.38, (sx * 3.9, -1.0, z0 + 0.19), 'escuro', 'direita' if sx > 0 else 'esquerda')
    for x in (-1.6, 1.6):                                                   # portões da frente
        L.caixa((0.8, 0.22, 0.62), (x, -3.2, z0), 'telhado_azul')
        L.placa(0.5, 0.42, (x, -3.31, z0 + 0.21), 'escuro', 'frente')
        L.caixa((1.0, 0.7, 0.02), (x, -3.55, z0), 'concreto')              # rampa de acesso
    L.placa(1.6, 0.16, (0, -3.15, z0 + 0.36), 'amarelo', 'frente')          # faixa lisa da fachada

    # Cobertura da tribuna principal: laje inclinada sobre pilares
    L.caixa((5.9, 1.75, 0.07), (0, 2.95, z0 + 1.55), 'parede', rot=(-6, 0, 0))
    for x in (-2.6, -0.87, 0.87, 2.6):
        L.caixa((0.1, 0.1, 1.5), (x, 3.6, z0), 'metal_escuro')
    # Placar na cabeceira esquerda
    L.caixa((0.08, 0.08, 1.1), (-3.6, -0.7, z0), 'metal_escuro')
    L.caixa((0.08, 0.08, 1.1), (-3.6, 0.7, z0), 'metal_escuro')
    L.caixa((0.14, 1.7, 0.55), (-3.6, 0, z0 + 1.0), 'escuro')
    L.placa(1.4, 0.12, (-3.52, 0, z0 + 1.38), 'amarelo', 'direita')
    L.placa(0.6, 0.18, (-3.52, -0.38, z0 + 1.2), 'vidro', 'direita')
    L.placa(0.6, 0.18, (-3.52, 0.38, z0 + 1.2), 'vidro', 'direita')

    # Quatro torres de refletores nos cantos
    for (x, y, z) in cantos:
        torre_refletor(x, y, z, 2.9 - (z - z0))

    # Floreiras na esplanada da frente
    for x in (-3.0, -0.55, 0.55, 3.0):
        L.cilindro(0.17, 0.08, (x, -3.65, z0), 'concreto', lados=6)
        L.cilindro(0.15, 0.16, (x, -3.65, z0 + 0.08), 'verde', lados=6, r_topo=0.08)


L.principal(__file__, construir)
