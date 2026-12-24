"""Prédio alto residencial (1×1): torre de oito andares revestida de pastilha verde-água com sacadas redondas
brancas empilhadas na quina, faixa branca da escada, térreo de pedra com marquise, caixa d'água e painéis solares no
topo e jardim na calçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402



def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'piso', chanfro=0.02)
    piso = 0.08
    cy, larg, prof, andar, n = 0.22, 1.2, 1.15, 0.36, 8
    frente, direita = cy - prof / 2, larg / 2
    # Térreo de pedra com vitrine escura e marquise branca
    L.caixa((larg, prof, 0.42), (0, cy, piso), 'pedra', chanfro=0.015)
    L.placa(0.75, 0.32, (-0.12, frente, piso + 0.2), 'vidro_escuro', 'frente')
    L.placa(0.2, 0.34, (0.42, frente, piso + 0.19), 'madeira_escura', 'frente')               # portaria
    L.caixa((1.0, 0.36, 0.04), (-0.05, frente - 0.16, piso + 0.42), 'parede', chanfro=0.01)
    z0 = piso + 0.42
    # Torre de pastilha verde-água e faixa branca da escada (janelinhas estreitas)
    L.caixa((larg, prof, n * andar), (0, cy, z0), 'pastilha_verde_agua', chanfro=0.02)
    L.caixa((0.16, 0.05, n * andar + 0.12), (-0.46, frente - 0.015, z0), 'parede')
    L.caixa((0.05, 0.02, n * andar - 0.2), (-0.46, frente - 0.045, z0 + 0.1), 'vidro')
    for i in range(n):
        z = z0 + i * andar
        # janelas em fita na frente e na lateral
        L.caixa((0.3, 0.03, 0.2), (-0.1, frente - 0.005, z + 0.09), 'vidro')
        L.caixa((0.03, 0.34, 0.2), (direita + 0.005, cy + 0.12, z + 0.09), 'vidro')
        L.caixa((0.7, 0.03, 0.2), (0.05, cy + prof / 2 + 0.005, z + 0.09), 'vidro')              # fundos
        L.caixa((0.03, 0.5, 0.2), (-direita - 0.005, cy, z + 0.09), 'vidro')                     # lado esquerdo
        # sacada redonda na quina: laje e peitoril brancos numa peça só
        L.cilindro(0.34, 0.14, (direita, frente, z), 'parede', lados=10)
    topo = z0 + n * andar
    # Coroamento: laje com beiral, sacada-terraço redonda, casa de máquinas, caixa d'água e painéis
    L.caixa((larg + 0.08, prof + 0.08, 0.06), (0, cy, topo), 'parede', chanfro=0.01)
    L.cilindro(0.36, 0.06, (direita, frente, topo), 'parede', lados=10)
    L.caixa((0.4, 0.4, 0.3), (-0.3, cy + 0.25, topo + 0.06), 'parede', chanfro=0.01)
    L.caixa((0.44, 0.44, 0.04), (-0.3, cy + 0.25, topo + 0.36), 'pastilha_verde_agua')
    L.cilindro(0.15, 0.2, (-0.3, cy + 0.25, topo + 0.4), 'cano', lados=8)                      # caixa d'água
    for x in (0.12, 0.4):
        L.caixa((0.24, 0.4, 0.03), (x, cy + 0.12, topo + 0.12), 'metal', rot=(-25, 0, 0))
        L.caixa((0.21, 0.36, 0.01), (x, cy + 0.115, topo + 0.145), 'painel_solar', rot=(-25, 0, 0))
        L.caixa((0.03, 0.03, 0.12), (x, cy + 0.27, topo + 0.06), 'metal_escuro')
    # Jardim na calçada
    L.caixa((1.0, 0.22, 0.08), (0.35, -0.82, piso), 'madeira')
    for x, cor in ((0.0, 'verde'), (0.35, 'folha'), (0.7, 'verde_escuro')):
        L.arbusto((x, -0.82, piso + 0.08), 0.1, cor)
    L.arvore((-0.76, -0.78, piso), 0.6, 'verde')


L.principal(__file__, construir)
