"""Loja simples (1×1): lojinha térrea creme com fachada de platibanda azul e faixa de letreiro lisa, porta de
enrolar larga aberta, toldo listrado verde e branco, baldes, vassouras e cadeiras de plástico expostos na
calçada e um quintal com árvore nos fundos."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    L.caixa((1.9, 0.72, 0.012), (0, -0.59, piso), 'concreto')                 # calçada larga
    L.caixa((1.9, 0.06, 0.03), (0, -0.92, piso), 'concreto_escuro')           # meio-fio
    cx, cy, larg, prof, alt = 0.0, 0.2, 1.3, 0.9, 0.62
    frente, direita = cy - prof / 2, cx + larg / 2
    L.caixa((larg, prof, alt), (cx, cy, piso), 'creme', chanfro=0.015)
    L.caixa((larg + 0.02, prof + 0.02, 0.05), (cx, cy, piso), 'concreto_escuro')   # rodapé
    L.telhado(larg - 0.04, prof, 0.26, (cx, cy + 0.04, piso + alt), 'telhado_vermelho', beiral=0.08, eixo='Y')
    # Platibanda (fachada falsa) com letreiro liso
    L.caixa((larg + 0.06, 0.08, 0.34), (cx, frente - 0.02, piso + alt - 0.04), 'telhado_azul', chanfro=0.01)
    L.placa(larg - 0.2, 0.14, (cx, frente - 0.06, piso + alt + 0.14), 'parede', 'frente', espessura=0.02)
    L.placa(0.4, 0.05, (cx - 0.2, frente - 0.07, piso + alt + 0.15), 'vermelho', 'frente', espessura=0.02)
    L.placa(0.22, 0.05, (cx + 0.25, frente - 0.07, piso + alt + 0.15), 'telhado_azul', 'frente', espessura=0.02)
    # Porta de enrolar larga (aberta) e portinha lateral fechada
    C.porta_enrolar(cx - 0.15, frente, piso, 0.78, 0.44, 'metal', aberta=0.85)
    C.porta_enrolar(cx + 0.43, frente, piso, 0.26, 0.44, 'metal')
    # prateleiras vistas pela porta
    for i, cor in enumerate(('vermelho', 'amarelo', 'telhado_verde', 'laranja')):
        L.placa(0.14, 0.05, (cx - 0.42 + i * 0.18, frente - 0.012, piso + 0.18 + (i % 2) * 0.1), cor, 'frente',
                espessura=0.01)
    C.toldo(cx - larg / 2 + 0.02, cx + larg / 2 - 0.02, frente - 0.04, piso + 0.5, prof=0.3,
            cores=('verde', 'parede'), listras=9)
    L.janelas('direita', direita, piso + 0.36, cy - 0.15, cy + 0.3, 1, 0.24, 0.2, moldura='parede')
    L.placa(0.2, 0.38, (cx - 0.3, cy + prof / 2, piso + 0.19), 'madeira_escura', 'tras')
    L.janelas('tras', cy + prof / 2, piso + 0.36, cx + 0.1, cx + 0.5, 1, 0.22, 0.18, moldura='parede')
    # Mercadoria na calçada: pilhas de baldes, vassouras, cadeiras de plástico empilhadas e caixotes
    for i, cor in enumerate(('vermelho', 'telhado_azul', 'amarelo')):
        x = cx - 0.5 + i * 0.13
        for k in range(2):
            L.cilindro(0.045, 0.06, (x, frente - 0.42, piso + 0.01 + k * 0.05), cor, lados=6, r_topo=0.055)
    for x in (cx + 0.02, cx + 0.07):
        L.cano((x, frente - 0.06, piso + 0.012), (x + 0.03, frente - 0.1, piso + 0.36), 0.008, 'madeira', lados=4)
        L.caixa((0.08, 0.03, 0.05), (x, frente - 0.06, piso + 0.012), 'amarelo')
    for k in range(4):
        L.caixa((0.15, 0.15, 0.02), (cx + 0.3, frente - 0.4, piso + 0.09 + k * 0.035), 'vermelho')
    for dx in (-0.065, 0.065):
        for dy in (-0.065, 0.065):
            L.caixa((0.015, 0.015, 0.1), (cx + 0.3 + dx, frente - 0.4 + dy, piso), 'vermelho')
    L.caixa((0.15, 0.02, 0.12), (cx + 0.3, frente - 0.33, piso + 0.2), 'vermelho')
    C.caixote(cx + 0.55, frente - 0.4, piso, 'laranja', larg=0.13, prof=0.1)
    C.caixote(cx + 0.55, frente - 0.4, piso + 0.06, 'verde', larg=0.13, prof=0.1)
    # Quintal: muro baixo nos fundos e laterais, árvore e varal
    for (tam, pos) in (((1.8, 0.05, 0.14), (0, 0.9, piso)), ((0.05, 1.25, 0.14), (-0.9, 0.29, piso)),
                       ((0.05, 1.25, 0.14), (0.9, 0.29, piso))):
        L.caixa(tam, pos, 'parede', chanfro=0.008)
    L.arvore((-0.78, 0.0, piso), 0.6, 'verde')
    L.arbusto((0.78, -0.05, piso), 0.1, 'verde_escuro')
    L.cilindro(0.06, 0.05, (-0.8, -0.8, piso), 'concreto_escuro', lados=6)    # vaso na calçada
    L.arbusto((-0.8, -0.8, piso + 0.05), 0.08, 'folha')


L.principal(__file__, construir)
