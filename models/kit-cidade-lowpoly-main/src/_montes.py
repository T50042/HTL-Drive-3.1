"""Kit Cidade Low Poly - montes de material a granel (carvão, bagaço, cavaco) apoiados no piso. CC0 1.0.

Cúpula facetada com os vértices de cima levemente deslocados (pilha irregular), base plana em z = pos[2]:
nada fica abaixo do piso, ao contrário das esferas achatadas afundadas que os modelos usavam antes.
"""
import math
import random

import lib as L


def monte(raio_x, raio_y, alt, pos, cor, lados=9, aneis=3, semente=1, giro=0.0):
    """Monte de raio_x × raio_y e altura alt, base em pos (x, y, z do piso). Facetado e um pouco irregular."""
    ob = L.cupula(1.0, (0, 0, 0), cor, lados=lados, aneis=aneis, nome='monte')
    rnd = random.Random(semente)
    for v in ob.data.vertices:
        if v.co.z > 1e-4:  # a base fica plana e inteira no piso
            v.co.x += rnd.uniform(-0.09, 0.09)
            v.co.y += rnd.uniform(-0.09, 0.09)
            v.co.z *= rnd.uniform(0.85, 1.1)
    ob.scale = (raio_x, raio_y, alt)
    ob.rotation_euler = (0, 0, math.radians(giro))
    ob.location = pos
    return ob
