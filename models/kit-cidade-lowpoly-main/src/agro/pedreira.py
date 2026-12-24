"""Pedreira (3×3): morro verde de encostas irregulares, com mata no alto e nas costas, mordido na frente por
uma cava de bancadas escalonadas de rocha cinza que se abre para o pátio; no pátio, os blocos detonados e a
escavadeira carregando, o britador amarelo no alto da estrutura com a peneira e as esteiras que levam a pedra às
pilhas de brita e pó de pedra, nuvens de poeira, aspersores de água que seguram o pó, o caminhão basculante
saindo carregado e a lagoa de decantação da água de chuva."""
import math
import os
import sys

import bmesh

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _agro as A  # noqa: E402

PISO = A.PISO

# Malha do morro: colunas em X e linhas em Y alinhadas com as bordas da cava e das bancadas
XS = [-3.0, -2.55, -2.2, -1.85, -1.7, -1.0, -0.3, -0.15, 0.3, 0.85, 1.4]
YS = [-0.6, -0.3, -0.2, 0.4, 0.52, 1.1, 1.22, 1.85, 2.3, 2.65, 3.0]
CAVA_X = (4, 5, 6)                  # colunas no fundo da cava (bancadas)
BORDA_X = (3, 7)                    # colunas da beira da cava (alto das paredes de rocha)
BANCADA = [PISO, PISO, 0.5, 0.5, 0.92, 0.92, 1.34, 1.34]   # altura das bancadas em cada linha (até y 1,85)


def altura_morro(x, y):
    """Encosta natural: sobe do pátio para o alto (y ~ 2) e desce de novo para as costas e os lados."""
    if x < -2.2:
        fx = max(0.0, (x + 3.0) / 0.8)
    elif x <= 0.3:
        fx = 1.0
    else:
        fx = max(0.0, (1.4 - x) / 1.1)
    y = max(y, -0.6)
    fy = ((y + 0.6) / 2.6) ** 0.7 if y <= 2.0 else max(0.0, 3.0 - y) ** 0.8
    return PISO + 1.55 * fx * fy


def morro():
    """Malha de alturas: grama/verde por fora (cor pela inclinação), rocha na cava (berma clara, face escura)."""
    nx, ny = len(XS), len(YS)
    z = [[0.0] * ny for _ in range(nx)]
    for i, x in enumerate(XS):
        for k, y in enumerate(YS):
            borda_lote = i in (0, nx - 1) or k in (0, ny - 1)
            if borda_lote:
                h = PISO
            elif i in CAVA_X and k < len(BANCADA):
                h = BANCADA[k]
            else:
                ruido = (((i * 37 + k * 91) % 7) - 3) * 0.035
                h = altura_morro(x, y) + ruido
                if i in BORDA_X and k < len(BANCADA):
                    h = max(h, BANCADA[k] + 0.14)
            z[i][k] = h
    tris = {}
    for i in range(nx - 1):
        for k in range(ny - 1):
            a = (XS[i], YS[k], z[i][k])
            b = (XS[i + 1], YS[k], z[i + 1][k])
            c = (XS[i + 1], YS[k + 1], z[i + 1][k + 1])
            d = (XS[i], YS[k + 1], z[i][k + 1])
            cava = 3 <= i <= 6 and k <= 7
            for t in ((a, b, c), (a, c, d)):
                u = [t[1][j] - t[0][j] for j in range(3)]
                v = [t[2][j] - t[0][j] for j in range(3)]
                n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
                nz = n[2] / (math.sqrt(sum(q * q for q in n)) or 1)
                if cava:
                    cor = 'pedra' if nz > 0.9 else 'concreto_escuro'
                else:
                    cor = 'grama' if nz > 0.82 else 'verde'
                tris.setdefault(cor, []).append(t)
    for cor, lista in tris.items():
        bm = bmesh.new()
        for t in lista:
            bm.faces.new([bm.verts.new(p) for p in t])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        L._objeto(bm, cor, 'morro')


def esteira(p1, p2, carga='pedra'):
    """Correia transportadora reta de p1 (baixo) a p2 (alto), com brita em cima e um cavalete no alto."""
    dx, dy, dz = p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2]
    hor = math.hypot(dx, dy)
    comp = math.hypot(hor, dz)
    meio = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, (p1[2] + p2[2]) / 2)
    with A.grupo(meio, math.degrees(math.atan2(dy, dx)) - 90):
        inc = math.degrees(math.atan2(dz, hor))
        L.caixa((0.14, comp, 0.05), (0, 0, -0.03), 'metal_escuro', rot=(inc, 0, 0))
        L.caixa((0.1, comp - 0.08, 0.02), (0, 0, 0.02), carga, rot=(inc, 0, 0))
    for (x, y) in ((p2[0], p2[1]), ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)):
        z = p2[2] if (x, y) == (p2[0], p2[1]) else meio[2]
        L.caixa((0.04, 0.04, z - PISO - 0.05), (x, y, PISO), 'metal_escuro')


