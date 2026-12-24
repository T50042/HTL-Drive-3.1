"""Areal na Beira do Rio (2×2, meia peça de rio): a draga flutuante chupa a areia do fundo e manda pelo tubo
com boias até os montes de areia na margem, de onde a água barrenta escorre de volta; o caminhão basculante sai
carregado, o barranco sem mata desmorona em camadas de terra e areia e a pluma barrenta suja o rio, enquanto o
trecho com mata ciliar à esquerda segura a margem.

Impacto no rio: tirar areia do leito aprofunda e alarga o canal, a água fica turva (a lama tapa a luz e o
oxigênio de peixes e plantas), a margem sem mata ciliar desaba e o sedimento vai assorear o rio mais abaixo.
Por isso o areal precisa de licença, limite de volume, distância da margem e recomposição da mata ciliar."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402


AGUA = 0.1          # nível do rio
CHAO = 0.36         # topo da margem
MARGEM = -0.3       # onde a margem encontra a água


def construir():
    # Rio na frente (o lote inteiro tem o leito; a margem sobe atrás)
    L.caixa((4.0, 4.0, AGUA), (0, 0, 0), 'agua_funda')
    # Margem: areia embaixo, terra e grama por cima
    prof = 2.0 - MARGEM
    yc = MARGEM + prof / 2
    L.caixa((4.0, prof, 0.22), (0, yc, 0), 'areia')
    L.caixa((4.0, prof, 0.11), (0, yc, 0.22), 'terra')
    L.caixa((1.5, prof + 0.24, 0.03), (-1.25, yc - 0.12, 0.33), 'grama')                    # trecho preservado
    L.caixa((2.5, prof - 0.25, 0.03), (0.75, yc + 0.12, 0.33), 'areia')                     # pátio do areal
    # Trecho com mata ciliar: talude suave e verde até a água, árvores na beira
    L.prisma([(-0.35, AGUA), (0.0, AGUA), (0.0, CHAO), (-0.12, CHAO)], 1.5, (-1.25, MARGEM, 0), 'grama',
             eixo='X')
    for (x, y, h) in ((-1.75, -0.15, 0.8), (-1.25, 0.05, 0.7), (-0.75, -0.2, 0.75), (-1.6, 0.55, 0.6)):
        A.arvore((x, y, CHAO), h, 'verde_escuro')
    A.moita((-1.0, -0.35, AGUA + 0.08), 0.12, 'verde')
    A.arvore((-1.2, 1.5, CHAO), 0.85, 'verde')
    A.moita((-0.75, 1.0, CHAO), 0.13, 'folha')
    # Barranco erodido: a margem recuou em degraus, com camadas expostas e torrões caídos na água
    for (x0, x1, recuo) in ((-0.5, 0.3, 0.15), (0.3, 1.2, 0.3), (1.2, 2.0, 0.08)):
        L.caixa((x1 - x0, 0.05, 0.25), ((x0 + x1) / 2, MARGEM + recuo - 0.025, AGUA), 'terra')
    L.caixa((2.5, 0.3, 0.12), (0.75, MARGEM + 0.05, 0), 'areia')                              # pé do barranco
    for (x, y, r, cor) in ((0.0, -0.4, 0.12, 'terra'), (0.65, -0.32, 0.1, 'areia'), (1.0, -0.42, 0.13, 'terra'),
                           (1.6, -0.38, 0.09, 'terra')):
        L.esfera(r, (x, y, AGUA), cor, escala=(1.3, 1, 0.7), sub=0)
    # Árvore caída no barranco: tronco tombado com a copa na água
    L.cano((0.55, -0.05, CHAO - 0.05), (0.75, -0.6, AGUA + 0.05), 0.04, 'madeira', lados=4)
    L.esfera(0.2, (0.8, -0.72, AGUA + 0.05), 'verde', escala=(1.2, 1, 0.6), sub=0)

    # Montes de areia e a canaleta de água barrenta voltando ao rio
    for (x, y, r, h) in ((1.35, 1.0, 0.55, 0.45), (0.4, 0.7, 0.4, 0.32), (1.55, 0.2, 0.35, 0.26)):
        L.cone(r, h, (x, y, CHAO), 'areia', lados=7)
    L.caixa((0.16, 1.0, 0.012), (1.8, 0.0, CHAO - 0.01), 'agua_barrenta', rot=(0, 0, -6))
    L.caixa((0.16, 0.3, 0.012), (1.85, -0.38, AGUA + 0.02), 'agua_barrenta', rot=(-35, 0, 0))

    # Draga flutuante: flutuadores, convés, casa da bomba, chaminé e o tubo de sucção no fundo
    dx, dy = 0.55, -1.25
    for s in (-1, 1):
        L.cilindro(0.08, 0.95, (dx - 0.475, dy + s * 0.2, AGUA + 0.02), 'laranja', lados=6, rot=(0, 90, 0))
    L.caixa((1.0, 0.55, 0.05), (dx, dy, AGUA + 0.09), 'metal_escuro')
    L.caixa((0.42, 0.36, 0.28), (dx + 0.15, dy + 0.02, AGUA + 0.14), 'parede', chanfro=0.015)
    L.caixa((0.48, 0.42, 0.04), (dx + 0.15, dy + 0.02, AGUA + 0.42), 'telhado_azul')
    L.placa(0.2, 0.12, (dx + 0.15, dy - 0.16, AGUA + 0.36), 'vidro', 'frente')
    L.cano((dx + 0.28, dy + 0.1, AGUA + 0.42), (dx + 0.28, dy + 0.1, AGUA + 0.62), 0.03, 'escuro', lados=5)
    L.cano((dx - 0.3, dy, AGUA + 0.2), (dx - 0.75, dy - 0.15, AGUA - 0.05), 0.04, 'metal_escuro', lados=5)
    L.caixa((0.18, 0.18, 0.06), (dx - 0.3, dy, AGUA + 0.14), 'amarelo')                         # guincho
    # Tubo de recalque com boias até o monte de areia na margem
    pts = [(dx + 0.15, dy + 0.27, AGUA + 0.05), (1.15, -0.75, AGUA + 0.05), (1.3, -0.35, AGUA + 0.05),
           (1.3, 0.0, CHAO + 0.05), (1.3, 0.55, CHAO + 0.45)]
    for p1, p2 in zip(pts, pts[1:]):
        L.cano(p1, p2, 0.035, 'escuro', lados=5)
    for (x, y) in ((0.92, -0.9), (1.22, -0.55)):
        L.cilindro(0.06, 0.08, (x, y, AGUA), 'laranja', lados=6)
    # Pluma de lama em volta da draga e descendo o rio
    for (x, y, sx, sy, g) in ((0.4, -1.2, 1.3, 0.85, 10), (-0.55, -1.0, 1.1, 0.55, -8), (-1.5, -0.95, 0.9, 0.4, 4)):
        L.caixa((sx, sy, 0.006), (x, y, AGUA), 'agua_barrenta', rot=(0, 0, g))

    # Caminhão basculante carregado de areia e a guarita
    A.caminhao((0.5, 1.62, CHAO), giro=-90, tipo='basculante', cor='vermelho', carga='areia',
               cor_cacamba='amarelo')
    L.caixa((0.42, 0.36, 0.36), (1.6, 1.65, CHAO), 'creme', chanfro=0.015)
    L.prisma([(-0.24, 0), (0.24, 0), (0.24, 0.06), (-0.24, 0.12)], 0.48, (1.6, 1.65, CHAO + 0.36),
             'telhado_vermelho', eixo='X')
    L.placa(0.12, 0.24, (1.6, 1.47, CHAO + 0.26), 'madeira', 'frente')


L.principal(__file__, construir)
