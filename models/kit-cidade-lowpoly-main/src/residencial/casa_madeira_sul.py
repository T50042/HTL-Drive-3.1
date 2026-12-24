"""Casa de madeira do Sul (1×1): casa amarela de tábuas verticais com mata-juntas, sobre base de pedra, telhado
íngreme de telha vermelha com o oitão para a rua, lambrequins brancos recortados no beiral, varanda com
guarda-corpo na frente, chaminé de tijolo do fogão a lenha, pilha de lenha, cerca branca e uma araucária."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _desgaste as D  # noqa: E402
import _residencial as R  # noqa: E402



def araucaria(x, y, z, alt=1.0):
    """Araucária: tronco alto e copa em taça achatada (dois andares)."""
    L.cilindro(0.04 * alt, 0.95 * alt, (x, y, z), 'madeira_escura', lados=5)
    L.cilindro(0.1 * alt, 0.16 * alt, (x, y, z + 0.72 * alt), 'verde_escuro', lados=8, r_topo=0.36 * alt)
    L.cilindro(0.06 * alt, 0.13 * alt, (x, y, z + 0.88 * alt), 'verde_escuro', lados=7, r_topo=0.22 * alt)
    L.cilindro(0.3 * alt, 0.02 * alt, (x, y, z + 0.86 * alt), 'verde', lados=8)


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    cx, cy, larg, prof = -0.2, 0.22, 0.95, 0.95
    zb = piso + 0.08                                            # base de pedra
    zp = zb + 0.56                                              # topo da parede
    frente, direita, tras, esquerda = cy - prof / 2, cx + larg / 2, cy + prof / 2, cx - larg / 2
    L.caixa((larg + 0.04, prof + 0.04, 0.08), (cx, cy, piso), 'pedra', chanfro=0.012)
    L.caixa((larg, prof, zp - zb), (cx, cy, zb), 'madeira_amarela')
    # Telhado íngreme com o oitão para a frente
    alt, beiral = 0.66, 0.08
    zr, p = R.casa_telhado(larg, prof, zp, alt, (cx, cy), 'madeira_amarela', 'telhado_vermelho', beiral=beiral,
                           eixo='Y')
    # Mata-juntas: na frente sobem até o oitão; na lateral direita até o beiral
    n = 8
    for i in range(1, n):
        u = esquerda + larg * i / n
        topo = R.altura_agua(u - cx, zr, alt, p) - 0.045
        R.viga('frente', frente, (u, zb + 0.01), (u, topo), larg=0.018, esp=0.01, cor='madeira_amarela_sombra')
    for i in range(1, 8):
        u = frente + prof * i / 8
        R.viga('direita', direita, (u, zb + 0.01), (u, zp - 0.01), larg=0.018, esp=0.01, cor='madeira_amarela_sombra')
    # Fundos e lado esquerdo: mata-juntas só desenhadas (decalque fino), para economizar triângulos
    for i in range(1, n):
        u = esquerda + larg * i / n
        topo = R.altura_agua(u - cx, zr, alt, p) - 0.045
        D.decal('tras', tras, [(u - 0.009, zb + 0.01), (u + 0.009, zb + 0.01), (u + 0.009, topo), (u - 0.009, topo)],
                'madeira_amarela_sombra', 0.004)
    for i in range(1, 8):
        u = frente + prof * i / 8
        D.decal('esquerda', esquerda, [(u - 0.009, zb + 0.01), (u + 0.009, zb + 0.01), (u + 0.009, zp - 0.01),
                                       (u - 0.009, zp - 0.01)], 'madeira_amarela_sombra', 0.004)
    # Lambrequins nas duas bordas do oitão da frente
    yl = frente - beiral + 0.012
    topo_l = (cx, zr + alt - 0.035)
    R.lambrequim((cx - p + 0.01, zr - 0.03), topo_l, 7, 0.035, yl, 'parede', faixa=0.02)
    R.lambrequim(topo_l, (cx + p - 0.01, zr - 0.03), 7, 0.035, yl, 'parede', faixa=0.02)
    # Frente: porta, duas janelas de guilhotina, janelinha no oitão
    L.placa(0.2, 0.4, (cx, frente, zb + 0.2), 'parede', 'frente')
    L.placa(0.15, 0.36, (cx, frente - 0.01, zb + 0.19), 'madeira_escura', 'frente')
    for u in (cx - 0.3, cx + 0.3):
        L.placa(0.2, 0.26, (u, frente, zb + 0.32), 'parede', 'frente', espessura=0.025)
        L.placa(0.15, 0.2, (u, frente - 0.012, zb + 0.32), 'vidro', 'frente', espessura=0.02)
        L.placa(0.15, 0.02, (u, frente - 0.02, zb + 0.32), 'parede', 'frente', espessura=0.02)
    L.placa(0.16, 0.14, (cx, frente, zp + 0.2), 'parede', 'frente', espessura=0.025)
    L.placa(0.11, 0.09, (cx, frente - 0.012, zp + 0.2), 'vidro', 'frente', espessura=0.02)
    # Lateral direita e fundos: janelas
    for v in (cy - 0.2, cy + 0.2):
        L.placa(0.2, 0.26, (direita, v, zb + 0.32), 'parede', 'direita', espessura=0.025)
        L.placa(0.15, 0.2, (direita + 0.012, v, zb + 0.32), 'vidro', 'direita', espessura=0.02)
    L.placa(0.2, 0.26, (cx + 0.2, tras, zb + 0.32), 'parede', 'tras', espessura=0.025)
    L.placa(0.15, 0.2, (cx + 0.2, tras + 0.012, zb + 0.32), 'vidro', 'tras', espessura=0.02)
    L.placa(0.2, 0.26, (esquerda, cy - 0.15, zb + 0.32), 'parede', 'esquerda', espessura=0.025)

    # Varanda na frente: deque, pilares brancos, guarda-corpo, telhadinho e lambrequim
    dv = 0.3
    yv = frente - dv / 2
    L.caixa((larg + 0.02, dv, 0.08), (cx, yv, piso), 'madeira', chanfro=0.008)
    L.caixa((0.22, 0.12, 0.04), (cx, frente - dv - 0.05, piso), 'pedra')                    # degrau
    for x in (esquerda + 0.03, cx - 0.12, cx + 0.12, direita - 0.03):
        L.caixa((0.035, 0.035, 0.44), (x, frente - dv + 0.03, zb), 'parede')
    for (x0, x1) in ((esquerda + 0.03, cx - 0.12), (cx + 0.12, direita - 0.03)):
        L.caixa((x1 - x0, 0.025, 0.025), ((x0 + x1) / 2, frente - dv + 0.03, zb + 0.2), 'parede')
        for k in range(1, 3):
            L.caixa((0.015, 0.015, 0.2), (x0 + (x1 - x0) * k / 3, frente - dv + 0.03, zb), 'parede')
    zv = zb + 0.44
    L.caixa((larg + 0.1, dv + 0.12, 0.025), (cx, frente - dv / 2 - 0.02, zv), 'telhado_vermelho', rot=(-14, 0, 0))
    R.lambrequim((esquerda - 0.05, zv - 0.035), (direita + 0.05, zv - 0.035), 10, 0.035, frente - dv - 0.065,
                 'parede', faixa=0.02)

    # Chaminé de tijolo do fogão a lenha, encostada na lateral esquerda, e pilha de lenha
    L.caixa((0.16, 0.2, zp + 0.55 - piso), (esquerda - 0.08, cy + 0.2, piso), 'tijolo', chanfro=0.01)
    L.caixa((0.2, 0.24, 0.04), (esquerda - 0.08, cy + 0.2, zp + 0.55), 'concreto_escuro')
    for i, (dy, dz) in enumerate(((-0.06, 0), (0.06, 0), (0, 0.06))):
        L.cilindro(0.035, 0.24, (-0.92, cy - 0.15 + dy, piso + 0.035 + dz), 'madeira' if i % 2 else
                   'madeira_escura', lados=6, rot=(0, 90, 0))

    # Lote: caminho, cerca branca com portão, araucária, canteiro de flores
    L.caixa((0.22, 0.45, 0.012), (cx, -0.72, piso), 'pedra')
    for (x0, x1) in ((-0.92, cx - 0.14), (cx + 0.14, 0.92)):
        for z in (0.06, 0.15):
            L.caixa((x1 - x0, 0.022, 0.03), ((x0 + x1) / 2, -0.9, piso + z), 'parede')
        k = max(2, round((x1 - x0) / 0.28))
        for i in range(k + 1):
            L.caixa((0.03, 0.03, 0.22), (x0 + (x1 - x0) * i / k, -0.9, piso), 'parede')
    araucaria(0.56, 0.45, piso, 1.05)
    L.arbusto((0.6, -0.55, piso), 0.12, 'verde')
    for (x, cor) in ((0.45, 'flor_rosa'), (0.7, 'flor_amarela'), (0.58, 'vermelho')):
        L.esfera(0.035, (x, -0.66 if x != 0.58 else -0.45, piso + 0.13), cor)
    L.arvore((-0.75, -0.6, piso), 0.55, 'verde')


L.principal(__file__, construir)
