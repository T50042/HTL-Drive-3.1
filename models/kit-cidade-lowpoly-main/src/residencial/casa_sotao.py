"""Casa com sótão (1×1): casa branca de enxaimel com vigas de madeira escura aparentes, base de pedra, telhado
íngreme de telha de barro com lucarna na água da frente, janelas com venezianas verdes, chaminé, horta e
cerquinha de madeira, como as casas da imigração alemã e italiana nas montanhas capixabas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _residencial as R  # noqa: E402



def janela(face, plano, u, zc, w=0.17, h=0.22, venezianas=True):
    """Janela com moldura de madeira e venezianas verdes abertas dos dois lados."""
    pos = (u, plano, zc) if face in ('frente', 'tras') else (plano, u, zc)
    L.placa(w + 0.05, h + 0.05, pos, 'madeira_escura', face, espessura=0.02)
    off = -0.02 if face in ('frente', 'esquerda') else 0.02
    pv = (pos[0] + (off if face in ('direita', 'esquerda') else 0), pos[1] + (off if face in ('frente', 'tras') else 0),
          zc)
    L.placa(w, h, pv, 'vidro', face, espessura=0.02)
    if venezianas:
        for s in (-1, 1):
            uu = u + s * (w / 2 + 0.07)
            p2 = (uu, plano, zc) if face in ('frente', 'tras') else (plano, uu, zc)
            L.placa(w / 2 + 0.02, h + 0.03, p2, 'verde_escuro', face, espessura=0.018)


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    cx, cy, larg, prof = 0.0, 0.2, 1.1, 0.8
    zp = piso + 0.62                                            # topo da parede
    frente, direita, tras, esquerda = cy - prof / 2, cx + larg / 2, cy + prof / 2, cx - larg / 2
    # Corpo: base de pedra e paredes brancas
    L.caixa((larg + 0.05, prof + 0.05, 0.11), (cx, cy, piso), 'pedra', chanfro=0.015)
    L.caixa((larg, prof, zp - piso), (cx, cy, piso), 'parede')
    # Telhado íngreme fino, oitões brancos
    alt = 0.74
    zr, p = R.casa_telhado(larg, prof, zp, alt, (cx, cy), 'parede', 'telha_escura', beiral=0.09, eixo='X')

    # Enxaimel: vigas de madeira escura na frente e na lateral direita
    zb, zm = piso + 0.11, piso + 0.34
    for (face, plano, a, b) in (('frente', frente, esquerda, direita), ('direita', direita, frente, tras),
                                ('tras', tras, esquerda, direita), ('esquerda', esquerda, frente, tras)):
        a, b = a + 0.02, b - 0.02
        R.viga(face, plano, (a, zb), (b, zb))                  # baldrame
        R.viga(face, plano, (a, zp - 0.02), (b, zp - 0.02))    # frechal
        if face in ('frente', 'direita'):
            R.viga(face, plano, (a, zb), (a, zp))              # esteios dos cantos
            R.viga(face, plano, (b, zb), (b, zp))
    # Frente: porta no meio, janelas dos lados, mãos-francesas em diagonal
    for u in (-0.15, 0.15):
        R.viga('frente', frente, (u, zb), (u, zp))
    R.viga('frente', frente, (-0.53, zm - 0.03), (-0.15, zm - 0.03))
    R.viga('frente', frente, (0.15, zm - 0.03), (0.53, zm - 0.03))
    L.placa(0.2, 0.42, (0.0, frente, piso + 0.11 + 0.21), 'madeira_escura', 'frente')       # porta
    L.placa(0.15, 0.36, (0.0, frente - 0.01, piso + 0.11 + 0.2), 'madeira', 'frente')
    janela('frente', frente, -0.35, zm + 0.12)
    janela('frente', frente, 0.35, zm + 0.12)
    # Cobertura da porta, degraus de pedra
    L.caixa((0.36, 0.22, 0.025), (0.0, frente - 0.1, piso + 0.58), 'telha_escura', rot=(-14, 0, 0))
    for s in (-1, 1):
        R.viga('frente', frente, (s * 0.13, piso + 0.5), (s * 0.13 + s * 0.0, piso + 0.58), larg=0.025)
    L.caixa((0.34, 0.16, 0.05), (0.0, frente - 0.08, piso), 'pedra', chanfro=0.01)
    L.caixa((0.3, 0.1, 0.05), (0.0, frente - 0.06, piso + 0.05), 'pedra', chanfro=0.01)
    # Lateral direita: duas janelas e diagonais; oitão com janela do sótão
    janela('direita', direita, cy - 0.17, zm + 0.12, venezianas=False)
    janela('direita', direita, cy + 0.17, zm + 0.12, venezianas=False)
    R.viga('direita', direita, (cy, zb), (cy, zp))
    R.viga('direita', direita, (frente + 0.02, zm - 0.02), (cy, zb))
    R.viga('direita', direita, (tras - 0.02, zm - 0.02), (cy, zb))
    zg = zp + 0.2
    janela('direita', direita, cy, zg, w=0.15, h=0.18)
    R.viga('direita', direita, (cy - 0.22, zp + 0.02), (cy, zr + alt - 0.06), larg=0.03)
    R.viga('direita', direita, (cy + 0.22, zp + 0.02), (cy, zr + alt - 0.06), larg=0.03)
    # Fundos e lado esquerdo: janelas simples
    janela('tras', tras, -0.25, zm + 0.12, venezianas=False)
    janela('tras', tras, 0.3, zm + 0.12, venezianas=False)
    janela('esquerda', esquerda, cy, zm + 0.12, venezianas=False)
    janela('esquerda', esquerda, cy, zg, w=0.15, h=0.18, venezianas=False)

    # Lucarna na água da frente: paredinhas brancas, janela e telhadinho de duas águas
    yd, wd, ztop = frente + 0.06, 0.4, zr + alt * 0.6
    zbase = R.altura_agua(yd - cy, zr, alt, p) - 0.06
    L.caixa((wd, cy - yd, ztop - zbase), (0.0, (yd + cy) / 2, zbase), 'parede')
    R.casa_telhado(wd, 0.3, ztop, 0.17, (0.0, yd + 0.15), 'parede', 'telha_escura', beiral=0.045, eixo='Y')
    janela('frente', yd, 0.0, (R.altura_agua(yd - cy, zr, alt, p) + ztop) / 2 + 0.015, w=0.18, h=0.15,
           venezianas=False)
    R.viga('frente', yd, (-wd / 2 + 0.02, zbase + 0.06), (-wd / 2 + 0.02, ztop), larg=0.03)
    R.viga('frente', yd, (wd / 2 - 0.02, zbase + 0.06), (wd / 2 - 0.02, ztop), larg=0.03)

    # Chaminé de tijolo na água de trás
    L.caixa((0.14, 0.14, 0.62), (-0.32, cy + 0.22, zp + 0.25), 'tijolo', chanfro=0.01)
    L.caixa((0.18, 0.18, 0.04), (-0.32, cy + 0.22, zp + 0.87), 'concreto_escuro')

    # Lote: caminho de pedra, cerquinha de madeira, hortênsias, horta e pinheiro
    L.caixa((0.22, 0.55, 0.012), (0.0, -0.66, piso), 'pedra')
    for (x0, x1) in ((-0.9, -0.16), (0.16, 0.9)):
        L.caixa((x1 - x0, 0.025, 0.025), ((x0 + x1) / 2, -0.88, piso + 0.13), 'madeira')
        L.caixa((x1 - x0, 0.025, 0.025), ((x0 + x1) / 2, -0.88, piso + 0.06), 'madeira')
        for i in range(3):
            x = x0 + (x1 - x0) * i / 2
            L.caixa((0.035, 0.035, 0.18), (x, -0.88, piso), 'madeira_escura')
    for (x, cor) in ((-0.48, 'roxo'), (-0.3, 'telhado_azul'), (0.3, 'flor_rosa'), (0.48, 'roxo')):
        L.arbusto((x, frente - 0.12, piso), 0.09, 'verde_escuro')
        L.esfera(0.055, (x, frente - 0.14, piso + 0.12), cor, escala=(1, 1, 0.8))
    # Horta (canteiros de terra com fileiras verdes)
    for i in range(2):
        y = -0.5 + i * 0.18
        L.caixa((0.38, 0.12, 0.04), (0.62, y, piso), 'terra')
        L.caixa((0.32, 0.04, 0.05), (0.62, y, piso + 0.04), 'folha' if i % 2 else 'verde')
    L.arvore((-0.7, -0.45, piso), 0.85, 'verde_escuro', tipo='pinheiro')
    L.arvore((0.75, 0.75, piso), 0.75, 'verde')


L.principal(__file__, construir)
