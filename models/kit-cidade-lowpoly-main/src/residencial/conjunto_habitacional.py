"""Conjunto habitacional (2×2): dois blocos iguais de quatro andares, cor creme com faixas, caixa de escada
terracota no meio da fachada com reservatório no alto, janelas pequenas em fileira, estacionamento com vagas e
carros, playground, bancos, árvores, abrigo de lixo e muro com portão."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _residencial as R  # noqa: E402

_NORMAL = {'frente': (0, -1, 0), 'tras': (0, 1, 0), 'direita': (1, 0, 0), 'esquerda': (-1, 0, 0)}


def janela_plana(face, plano, u, zc, w, h, cor='vidro_escuro'):
    """Janela desenhada na fachada (moldura clara e vidro, dois retângulos finos)."""
    n = _NORMAL[face]
    for (dw, off, c) in ((0.04, 0.003, 'parede'), (0.0, 0.006, cor)):
        a, b, z0, z1 = u - (w + dw) / 2, u + (w + dw) / 2, zc - (h + dw) / 2, zc + (h + dw) / 2
        if face in ('frente', 'tras'):
            y = plano + n[1] * off
            pts = [(a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1)]
        else:
            x = plano + n[0] * off
            pts = [(x, a, z0), (x, b, z0), (x, b, z1), (x, a, z1)]
        R.plano(pts, c, normal=n)


def bloco(cx, cy):
    """Bloco de quatro andares sem elevador: corpo, faixas, caixa de escada, janelas, telhado e reservatório."""
    piso = 0.08
    larg, prof, andar, n = 1.56, 0.62, 0.36, 4
    frente, tras, direita, esquerda = cy - prof / 2, cy + prof / 2, cx + larg / 2, cx - larg / 2
    L.caixa((larg, prof, n * andar), (cx, cy, piso), 'creme')
    L.caixa((larg + 0.03, prof + 0.03, 0.06), (cx, cy, piso), 'concreto_escuro')               # rodapé
    for i in range(1, n):
        L.caixa((larg + 0.025, prof + 0.025, 0.03), (cx, cy, piso + i * andar - 0.015), 'telhado_vermelho')
    topo = piso + n * andar
    L.caixa((larg + 0.04, prof + 0.04, 0.07), (cx, cy, topo), 'parede')                          # platibanda
    L.telhado4(larg - 0.1, prof - 0.1, 0.12, (cx, cy, topo + 0.02), 'concreto_escuro', beiral=0.0)
    # Caixa de escada saliente com ventilação em cada patamar e reservatório no alto
    L.caixa((0.32, 0.08, n * andar + 0.12), (cx, frente - 0.04, piso), 'telhado_vermelho')
    L.caixa((0.42, 0.32, 0.22), (cx, cy - 0.06, topo + 0.12), 'concreto')
    for i in range(1, n):
        janela_plana('frente', frente - 0.08, cx, piso + i * andar + 0.2, 0.14, 0.09, 'concreto_escuro')
    L.placa(0.16, 0.26, (cx, frente - 0.08, piso + 0.13), 'vidro_escuro', 'frente')               # entrada
    L.caixa((0.4, 0.24, 0.03), (cx, frente - 0.14, piso + 0.3), 'concreto_escuro')               # marquise
    # Janelas: duas de cada lado da escada na frente e quatro nos fundos, uma em cada lateral
    for i in range(n):
        z = piso + i * andar + 0.2
        for u in (-0.6, -0.33, 0.33, 0.6):
            janela_plana('frente', frente, cx + u, z, 0.14, 0.14)
        for u in (-0.6, -0.2, 0.2, 0.6):
            janela_plana('tras', tras, cx + u, z, 0.14, 0.14)
        janela_plana('direita', direita, cy, z, 0.12, 0.14)
        janela_plana('esquerda', esquerda, cy, z, 0.12, 0.14)


def construir():
    L.caixa((3.9, 3.9, 0.08), (0, 0, 0), 'grama', chanfro=0.03)
    piso = 0.08
    # Calçadas internas e estacionamento
    R.chao(-1.8, 1.8, 0.25, 0.42, piso + 0.004, 'piso')                      # calçada na frente dos blocos
    R.chao(-0.14, 0.14, -1.85, 0.25, piso + 0.004, 'piso')                   # acesso de pedestres
    R.chao(0.3, 1.85, -1.85, -0.05, piso + 0.004, 'asfalto')                 # estacionamento
    for i in range(5):
        x = 0.42 + i * 0.35
        R.chao(x - 0.01, x + 0.01, -0.55, -0.1, piso + 0.008, 'parede')
    # Dois blocos iguais
    bloco(-0.92, 0.95)
    bloco(0.92, 0.95)
    # Carros nas vagas
    for (x, cor) in ((0.595, 'telhado_azul'), (0.945, 'parede'), (1.645, 'vermelho')):
        R.carro((x, -0.33, piso + 0.008), cor, rot=180, comp=0.42, larg=0.26)
    # Área comum: playground (escorregador e balanço), bancos e árvores
    L.caixa((1.1, 0.9, 0.015), (-1.1, -0.75, piso), 'areia')
    L.caixa((0.16, 0.16, 0.03), (-1.35, -0.48, piso + 0.24), 'telhado_azul')                 # escorregador
    for dx in (-0.06, 0.06):
        L.caixa((0.025, 0.025, 0.24), (-1.35 + dx, -0.42, piso), 'telhado_azul')
    L.caixa((0.12, 0.42, 0.015), (-1.35, -0.72, piso + 0.13), 'amarelo', rot=(33, 0, 0))
    for x in (-0.92, -0.62):
        L.caixa((0.03, 0.03, 0.34), (x, -0.95, piso), 'telhado_azul', rot=(10, 0, 0))
        L.caixa((0.03, 0.03, 0.34), (x, -0.85, piso), 'telhado_azul', rot=(-10, 0, 0))
    L.caixa((0.36, 0.03, 0.03), (-0.77, -0.9, piso + 0.33), 'telhado_azul')
    for x in (-0.84, -0.7):
        L.caixa((0.08, 0.05, 0.015), (x, -0.9, piso + 0.12), 'vermelho')
        L.cano((x, -0.9, piso + 0.135), (x, -0.9, piso + 0.33), 0.004, 'metal_escuro', lados=3)
    for (x, y) in ((-1.3, -0.2), (-0.5, -0.2)):
        L.caixa((0.3, 0.09, 0.07), (x, y, piso), 'madeira')
    for (x, y) in ((-1.7, -1.6), (-0.8, -1.5), (-1.72, -0.05)):
        L.arvore((x, y, piso), 0.8, 'verde')
    L.arbusto((0.3, 0.15, piso), 0.12, 'verde_escuro')
    L.arbusto((-0.3, 0.15, piso), 0.12, 'verde_escuro')
    # Abrigo de lixo na frente
    L.caixa((0.34, 0.2, 0.18), (-0.4, -1.72, piso), 'concreto', chanfro=0.008)
    L.caixa((0.38, 0.24, 0.03), (-0.4, -1.72, piso + 0.18), 'concreto_escuro')
    L.placa(0.28, 0.12, (-0.4, -1.82, piso + 0.08), 'metal_escuro', 'frente')
    # Muro com portão de pedestres e de carros
    yf = -1.88
    for (x0, x1) in ((-1.9, -0.16), (0.16, 0.3)):
        L.caixa((x1 - x0, 0.06, 0.18), ((x0 + x1) / 2, yf, piso), 'parede')
    L.caixa((0.6, 0.06, 0.18), (1.6, yf, piso), 'parede')
    L.caixa((0.95, 0.02, 0.16), (0.8, yf, piso), 'metal_escuro')                            # portão de carros
    L.caixa((0.04, 3.7, 0.18), (-1.9, 0.0, piso), 'parede')
    L.caixa((0.04, 3.7, 0.18), (1.9, 0.0, piso), 'parede')
    L.caixa((3.84, 0.04, 0.18), (0.0, 1.9, piso), 'parede')


L.principal(__file__, construir)
