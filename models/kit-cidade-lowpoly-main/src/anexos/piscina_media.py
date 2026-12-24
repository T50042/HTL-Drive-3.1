"""Piscina média: piscina de 30 a 70 m² em formato de rim facetado com borda de pedra, gramado em volta,
calçada de pedra com duas espreguiçadeiras, ducha, escadinha de inox e vasos de plantas."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _comercio as C  # noqa: E402

# Contorno da água em planta (anti-horário), formato de rim com a reentrância nos fundos (+Y)
RIM = [(-0.47, -0.04), (-0.4, -0.22), (-0.22, -0.31), (0.04, -0.31), (0.28, -0.27), (0.44, -0.14), (0.48, 0.05),
       (0.41, 0.22), (0.24, 0.29), (0.09, 0.18), (-0.08, 0.15), (-0.23, 0.26), (-0.39, 0.2)]


def construir():
    L.caixa((1.5, 1.18, 0.03), (0, -0.05, 0), 'grama', chanfro=0.01)
    z = 0.03
    L.caixa((1.4, 0.3, 0.01), (0, -0.44, z), 'pedra')                  # calçada da frente
    ox, oy = -0.08, 0.1                                               # centro da piscina
    agua = [(x + ox, y + oy) for x, y in RIM]
    borda = C.deslocar(agua, 0.055)
    C.poligono_z(agua, 0.0, z + 0.02, 'agua', nome='agua')
    C.poligono_z([(x * 0.55 + ox * 0.45 + 0.12, y * 0.55 + oy * 0.45) for x, y in agua], 0.0, z + 0.021,
                 'agua_funda', nome='funda')
    C.borda_poligono(borda, agua, 0.0, z + 0.035, 'pedra', nome='borda')
    # Escadinha na borda da direita e ducha
    for dy in (-0.05, 0.05):
        L.cano((0.38, 0.12 + dy, z + 0.035), (0.44, 0.12 + dy, z + 0.14), 0.008, 'metal', lados=4)
        L.cano((0.38, 0.12 + dy, z + 0.035), (0.34, 0.12 + dy, z), 0.008, 'metal', lados=4)
    L.cilindro(0.012, 0.38, (0.62, 0.38, z), 'metal', lados=4)
    L.caixa((0.07, 0.02, 0.015), (0.6, 0.38, z + 0.36), 'metal')
    L.cilindro(0.06, 0.01, (0.62, 0.38, z), 'pedra', lados=6)
    # Espreguiçadeiras na calçada da frente (viradas para a piscina) e guarda-sol pequeno
    C.espreguicadeira(-0.35, -0.42, z + 0.01, 'parede', rot=180)
    C.espreguicadeira(-0.1, -0.42, z + 0.01, 'parede', rot=180)
    L.cilindro(0.06, 0.12, (0.15, -0.42, z + 0.01), 'parede', lados=8)                  # mesinha
    L.cilindro(0.08, 0.012, (0.15, -0.42, z + 0.13), 'parede', lados=8)
    C.guarda_sol(0.15, -0.42, z + 0.01, r=0.22, alt=0.46, cor='telhado_azul')
    # Toalha, boia e plantas
    L.caixa((0.1, 0.16, 0.004), (0.4, -0.4, z + 0.01), 'flor_rosa')
    L.anel(0.05, 0.025, 0.02, (0.05, 0.05, z), 'amarelo', lados=8)
    for (x, y, r) in ((-0.66, 0.38, 0.1), (0.66, -0.06, 0.08), (-0.66, -0.12, 0.07)):
        L.arbusto((x, y, z), r, 'verde' if r > 0.08 else 'verde_escuro')
    L.cilindro(0.05, 0.08, (0.62, -0.42, z + 0.01), 'telhado_vermelho', lados=6)
    L.arbusto((0.62, -0.42, z + 0.09), 0.07, 'folha')


L.principal(__file__, construir)
