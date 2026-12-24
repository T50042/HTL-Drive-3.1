"""Casas geminadas (1×1): duas casinhas térreas coladas, uma amarela-clara e outra rosa, cada uma com seu
telhado de duas águas de frente para a rua, porta colorida, janela, jardinzinho e lixeira na calçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _desgaste as D  # noqa: E402


def casinha(cx, cor, telha, porta, flor, desgaste=None, lateral=None):
    piso = 0.08
    cy, larg, prof, alt = 0.25, 0.82, 1.1, 0.55
    L.caixa((larg, prof, alt), (cx, cy, piso), cor, chanfro=0.015)
    L.caixa((larg + 0.02, prof + 0.02, 0.04), (cx, cy, piso), 'concreto_escuro')
    L.telhado(larg, prof, 0.36, (cx, cy, piso + alt), telha, beiral=0.06, eixo='Y')
    frente = cy - prof / 2
    L.placa(0.18, 0.36, (cx - 0.18, frente, piso + 0.18), porta, 'frente')
    L.janelas('frente', frente, piso + 0.32, cx + 0.05, cx + 0.3, 1, 0.22, 0.2, moldura='parede')
    L.placa(0.12, 0.12, (cx, frente - 0.01, piso + 0.72), 'parede', 'frente')      # óculo no oitão
    L.placa(0.08, 0.08, (cx, frente - 0.02, piso + 0.72), 'vidro', 'frente')
    # Jardinzinho e mureta
    L.caixa((0.82, 0.04, 0.1), (cx, -0.88, piso), 'parede', chanfro=0.006)
    L.arbusto((cx + 0.2, -0.55, piso), 0.1, 'verde')
    if desgaste != 'precario':
        L.esfera(0.025, (cx + 0.22, -0.62, piso + 0.12), flor)
    L.caixa((0.2, 0.55, 0.015), (cx - 0.18, -0.6, piso), 'piso')
    if desgaste:
        z = piso + 0.32
        vaos = {'frente': [(cx - 0.27, cx - 0.09, piso, piso + 0.36), (cx + 0.025, cx + 0.325, z - 0.14, z + 0.14)],
                'direita': [(-0.005, 0.255, 0.28, 0.56), (0.245, 0.505, 0.28, 0.56)]}
        D.paredes(desgaste, (cx, cy), larg, prof, piso, alt, cor, faces=('frente', 'tras', lateral), vaos=vaos,
                  semente=f'geminada{cx}', base=0.04, reboco={'frente': 1, 'tras': 1, lateral: 2})
        D.telhado(desgaste, larg, prof, 0.36, (cx, cy, piso + alt), telha, beiral=0.06, eixo='Y',
                  semente=f'geminada{cx}', buracos=1)


def construir(paredes=('creme', 'flor_rosa'), telhados=('telhado_vermelho', 'telhado_vermelho'), desgaste=None):
    """paredes/telhados = cores das duas casas (esquerda, direita); desgaste = None, 'regular' ou 'precario'
    (ver src/_desgaste.py). Sem argumentos gera o modelo original."""
    precario = desgaste == 'precario'
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'grama', chanfro=0.02)
    casinha(-0.42, paredes[0], telhados[0], 'telhado_azul', 'flor_rosa', desgaste, 'esquerda')
    casinha(0.42, paredes[1], telhados[1], 'verde_escuro', 'flor_amarela', desgaste, 'direita')
    L.janelas('direita', 0.83, 0.42, 0.0, 0.5, 2, 0.18, 0.2, moldura='parede')
    # Lixeirinha e poste de luz na calçada
    L.cilindro(0.05, 0.14, (0.75, -0.75, 0.08 + (0.045 if precario else 0)), 'verde_escuro', lados=6,
               rot=(-80, 0, 30) if precario else (0, 0, 0))
    L.cano((-0.85, -0.82, 0.08), (-0.85, -0.82, 0.85), 0.015, 'metal_escuro', lados=5)
    L.esfera(0.04, (-0.85, -0.82, 0.88), 'metal_escuro' if precario else 'flor_amarela')
    if precario:
        piso, frente = 0.08, 0.25 - 0.55
        D.janela_tapada('frente', frente, -0.42 + 0.175, piso + 0.32, 0.3, 0.28)
        D.janela_tapada('direita', 0.83, 0.375, 0.42, 0.26, 0.28, semente=1)
        for p in ((-0.75, -0.45), (-0.05, -0.75), (0.25, -0.42), (0.78, -0.4), (0.8, 0.8), (-0.8, 0.8)):
            D.mato((p[0], p[1], piso), semente='geminadas')
        D.entulho((-0.3, -0.75, piso), 0.9, semente='geminadas')
        D.entulho((0.55, 0.8, piso), 0.8, semente='geminadas')


L.principal(__file__, construir)
