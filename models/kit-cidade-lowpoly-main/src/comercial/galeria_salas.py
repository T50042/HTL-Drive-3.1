"""Galeria de salas (1×1): prédio comercial de dois pavimentos com duas lojas de porta de enrolar no térreo,
passagem central com escada vermelha até a varanda-corredor do primeiro andar, salas com janelas em fita,
pérgola sobre o vão da escada e faixas de letreiro lisas coloridas na mureta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402


def construir():
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.08
    L.caixa((1.9, 0.6, 0.012), (0, -0.65, piso), 'concreto')                  # calçada
    L.caixa((1.9, 0.06, 0.03), (0, -0.92, piso), 'concreto_escuro')           # meio-fio
    t, a = 0.6, 0.55
    z1, z2 = piso + t, piso + t + a
    f0, f1, fundo = -0.42, -0.18, 0.72                                       # frente térreo, frente salas, fundo
    meio = 0.17                                                              # meia largura da passagem
    blocos = ((-0.8, -meio), (meio, 0.8))
    for (xa, xb) in blocos:
        xc, lb = (xa + xb) / 2, xb - xa
        L.caixa((lb, fundo - f0, t), (xc, (f0 + fundo) / 2, piso), 'creme', chanfro=0.012)       # loja
        L.caixa((lb, fundo - f1, a), (xc, (f1 + fundo) / 2, z1), 'parede', chanfro=0.012)        # salas
        L.caixa((lb + 0.04, fundo - f1 + 0.04, 0.09), (xc, (f1 + fundo) / 2, z2), 'parede', chanfro=0.008)  # platibanda
        L.caixa((lb - 0.04, fundo - f1 - 0.04, 0.01), (xc, (f1 + fundo) / 2, z2 + 0.085), 'concreto_escuro')
        L.caixa((lb + 0.02, fundo - f0 + 0.02, 0.05), (xc, (f0 + fundo) / 2, piso), 'concreto_escuro')  # rodapé
    # Fundo da passagem (dois pavimentos), piso da passagem e pérgola sobre o vão da escada
    L.caixa((2 * meio, 0.08, t + a), (0, fundo - 0.04, piso), 'parede')
    L.caixa((2 * meio, fundo - f0, 0.014), (0, (f0 + fundo) / 2, piso), 'piso')
    for y in (0.05, 0.3, 0.55):
        L.caixa((2 * meio + 0.04, 0.03, 0.03), (0, y, z2 + 0.05), 'concreto_escuro')
    # Escada central de cimento vermelho: sobe do fundo da passagem até o corredor da frente
    C.escada(0, fundo - 0.1, f1 + 0.02, piso, z1, 2 * meio - 0.02, 'telhado_vermelho', degraus=7)
    # Varanda-corredor do primeiro andar (laje em balanço que também faz de marquise das lojas)
    L.caixa((1.64, f1 - f0 + 0.08, 0.05), (0, (f0 + f1) / 2 - 0.04, z1 - 0.05), 'concreto', chanfro=0.008)
    L.caixa((1.64, 0.03, 0.1), (0, f0 - 0.065, z1), 'parede')                                  # mureta
    for x in (-0.81, 0.81):
        L.caixa((0.03, f1 - f0 + 0.06, 0.1), (x, (f0 + f1) / 2 - 0.03, z1), 'parede')
    L.caixa((1.64, 0.02, 0.015), (0, f0 - 0.065, z1 + 0.2), 'metal_escuro')                    # corrimão
    for i in range(7):
        L.caixa((0.015, 0.015, 0.1), (-0.78 + i * 0.26, f0 - 0.065, z1 + 0.1), 'metal_escuro')
    # Térreo: portas de enrolar e faixas de letreiro lisas
    for (xa, xb), cor, aberta in zip(blocos, ('verde', 'laranja'), (0.85, 0.0)):
        xc = (xa + xb) / 2
        C.porta_enrolar(xc, f0, piso, 0.46, 0.4, 'metal', aberta=aberta)
        L.placa(0.6, 0.07, (xc, f0 - 0.08, z1 + 0.06), cor, 'frente', espessura=0.02)          # letreiro na mureta
    L.placa(0.6, 0.3, (0.8, 0.0, piso + 0.24), 'vidro', 'direita')                            # vitrine lateral
    # Primeiro andar: porta de cada sala e janelas em fita (frente e lateral)
    for (xa, xb) in blocos:
        L.placa(0.15, 0.36, (xa + 0.12 if xa < 0 else xb - 0.12, f1, z1 + 0.2), 'madeira_escura', 'frente')
        xs = (xa + 0.24, xb - 0.04) if xa < 0 else (xa + 0.04, xb - 0.24)
        L.placa(xs[1] - xs[0], 0.16, ((xs[0] + xs[1]) / 2, f1, z1 + 0.3), 'vidro_escuro', 'frente')
        L.placa(xs[1] - xs[0] + 0.04, 0.025, ((xs[0] + xs[1]) / 2, f1, z1 + 0.21), 'concreto', 'frente')
    L.placa(0.84, 0.16, (0.8, (f1 + fundo) / 2, z1 + 0.3), 'vidro_escuro', 'direita')
    L.placa(0.88, 0.025, (0.8, (f1 + fundo) / 2, z1 + 0.21), 'concreto', 'direita')
    L.placa(0.84, 0.16, (-0.8, (f1 + fundo) / 2, z1 + 0.3), 'vidro_escuro', 'esquerda')
    for (xa, xb) in blocos:
        L.placa(xb - xa - 0.12, 0.14, ((xa + xb) / 2, fundo, z1 + 0.3), 'vidro_escuro', 'tras')
        L.placa(0.18, 0.36, ((xa + xb) / 2, fundo, piso + 0.18), 'metal_escuro', 'tras')        # portas dos fundos
    # Ar-condicionado das salas e caixa d'água
    for x in (-0.35, 0.35):
        L.caixa((0.14, 0.07, 0.09), (x, f1 - 0.035, z1 + 0.42), 'concreto')
    L.cilindro(0.12, 0.14, (0.5, 0.4, z2 + 0.09), 'cano', lados=10, r_topo=0.1)
    # Fundos: canteiro, arbustos; calçada: árvore
    for x in (-0.6, 0.0, 0.6):
        L.arbusto((x, 0.85, piso), 0.09, 'verde_escuro' if x else 'verde')
    L.arvore((-0.82, -0.8, piso), 0.5, 'verde')
    L.cilindro(0.025, 0.4, (0.85, -0.8, piso), 'metal_escuro', lados=5)                       # poste baixo
    L.caixa((0.12, 0.04, 0.04), (0.82, -0.8, piso + 0.4), 'metal_escuro')


L.principal(__file__, construir)
