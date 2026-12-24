"""Casa de padrão médio (1×1): casa térrea pintada de salmão com telhado de duas águas, fachada cuidada com
faixa de pedra e moldura em volta da entrada, janelas largas de alumínio, garagem coberta com pilares de pedra,
muro baixo com gradil, portão e canteiros floridos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402



def janela_aluminio(x, y, z, larg, alt, face='frente'):
    """Janela de correr de alumínio: moldura metálica, vidro e o montante do meio."""
    L.placa(larg + 0.04, alt + 0.04, (x, y, z), 'metal', face, espessura=0.025)
    d = -0.012 if face == 'frente' else 0.012
    if face == 'frente':
        L.placa(larg, alt, (x, y + d, z), 'vidro', face, espessura=0.02)
        L.placa(0.018, alt, (x, y + 2 * d, z), 'metal', face, espessura=0.015)
    else:
        L.placa(larg, alt, (x + d, y, z), 'vidro', face, espessura=0.02)
        L.placa(0.018, alt, (x + 2 * d, y, z), 'metal', face, espessura=0.015)


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    # Corpo da casa
    cx, cy, larg, prof, alt = -0.22, 0.2, 1.02, 0.95, 0.6
    L.caixa((larg, prof, alt), (cx, cy, piso), 'tinta_salmao', chanfro=0.02)
    L.caixa((larg + 0.04, prof + 0.04, 0.05), (cx, cy, piso), 'concreto_escuro')
    L.caixa((larg + 0.06, prof + 0.06, 0.04), (cx, cy, piso + alt - 0.04), 'parede')       # cinta/beiral
    L.telhado(larg, prof, 0.36, (cx, cy, piso + alt), 'telhado_vermelho', beiral=0.1)
    frente = cy - prof / 2
    # Faixa de pedra na fachada, do chão ao beiral
    L.caixa((0.3, 0.04, alt - 0.04), (cx - larg / 2 + 0.15, frente - 0.02, piso), 'pedra', chanfro=0.008)
    for z in (0.16, 0.32, 0.46):
        L.caixa((0.3, 0.012, 0.012), (cx - larg / 2 + 0.15, frente - 0.045, piso + z), 'concreto_escuro')
    # Entrada com moldura saliente e porta
    L.caixa((0.3, 0.05, 0.46), (cx + 0.08, frente - 0.025, piso), 'parede')
    L.placa(0.2, 0.38, (cx + 0.08, frente - 0.05, piso + 0.19), 'madeira_escura', 'frente')
    L.caixa((0.36, 0.2, 0.03), (cx + 0.08, frente - 0.08, piso + 0.46), 'parede')              # marquise
    L.caixa((0.32, 0.14, 0.03), (cx + 0.08, frente - 0.07, piso), 'pedra')                     # degrau
    janela_aluminio(cx + 0.38, frente, piso + 0.34, 0.3, 0.22)
    janela_aluminio(cx + larg / 2, cy - 0.15, piso + 0.34, 0.28, 0.2, 'direita')
    janela_aluminio(cx + larg / 2, cy + 0.25, piso + 0.36, 0.16, 0.12, 'direita')
    fundo = cy + prof / 2
    L.placa(0.3, 0.22, (cx - 0.2, fundo, piso + 0.34), 'metal', 'tras', espessura=0.025)
    L.placa(0.26, 0.18, (cx - 0.2, fundo + 0.012, piso + 0.34), 'vidro', 'tras', espessura=0.02)
    L.placa(0.18, 0.36, (cx + 0.25, fundo, piso + 0.18), 'madeira', 'tras')
    L.placa(0.28, 0.2, (cx - larg / 2, cy, piso + 0.34), 'metal', 'esquerda', espessura=0.025)
    L.placa(0.24, 0.16, (cx - larg / 2 - 0.012, cy, piso + 0.34), 'vidro', 'esquerda', espessura=0.02)
    # Garagem coberta: pilares revestidos de pedra e cobertura de uma água
    gx0, gx1, gy0, gy1 = cx + larg / 2, 0.9, cy - 0.5, cy + 0.42
    gx = (gx0 + gx1) / 2
    L.caixa((gx1 - gx0, gy1 - gy0, 0.012), (gx, (gy0 + gy1) / 2, piso), 'piso')
    for y in (gy0 + 0.04, gy1 - 0.04):
        L.caixa((0.07, 0.07, 0.42), (gx1 - 0.05, y, piso), 'pedra', chanfro=0.006)
    L.caixa((gx1 - gx0 + 0.06, gy1 - gy0 + 0.08, 0.03), (gx - 0.01, (gy0 + gy1) / 2, piso + 0.44),
            'telhado_vermelho', rot=(0, 7, 0))
    L.caixa((0.04, gy1 - gy0 + 0.08, 0.05), (gx1 - 0.03, (gy0 + gy1) / 2, piso + 0.36), 'parede')   # viga
    L.caixa((0.52, 0.9, 0.014), (gx, -0.5, piso), 'concreto')                                   # entrada de carro
    # Caminho, canteiros e jardim
    L.caixa((0.22, 0.42, 0.014), (cx + 0.08, -0.7, piso), 'piso')
    L.caixa((0.34, 0.16, 0.07), (cx - 0.3, frente - 0.12, piso), 'pedra')
    L.arbusto((cx - 0.38, frente - 0.12, piso + 0.07), 0.08, 'verde')
    L.arbusto((cx - 0.22, frente - 0.12, piso + 0.07), 0.07, 'folha')
    L.esfera(0.025, (cx - 0.28, frente - 0.18, piso + 0.13), 'flor_rosa')
    L.arvore((-0.7, -0.6, piso), 0.62, 'verde_escuro')
    L.arbusto((-0.3, -0.75, piso), 0.09, 'verde')
    L.esfera(0.025, (-0.28, -0.8, piso + 0.1), 'flor_amarela')
    # Muro baixo pintado com gradil em cima e portãozinho
    m = 0.9
    for (x0, x1) in ((-m, -0.42), (-0.2, 0.33)):
        L.caixa((x1 - x0, 0.06, 0.12), ((x0 + x1) / 2, -m, piso), 'tinta_salmao', chanfro=0.006)
        L.caixa((x1 - x0, 0.02, 0.02), ((x0 + x1) / 2, -m, piso + 0.24), 'metal_escuro')
        for i in range(int((x1 - x0) / 0.12)):
            x = x0 + 0.06 + i * 0.12
            L.caixa((0.012, 0.012, 0.12), (x, -m, piso + 0.12), 'metal_escuro')
    L.caixa((0.04, 0.06, 0.28), (-0.42, -m, piso), 'pedra')
    L.caixa((0.04, 0.06, 0.28), (-0.2, -m, piso), 'pedra')
    L.caixa((0.2, 0.015, 0.2), (-0.31, -m, piso + 0.04), 'metal_escuro')                       # portãozinho
    for s in (-1, 1):
        L.caixa((0.05, 1.8, 0.12), (s * m, 0, piso), 'tinta_salmao', chanfro=0.006)
    L.caixa((1.8, 0.05, 0.12), (0, m, piso), 'tinta_salmao', chanfro=0.006)


L.principal(__file__, construir)
