"""Casa médio-alto padrão (1×1): casa térrea branca isolada no lote, em volumes retos com platibanda que esconde o
telhado, grande caixilho de madeira com pano de vidro na fachada, laje em balanço cobrindo a vaga do carro,
muro alto com portão de correr de lâminas, portãozinho e jardim com palmeiras."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def palmeira(x, y, z, h=0.6):
    """Palmeira de jardim: tronco fino e cinco folhas compridas inclinadas."""
    L.cilindro(0.025, h, (x, y, z), 'madeira', lados=5, r_topo=0.018)
    for i in range(5):
        a = i * 72
        L.caixa((0.06, 0.24, 0.015), (x, y, z + h - 0.03), 'verde', rot=(-28, 0, a))


def volume_platibanda(x0, x1, y0, y1, alt, cor, telha_alt=0.05):
    """Volume reto com platibanda: a parede sobe acima da laje e esconde um telhado baixo de fibrocimento."""
    cx, cy, lx, ly = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    L.caixa((lx, ly, alt), (cx, cy, 0.08), cor, chanfro=0.012)
    z = 0.08 + alt
    e = 0.05
    for (sx, sy, px, py) in ((lx, e, cx, y0 + e / 2), (lx, e, cx, y1 - e / 2),
                             (e, ly - 2 * e, x0 + e / 2, cy), (e, ly - 2 * e, x1 - e / 2, cy)):
        L.caixa((sx, sy, 0.1), (px, py, z), cor)
        L.caixa((sx + 0.02, sy + 0.02, 0.02), (px, py, z + 0.1), 'concreto')                    # rufo
    L.telhado(lx - 2 * e - 0.02, ly - 2 * e - 0.02, telha_alt, (cx, cy, z), 'concreto_escuro', beiral=0, eixo='X')


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    # Volume principal e volume lateral recuado
    volume_platibanda(-0.72, 0.22, -0.12, 0.66, 0.62, 'parede')
    volume_platibanda(0.22, 0.72, 0.12, 0.66, 0.48, 'concreto_escuro')
    frente = -0.12
    # Caixilho saliente de madeira com o pano de vidro da sala
    L.caixa((0.5, 0.08, 0.04), (-0.4, frente - 0.04, piso + 0.06), 'madeira')
    L.caixa((0.5, 0.08, 0.04), (-0.4, frente - 0.04, piso + 0.56), 'madeira')
    for x in (-0.63, -0.17):
        L.caixa((0.04, 0.08, 0.54), (x, frente - 0.04, piso + 0.06), 'madeira')
    L.placa(0.42, 0.46, (-0.4, frente, piso + 0.33), 'vidro_escuro', 'frente', espessura=0.02)
    L.placa(0.015, 0.46, (-0.4, frente - 0.02, piso + 0.33), 'escuro', 'frente', espessura=0.015)
    # Porta pivotante alta e marquise
    L.placa(0.16, 0.46, (0.04, frente, piso + 0.23), 'madeira_escura', 'frente')
    L.caixa((0.3, 0.22, 0.03), (0.04, frente - 0.1, piso + 0.5), 'escuro')
    L.caixa((0.22, 0.1, 0.025), (0.04, frente - 0.06, piso), 'concreto')
    # Laje em balanço sobre a vaga do carro, com pilar fino
    L.caixa((0.56, 0.72, 0.05), (0.5, -0.24, piso + 0.43), 'parede')
    L.caixa((0.04, 0.04, 0.43), (0.74, -0.55, piso), 'escuro')
    L.caixa((0.52, 0.02, 0.06), (0.5, -0.6, piso + 0.42), 'madeira')
    L.placa(0.3, 0.12, (0.72, 0.4, piso + 0.36), 'vidro_escuro', 'direita')
    L.placa(0.1, 0.4, (0.22, 0.0, piso + 0.36), 'vidro_escuro', 'direita')             # janela em fita
    # Janelas altas nas laterais e no fundo
    for y in (0.15, 0.45):
        L.placa(0.08, 0.4, (-0.72, y, piso + 0.34), 'vidro_escuro', 'esquerda')
    L.placa(0.6, 0.18, (-0.25, 0.66, piso + 0.44), 'vidro_escuro', 'tras')
    L.placa(0.3, 0.14, (0.47, 0.66, piso + 0.34), 'vidro_escuro', 'tras')
    # Piso da vaga, caminho e jardim
    L.caixa((0.6, 0.88, 0.014), (0.5, -0.46, piso), 'piso')
    L.caixa((0.22, 0.7, 0.014), (0.04, -0.52, piso), 'concreto')
    palmeira(-0.75, -0.62, piso, 0.6)
    palmeira(-0.5, -0.72, piso, 0.42)
    L.arbusto((-0.25, -0.35, piso), 0.09, 'verde_escuro')
    L.arbusto((-0.62, -0.3, piso), 0.08, 'folha')
    L.arvore((0.68, 0.74, piso), 0.5, 'verde_escuro')
    # Muro alto com portão de correr de lâminas e portãozinho
    m, h = 0.92, 0.26
    L.caixa((0.82, 0.05, h), (-0.51, -m, piso), 'parede', chanfro=0.006)
    L.caixa((0.82, 0.055, 0.03), (-0.51, -m, piso + h), 'concreto')
    L.caixa((0.06, 0.06, h + 0.04), (-0.07, -m, piso), 'concreto_escuro')
    L.caixa((0.06, 0.06, h + 0.04), (0.17, -m, piso), 'concreto_escuro')
    L.caixa((0.18, 0.03, h - 0.02), (0.05, -m, piso + 0.01), 'escuro')                     # portãozinho
    L.caixa((0.74, 0.04, h - 0.02), (0.55, -m, piso + 0.01), 'metal_escuro')                # portão de correr
    for i in range(4):
        L.caixa((0.74, 0.012, 0.014), (0.55, -m - 0.02, piso + 0.05 + i * 0.055), 'escuro')
    for s in (-1, 1):
        L.caixa((0.05, 2 * m - 0.05, h), (s * m, 0.025, piso), 'parede', chanfro=0.006)
    L.caixa((2 * m, 0.05, h), (0, m, piso), 'parede', chanfro=0.006)
    L.esfera(0.025, (-0.3, -m - 0.012, piso + 0.2), 'amarelo', escala=(1, 0.6, 1))           # arandela


L.principal(__file__, construir)
