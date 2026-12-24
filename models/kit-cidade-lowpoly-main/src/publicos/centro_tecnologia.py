"""Centro de Tecnologia (1×1): torre cilíndrica de vidro com anéis brancos e coroa de antenas com radome, ala
baixa branca encostada na torre, com faixa roxa e telhado de painéis solares, e jardim com bancos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    L.caixa((2.0, 2.0, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.14
    L.caixa((1.9, 1.9, 0.06), (0, 0, 0.08), 'piso')
    # Torre cilíndrica de vidro (fundo à direita) com anéis brancos nos andares e núcleo escuro no topo
    tx, ty, r, h = 0.28, 0.3, 0.6, 2.0
    L.cilindro(r, h, (tx, ty, piso), 'vidro', lados=12)
    L.cilindro(r + 0.05, 0.12, (tx, ty, piso), 'parede', lados=12)                          # base
    for i in range(1, 5):
        L.cilindro(r + 0.03, 0.035, (tx, ty, piso + i * h / 5), 'parede', lados=12)
    L.cilindro(r + 0.07, 0.07, (tx, ty, piso + h), 'parede', lados=12)                     # coroa
    L.cilindro(r + 0.07, 0.03, (tx, ty, piso + h - 0.06), 'roxo', lados=12)
    zt = piso + h + 0.07
    L.cilindro(0.3, 0.22, (tx - 0.05, ty + 0.05, zt), 'metal_escuro', lados=8)              # sala técnica
    L.cupula(0.16, (tx + 0.3, ty - 0.15, zt), 'parede', lados=8, aneis=2)                   # radome
    L.cano((tx - 0.05, ty + 0.05, zt + 0.22), (tx - 0.05, ty + 0.05, zt + 0.75), 0.015, 'metal', lados=4)
    L.cano((tx - 0.17, ty + 0.05, zt + 0.55), (tx + 0.07, ty + 0.05, zt + 0.55), 0.008, 'metal', lados=4)
    L.esfera(0.03, (tx - 0.05, ty + 0.05, zt + 0.77), 'vermelho')
    L.caixa((0.04, 0.22, 0.16), (tx + 0.38, ty + 0.3, zt), 'metal', rot=(0, -20, 0))       # antena painel
    # Ala baixa branca (frente à esquerda): faixa roxa, janelas em fita e entrada de vidro
    ax, ay, aw, ad, ah = -0.42, -0.32, 0.95, 0.85, 0.62
    L.caixa((aw, ad, ah), (ax, ay, piso), 'parede', chanfro=0.02)
    fa = ay - ad / 2
    L.caixa((aw + 0.02, ad + 0.02, 0.07), (ax, ay, piso + ah - 0.1), 'roxo')
    L.placa(aw - 0.25, 0.16, (ax + 0.05, fa, piso + 0.34), 'vidro_escuro', 'frente')
    L.placa(0.26, 0.3, (ax - 0.26, fa, piso + 0.15), 'vidro', 'frente')                       # porta
    L.caixa((0.42, 0.22, 0.03), (ax - 0.26, fa - 0.1, piso + 0.32), 'roxo')                   # marquise
    L.placa(ad - 0.5, 0.16, (ax + aw / 2, ay - 0.15, piso + 0.34), 'vidro_escuro', 'direita')
    # Telhado da ala: painéis solares inclinados
    for i in range(2):
        L.caixa((0.36, 0.26, 0.025), (ax - 0.2 + i * 0.4, ay - 0.05, piso + ah + 0.06), 'painel_solar',
                rot=(-18, 0, 0))
        L.caixa((0.04, 0.04, 0.06), (ax - 0.2 + i * 0.4, ay + 0.05, piso + ah), 'metal_escuro')
    # Jardim com bancos na frente
    L.caixa((0.6, 0.26, 0.08), (0.45, -0.78, piso), 'madeira')
    L.arbusto((0.3, -0.78, piso + 0.08), 0.1, 'verde')
    L.arbusto((0.58, -0.78, piso + 0.08), 0.1, 'folha')
    L.caixa((0.3, 0.09, 0.07), (0.62, -0.32, piso), 'madeira')
    L.arvore((-0.78, 0.72, piso), 0.6, 'verde')
    L.arbusto((0.82, 0.82, piso), 0.1, 'verde_escuro')


L.principal(__file__, construir)
