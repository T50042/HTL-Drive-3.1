"""Prédio de apartamentos (1×1): quatro andares creme com faixas terracota, sacadas com guarda-corpo de vidro
na frente, entrada com marquise, caixa d'água no telhado, bicicletas e canteiros na calçada."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _desgaste as D  # noqa: E402


def construir(parede='creme', faixa='telhado_vermelho', desgaste=None):
    """parede/faixa = cores da PALETA (fachada e faixas entre andares); desgaste = None, 'regular' ou
    'precario' (ver src/_desgaste.py). Sem argumentos gera o modelo original."""
    precario = desgaste == 'precario'
    L.caixa((1.9, 1.9, 0.08), (0, 0, 0), 'piso', chanfro=0.02)
    piso = 0.08
    cy, larg, prof, andar = 0.15, 1.4, 1.25, 0.45
    L.caixa((larg, prof, 0.4), (0, cy, piso), 'concreto', chanfro=0.02)               # térreo
    for i in range(4):
        z = piso + 0.4 + i * andar
        L.caixa((larg, prof, andar), (0, cy, z), parede, chanfro=0.015)
        L.caixa((larg + 0.03, prof + 0.03, 0.04), (0, cy, z), faixa)                  # faixa
        frente = cy - prof / 2
        L.janelas('frente', frente, z + 0.24, -0.6, -0.1, 2, 0.16, 0.2, moldura='parede')
        L.placa(0.36, 0.28, (0.32, frente, z + 0.22), 'vidro_escuro', 'frente')       # porta da sacada
        L.caixa((0.48, 0.2, 0.03), (0.32, frente - 0.1, z + 0.04), 'parede')          # laje da sacada
        if not (precario and i == 2):                                                # vidro quebrado no 3º
            L.caixa((0.48, 0.015, 0.12), (0.32, frente - 0.195, z + 0.07), 'vidro')
        L.janelas('direita', larg / 2, z + 0.24, cy - 0.4, cy + 0.4, 3, 0.16, 0.2, moldura='parede')
    topo = piso + 0.4 + 4 * andar
    L.caixa((larg + 0.06, prof + 0.06, 0.06), (0, cy, topo), 'concreto_escuro')
    # Caixa d'água e casa de máquinas
    L.caixa((0.5, 0.45, 0.3), (-0.3, cy + 0.2, topo + 0.06), 'parede', chanfro=0.015)
    L.caixa((0.42, 0.36, 0.2), (-0.3, cy + 0.2, topo + 0.36), 'telhado_azul', chanfro=0.015)
    L.caixa((0.26, 0.26, 0.18), (0.35, cy + 0.25, topo + 0.06), 'concreto')
    # Entrada com marquise
    frente = cy - prof / 2
    L.placa(0.34, 0.3, (-0.2, frente, piso + 0.16), 'vidro_escuro', 'frente')
    L.caixa((0.6, 0.35, 0.04), (-0.2, frente - 0.16, piso + 0.34), 'metal_escuro', rot=(0, 5 if precario else 0, 0))
    L.janelas('frente', frente, piso + 0.22, 0.2, 0.6, 2, 0.14, 0.18, moldura='parede')
    # Calçada: canteiros e bicicletário
    for x in (-0.75, 0.75):
        L.caixa((0.3, 0.3, 0.08), (x, -0.75, piso), 'madeira')
        if precario:
            D.mato((x, -0.75, piso + 0.08), 0.28, semente='predio')
        else:
            L.arbusto((x, -0.75, piso + 0.08), 0.12, 'verde')
    if not precario:
        for x in (0.25, 0.4):
            L.cano((x, -0.78, piso), (x, -0.78, piso + 0.12), 0.012, 'amarelo', lados=4)

    # Estado de conservação
    if desgaste:
        z0 = piso + 0.4
        vf, vd = [], []
        for i in range(4):
            z = z0 + i * andar
            vf += [(-0.62, 0.62, z, z + 0.05), (-0.595, -0.355, z + 0.1, z + 0.38), (-0.345, -0.105, z + 0.1, z + 0.38),
                   (0.08, 0.56, z + 0.04, z + 0.36)]
            vd += [(-0.67, 0.67, z, z + 0.05)]
            vd += [(c - 0.12, c + 0.12, z + 0.1, z + 0.38) for c in (-0.117, 0.15, 0.417)]
        n = 3 if precario else 2
        D.paredes(desgaste, (0, cy), larg, prof, z0, 4 * andar, parede, vaos={'frente': vf, 'direita': vd},
                  semente='predio', base=0.0, umidade=False, faixas=n,
                  reboco={'frente': 2, 'direita': 3}, tam=1.3)
        vt = {'frente': [(-0.39, 0.62, piso, piso + 0.4)], 'direita': []}
        D.paredes(desgaste, (0, cy), larg, prof, piso, 0.4, 'concreto', vaos=vt, semente='predio_terreo',
                  base=0.0, faixas=0, reboco={'frente': 0, 'direita': 1, 'tras': 0, 'esquerda': 0})
    if precario:
        frente = cy - prof / 2
        D.janela_tapada('frente', frente, -0.475, piso + 0.4 + andar + 0.24, 0.24, 0.28, 1, tabuas=2)
        D.janela_tapada('frente', frente, 0.32, piso + 0.4 + 3 * andar + 0.22, 0.36, 0.28, 2)   # porta da sacada
        D.mato((-0.8, 0.8, piso), 0.26, semente='predio')
        D.mato((0.8, 0.6, piso), 0.24, semente='predio')
        D.entulho((0.35, -0.72, piso), semente='predio')


L.principal(__file__, construir)
