"""Garagem econômica: cobertura leve de telha metálica em uma água sobre quatro pilares finos de ferro, laterais
abertas, calha, chão de cimento com a marca dos pneus, um pneu velho encostado e a mangueira enrolada."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    larg, prof = 0.66, 1.08                          # cabe um carro (0,48 × 0,92)
    L.caixa((larg + 0.06, prof + 0.06, 0.03), (0, 0, 0), 'concreto', chanfro=0.01)
    for x in (-0.12, 0.12):                                                     # marcas dos pneus
        L.caixa((0.08, prof - 0.1, 0.003), (x, 0, 0.03), 'concreto_escuro')
    # Pilares: mais altos na frente (-Y), a água cai para os fundos (+Y)
    za, zb = 0.6, 0.52
    for sx in (-1, 1):
        x = sx * (larg / 2 - 0.02)
        L.caixa((0.035, 0.035, za - 0.03), (x, -prof / 2 + 0.03, 0.03), 'metal_escuro')
        L.caixa((0.035, 0.035, zb - 0.03), (x, prof / 2 - 0.03, 0.03), 'metal_escuro')
        L.prisma([(-prof / 2 + 0.03, za), (prof / 2 - 0.03, zb), (prof / 2 - 0.03, zb - 0.04),
                  (-prof / 2 + 0.03, za - 0.04)], 0.035, (x, 0, 0), 'metal_escuro', eixo='X')     # viga lateral
    # Telha metálica com frisos e calha nos fundos
    ang = math.degrees(math.atan2(za - zb, prof))
    zm = (za + zb) / 2
    L.caixa((larg + 0.14, prof + 0.16, 0.018), (0, 0, zm), 'metal', rot=(-ang, 0, 0))
    for i in range(5):
        L.caixa((0.02, prof + 0.16, 0.014), (-larg / 2 + 0.03 + i * (larg + 0.08) / 5 + 0.04, 0, zm + 0.016),
                'metal_escuro', rot=(-ang, 0, 0))
    L.caixa((larg + 0.16, 0.04, 0.035), (0, prof / 2 + 0.09, zb - 0.025), 'concreto_escuro')    # calha
    L.cano((larg / 2 + 0.06, prof / 2 + 0.09, zb - 0.02), (larg / 2 + 0.06, prof / 2 + 0.09, 0.03), 0.012,
           'concreto_escuro', lados=5)
    # Pneu velho encostado no pilar e a mangueira enrolada
    L.anel(0.075, 0.04, 0.05, (0, 0, 0), 'escuro', lados=8, nome='pneu')
    pneu = L._objetos[-1]
    pneu.rotation_euler = (1.4, 0, 0.0)
    pneu.location = (-larg / 2 + 0.06, prof / 2 - 0.08, 0.105)
    L.anel(0.06, 0.035, 0.025, (larg / 2 - 0.03, 0.15, 0.3), 'verde', lados=8)
    L.caixa((0.03, 0.03, 0.04), (larg / 2 - 0.03, 0.15, 0.31), 'metal_escuro')
    # Vaso na entrada
    L.cilindro(0.05, 0.07, (larg / 2 + 0.02, -prof / 2 - 0.02, 0.0), 'telhado_vermelho', lados=6)
    L.arbusto((larg / 2 + 0.02, -prof / 2 - 0.02, 0.07), 0.07, 'verde')


L.principal(__file__, construir)
