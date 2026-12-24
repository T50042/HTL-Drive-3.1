"""Piscinão (2×2): reservatório de retenção de águas de chuva — bacia de concreto em degraus com a água da
chuva parada no fundo, a galeria de entrada com grade nos fundos, a casa de bombas e um parque com árvores,
bancos e guarda-corpo em volta. Na chuva forte ele enche e segura a enxurrada que alagaria as ruas; quando a
chuva passa, as bombas devolvem a água aos poucos para o rio."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

ZT = 0.5                      # topo do parque (aterro em volta da bacia)
BX, BY0, BY1 = 1.3, -0.95, 1.4  # abertura da bacia: x em ±BX, y de BY0 a BY1
DEGRAU = 0.17


def moldura(x0, x1, y0, y1, w, z0, z1, cor):
    """Anel retangular (quatro caixas) com a borda de fora em x0..x1, y0..y1 e largura w."""
    h = z1 - z0
    L.caixa((x1 - x0, w, h), ((x0 + x1) / 2, y0 + w / 2, z0), cor)
    L.caixa((x1 - x0, w, h), ((x0 + x1) / 2, y1 - w / 2, z0), cor)
    L.caixa((w, y1 - y0 - 2 * w, h), (x0 + w / 2, (y0 + y1) / 2, z0), cor)
    L.caixa((w, y1 - y0 - 2 * w, h), (x1 - w / 2, (y0 + y1) / 2, z0), cor)


def guarda_corpo(x0, y0, x1, y1, z, alt=0.16, cor='metal'):
    """Guarda-corpo em cima do aterro (a cerca da lib fica no chão): corrimão e montantes."""
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        cx, cy = (ax + bx) / 2, (ay + by) / 2
        L.caixa((abs(bx - ax) or 0.025, abs(by - ay) or 0.025, 0.025), (cx, cy, z + alt), cor)
    for (px, py) in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (0, y0), (x0, 0.2), (x1, 0.2)):
        L.caixa((0.03, 0.03, alt), (px, py, z), cor)


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    L.caixa((4.0, 0.3, 0.02), (0, -1.85, 0.06), 'concreto')                     # calçada

    # Aterro do parque em volta da bacia: muro de arrimo com grama por cima
    fx0, fx1, fy0, fy1 = -1.9, 1.9, -1.62, 1.9
    for (x0, x1, y0, y1) in ((fx0, -BX, fy0, fy1), (BX, fx1, fy0, fy1), (-BX, BX, fy0, BY0), (-BX, BX, BY1, fy1)):
        L.caixa((x1 - x0, y1 - y0, ZT - 0.06), ((x0 + x1) / 2, (y0 + y1) / 2, 0.06), 'concreto_escuro')
        L.caixa((x1 - x0 - 0.04, y1 - y0 - 0.04, 0.03), ((x0 + x1) / 2, (y0 + y1) / 2, ZT - 0.03), 'grama')
    # Escada da calçada até o parque
    for i in range(5):
        prof = 0.37 - i * 0.074
        L.caixa((0.5, prof, (ZT - 0.06) * (i + 1) / 5), (-0.6, -1.62 - prof / 2, 0.06), 'concreto')

    # Bacia em degraus (arquibancada de concreto) e o fundo com a água da chuva
    z = ZT
    for k, cor in enumerate(('concreto', 'pedra', 'concreto')):
        z -= 0.12
        moldura(-BX + k * DEGRAU, BX - k * DEGRAU, BY0 + k * DEGRAU, BY1 - k * DEGRAU, DEGRAU, 0.06, z, cor)
    ix, iy0, iy1 = BX - 3 * DEGRAU, BY0 + 3 * DEGRAU, BY1 - 3 * DEGRAU
    L.caixa((2 * ix, iy1 - iy0, 0.03), (0, (iy0 + iy1) / 2, 0.06), 'concreto_escuro')
    L.caixa((2 * ix, iy1 - iy0, 0.04), (0, (iy0 + iy1) / 2, 0.09), 'agua_funda')
    L.esfera(0.3, (ix - 0.3, iy0 + 0.22, 0.1), 'terra', escala=(1.1, 0.8, 0.22))  # areia que a chuva trouxe
    # Régua de nível na parede da esquerda: mostra até onde a água já subiu
    for i in range(4):
        L.caixa((0.03, 0.06, 0.1), (-BX + 0.015, 0.2, 0.1 + i * 0.1), 'vermelho' if i % 2 else 'parede')

    # Galeria de entrada (boca do canal que traz a enxurrada das ruas) com grade e a água descendo os degraus
    gx = -0.45
    L.caixa((0.7, 0.2, ZT - 0.2), (gx, BY1 - 0.1, 0.2), 'concreto', chanfro=0.01)
    L.placa(0.46, 0.2, (gx, BY1 - 0.2, 0.44), 'escuro', 'frente')
    for dx in (-0.15, -0.05, 0.05, 0.15):
        L.caixa((0.025, 0.03, 0.2), (gx + dx, BY1 - 0.23, 0.24), 'metal_escuro')
    ya, za, yb, zb = BY1 - 0.2, 0.25, iy1, 0.11
    L.prisma([(ya, za), (ya, za + 0.025), (yb, zb + 0.025), (yb, zb)], 0.4, (gx, 0, 0), 'agua')  # enxurrada
    L.placa(0.4, 0.06, (gx, BY1 - 0.06, ZT + 0.005), 'metal_escuro', 'topo', espessura=0.01)  # boca de lobo

    # Casa de bombas no aterro da direita: sucção no fundo da bacia e recalque para o rio (pelos fundos)
    hx, hy = 1.6, 0.55
    L.caixa((0.48, 0.8, 0.42), (hx, hy, ZT), 'parede', chanfro=0.02)
    L.telhado(0.48, 0.8, 0.18, (hx, hy, ZT + 0.42), 'telhado_azul', beiral=0.06, eixo='Y')
    L.placa(0.2, 0.28, (hx, hy - 0.4, ZT + 0.28), 'escuro', 'frente')
    L.placa(0.22, 0.12, (hx + 0.24, hy, ZT + 0.3), 'vidro', 'direita')
    L.placa(0.36, 0.08, (hx + 0.24, hy, ZT + 0.12), 'agua', 'direita')
    for dy in (0.3, 0.75):
        L.cano((hx - 0.24, dy, ZT + 0.2), (BX - 0.05, dy, ZT + 0.2), 0.045)
        L.cano((BX - 0.05, dy, ZT + 0.2), (ix - 0.05, dy, 0.1), 0.045)
    L.cano((hx, hy + 0.4, ZT + 0.12), (hx, 1.9, ZT + 0.12), 0.05)

    # Guarda-corpo em volta da bacia
    guarda_corpo(-BX - 0.04, BY0 - 0.04, BX + 0.04, BY1 + 0.04, ZT)

    # Parque: caminho, bancos, árvores e arbustos
    L.caixa((2.7, 0.24, 0.012), (0.05, -1.3, ZT), 'areia')
    for bx in (0.35, 1.0):
        L.caixa((0.3, 0.1, 0.06), (bx, -1.5, ZT), 'madeira')
        L.caixa((0.3, 0.03, 0.08), (bx, -1.54, ZT + 0.06), 'madeira_escura')
    for (x, y, a, cor) in ((-1.62, -1.25, 0.6, 'verde'), (-1.6, 0.6, 0.7, 'verde_escuro'),
                           (1.62, -1.25, 0.55, 'verde'), (0.9, 1.68, 0.6, 'verde_escuro')):
        L.arvore((x, y, ZT), a, cor)
    for (x, y, r) in ((-1.6, 1.6, 0.14), (1.55, 1.62, 0.13)):
        L.arbusto((x, y, ZT), r, 'folha')
    L.arbusto((1.4, -1.82, 0.06), 0.12, 'verde')


L.principal(__file__, construir)