def construir():
    L.caixa((6.0, 6.0, PISO), (0, 0, 0), 'grama', chanfro=0.03)
    L.caixa((4.4, 3.3, 0.01), (0.7, -1.3, PISO), 'piso')                                    # pátio
    L.caixa((1.6, 3.6, 0.01), (2.15, 1.15, PISO), 'piso')                                   # área do britador

    # O morro com a cava na frente e a mata no alto, nas costas e nos lados
    morro()
    for (x, y) in ((-2.4, 2.1), (-1.3, 2.45), (-0.2, 2.15), (0.55, 1.2), (-2.45, 0.6)):
        h = altura_morro(x, y) - 0.06
        A.arvore((x, y, h), 0.65 if y > 1.5 else 0.55, 'verde_escuro' if x < 0 else 'verde')

    # Blocos detonados no pé da cava e a escavadeira carregando
    for (x, y, r, cor) in ((-1.25, -0.5, 0.15, 'pedra'), (-0.75, -0.6, 0.12, 'concreto_escuro'),
                           (-1.55, -0.75, 0.11, 'concreto_escuro')):
        L.esfera(r, (x, y, PISO + r * 0.6), cor, escala=(1.2, 1, 0.8), sub=0)
    with A.grupo((-0.95, -1.35), 160):
        for s in (-1, 1):
            L.caixa((0.1, 0.5, 0.1), (s * 0.15, 0, 0), 'escuro')               # esteiras
        L.caixa((0.36, 0.42, 0.14), (0, 0.02, 0.1), 'amarelo')
        L.caixa((0.18, 0.18, 0.18), (-0.08, -0.1, 0.24), 'amarelo')
        L.caixa((0.15, 0.01, 0.1), (-0.08, -0.195, 0.29), 'vidro')
        L.caixa((0.07, 0.42, 0.07), (0.1, -0.33, 0.33), 'amarelo', rot=(28, 0, 0))            # lança
        L.caixa((0.06, 0.06, 0.3), (0.1, -0.52, 0.16), 'amarelo')                            # braço
        L.caixa((0.14, 0.1, 0.1), (0.1, -0.55, 0.08), 'metal_escuro')                         # caçamba

    # Britador no alto da estrutura, alimentado por cima pelo funil
    bx, by = 2.4, 2.3
    for dx in (-0.28, 0.28):
        for dy in (-0.28, 0.28):
            L.caixa((0.07, 0.07, 0.75), (bx + dx, by + dy, PISO), 'metal_escuro')
    L.caixa((0.66, 0.66, 0.06), (bx, by, PISO + 0.75), 'metal_escuro')
    L.caixa((0.48, 0.48, 0.36), (bx, by, PISO + 0.81), 'amarelo')
    L.cilindro(0.18, 0.28, (bx, by, PISO + 1.17), 'laranja', lados=4, r_topo=0.42)            # funil
    L.esfera(0.12, (bx + 0.05, by, PISO + 1.36), 'concreto_escuro', sub=0)
    # Peneira vibratória verde, inclinada
    px, py = 1.8, 1.5
    L.caixa((0.5, 0.7, 0.12), (px, py, PISO + 0.55), 'verde', rot=(-10, 0, 0))
    for dy in (-0.25, 0.25):
        L.caixa((0.05, 0.05, 0.55), (px, py + dy, PISO), 'metal_escuro')
    esteira((bx - 0.1, by - 0.3, PISO + 0.35), (px + 0.1, py + 0.3, PISO + 0.67))
    # Esteiras que levam às pilhas de brita, pedrisco e pó de pedra
    pilhas = ((2.5, 0.45, 0.45, 'concreto'), (1.35, -0.6, 0.5, 'pedra'), (2.35, -1.15, 0.5, 'concreto_escuro'))
    for (x, y, r, cor) in pilhas:
        L.cone(r, r * 0.95, (x, y, PISO), cor, lados=7)
    esteira((px + 0.15, py - 0.3, PISO + 0.3), (2.5, 0.7, PISO + 0.7), 'concreto')
    esteira((px - 0.15, py - 0.3, PISO + 0.3), (1.35, -0.35, PISO + 0.62), 'pedra')
    esteira((px + 0.1, py - 0.4, PISO + 0.25), (2.2, -0.9, PISO + 0.6), 'concreto_escuro')

    # Poeira (nuvens claras) e aspersores de água sobre as pilhas
    for (x, y, zz, r) in ((bx - 0.15, by - 0.1, 1.6, 0.2), (1.15, -1.95, 0.35, 0.18)):
        L.esfera(r, (x, y, PISO + zz), 'creme', escala=(1.3, 1.1, 0.8), sub=0)
    for (x, y) in ((1.7, 0.4), (2.85, -0.45)):
        L.cano((x, y, PISO), (x, y, PISO + 0.5), 0.02, 'cano', lados=4)
        L.cone(0.14, 0.14, (x, y, PISO + 0.47), 'agua', lados=5)

    # Caminhão basculante saindo carregado de brita
    A.caminhao((0.55, -2.0), giro=95, tipo='basculante', cor='parede', carga='concreto', cor_cacamba='laranja')

    # Escritório-contêiner e balança na entrada; lagoa de decantação da água de chuva
    L.caixa((0.9, 0.45, 0.42), (-0.85, -2.45, PISO), 'telhado_azul')
    L.caixa((0.95, 0.5, 0.04), (-0.85, -2.45, PISO + 0.42), 'parede')
    L.placa(0.16, 0.3, (-1.05, -2.675, PISO + 0.32), 'parede', 'frente')
    L.placa(0.3, 0.14, (-0.65, -2.675, PISO + 0.3), 'vidro', 'frente')
    L.caixa((1.3, 0.55, 0.025), (0.55, -2.55, PISO), 'concreto_escuro')
    L.caixa((1.2, 1.0, 0.06), (-2.25, -2.2, PISO), 'terra')
    L.caixa((1.05, 0.85, 0.07), (-2.25, -2.2, PISO), 'agua_suja')

    A.arvore((-2.7, -1.2, PISO), 0.6, 'verde')


L.principal(__file__, construir)
