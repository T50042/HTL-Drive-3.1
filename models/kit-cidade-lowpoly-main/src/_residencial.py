"""
Kit Cidade Low Poly - peças comuns dos modelos residenciais novos (telhado fino com oitão na cor da parede,
lambrequim, caixa d'água de polietileno, carro estacionado simples, palmeira). Auxiliar, não é modelo (o `_`
no início faz os geradores ignorarem). Domínio público (CC0 1.0).
"""
import math
import os
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L  # noqa: E402



def casa_telhado(larg, prof, z_parede, alt, pos, parede, telha, beiral=0.1, eixo='X', esp=0.035, oitao=True):
    """
    Telhado de duas águas FINO (chapa com espessura `esp`, beiral à mostra) sobre um volume de larg × prof cujo
    topo da parede está em z_parede, com o oitão (triângulo do sótão) na cor `parede`. A cumeeira fica a
    z_parede + alt (aprox.). pos = (cx, cy). eixo = direção da cumeeira. Devolve z da base do telhado (zr) e o
    meio-vão p (prof/2 + beiral no eixo X), para encaixar lucarnas.
    """
    cx, cy = pos
    vao = prof if eixo == 'X' else larg
    comp = larg if eixo == 'X' else prof
    p = vao / 2 + beiral
    zr = z_parede + esp - beiral * alt / p
    perfil = [(-p, 0), (0, alt), (p, 0), (p, -esp), (0, alt - esp), (-p, -esp)]
    L.prisma(perfil, comp + 2 * beiral, (cx, cy, zr), telha, eixo=eixo)
    if oitao:
        hg = zr + alt - esp - z_parede - 0.004
        L.prisma([(-vao / 2, 0), (vao / 2, 0), (0, hg)], comp, (cx, cy, z_parede), parede, eixo=eixo)
    return zr, p


def altura_agua(u, zr, alt, p):
    """Altura da face de cima de uma água de `casa_telhado` à distância |u| da cumeeira (no vão)."""
    return zr + alt * (1 - abs(u) / p)


def lambrequim(p0, p1, n, fundo, plano, cor='parede', eixo='Y', esp=0.015, faixa=0.025):
    """
    Lambrequim (renda de madeira do beiral): faixa com `n` dentes pontudos pendurados, de p0 a p1 (pontos
    (u, z) no plano da fachada). eixo 'Y': fachada da frente/trás, u = x, o recorte fica em y = plano;
    eixo 'X': fachada lateral, u = y, em x = plano.
    """
    (u0, z0), (u1, z1) = p0, p1
    pts = [(u0, z0), (u1, z1)]
    for i in range(n, -1, -1):
        t = i / n
        u, z = u0 + (u1 - u0) * t, z0 + (z1 - z0) * t - faixa
        pts.append((u, z))
        if i > 0:
            tm = (i - 0.5) / n
            pts.append((u0 + (u1 - u0) * tm, z0 + (z1 - z0) * tm - faixa - fundo))
    if eixo == 'Y':
        return L.prisma(pts, esp, (0, plano, 0), cor, eixo='Y')
    return L.prisma(pts, esp, (plano, 0, 0), cor, eixo='X')


def caixa_dagua(pos, r=0.11, h=0.13, cor='caixa_dagua_azul'):
    """Caixa d'água de polietileno: corpo levemente cônico e tampa rasa."""
    x, y, z = pos
    L.cilindro(r * 0.88, h, (x, y, z), cor, lados=8, r_topo=r)
    L.cilindro(r * 1.04, 0.025, (x, y, z + h), cor, lados=8, r_topo=r * 0.55)


def carro(pos, cor, rot=0, comp=0.86, larg=0.42):
    """Carro estacionado bem simples (carroceria, cabine de vidro, teto e rodas escuras como faixas)."""
    x, y, z = pos
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def em(dx, dy):
        return (x + dx * c - dy * s, y + dx * s + dy * c, z)

    L.caixa((larg, comp, 0.14), em(0, 0)[:2] + (z + 0.05,), cor, rot=(0, 0, rot))
    for dy in (-comp * 0.3, comp * 0.3):                                    # rodas (faixa escura por eixo)
        L.caixa((larg + 0.02, comp * 0.2, 0.08), em(0, dy)[:2] + (z,), 'escuro', rot=(0, 0, rot))
    L.caixa((larg - 0.06, comp * 0.5, 0.11), em(0, comp * 0.05)[:2] + (z + 0.19,), 'vidro', rot=(0, 0, rot))
    L.caixa((larg - 0.05, comp * 0.42, 0.025), em(0, comp * 0.06)[:2] + (z + 0.3,), cor, rot=(0, 0, rot))


def palmeira(pos, alt=0.9, cor='verde'):
    """Palmeira: tronco fino levemente inclinado e cinco folhas compridas caindo para os lados."""
    x, y, z = pos
    topo = (x + 0.05, y, z + alt)
    L.cano((x, y, z), topo, 0.035, 'madeira', lados=5)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        L.caixa((0.34, 0.09, 0.02), (topo[0] + 0.15 * math.cos(a), topo[1] + 0.15 * math.sin(a), topo[2] - 0.05),
                cor, rot=(0, 22, math.degrees(a)))
    L.esfera(0.05, (topo[0], topo[1], topo[2]), 'verde_escuro')


def viga(face, plano, a, b, larg=0.035, esp=0.014, cor='madeira_escura'):
    """
    Viga (ou ripa) colada numa fachada, de a até b, pontos (u, z) no plano dela: enxaimel, mata-juntas,
    corrimão. face: 'frente' (-Y), 'tras' (+Y), 'direita' (+X) ou 'esquerda' (-X); u = x ou y.
    """
    (u0, z0), (u1, z1) = a, b
    d = math.hypot(u1 - u0, z1 - z0) or 1.0
    pu, pz = -(z1 - z0) / d * larg / 2, (u1 - u0) / d * larg / 2
    perfil = [(u0 - pu, z0 - pz), (u1 - pu, z1 - pz), (u1 + pu, z1 + pz), (u0 + pu, z0 + pz)]
    sinal = -1 if face in ('frente', 'esquerda') else 1
    c = plano + sinal * esp / 2
    if face in ('frente', 'tras'):
        return L.prisma(perfil, esp, (0, c, 0), cor, eixo='Y')
    return L.prisma(perfil, esp, (c, 0, 0), cor, eixo='X')


def plano(pontos, cor, normal=(0, 0, 1), nome='plano'):
    """Polígono de uma face só (2 triângulos num retângulo): faixas de vaga, pisos pintados, vidros finos."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(p) for p in pontos])
    f.normal_update()
    if f.normal.dot(Vector(normal)) < 0:
        f.normal_flip()
    return L._objeto(bm, cor, nome)


def chao(x0, x1, y0, y1, z, cor):
    """Retângulo deitado (virado para cima) de x0..x1, y0..y1 na altura z."""
    return plano([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], cor)


def painel_frente(x0, x1, y, z0, z1, cor):
    """Retângulo em pé virado para a frente (-Y): guarda-corpo de vidro fino, faixa de fachada."""
    return plano([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], cor, normal=(0, -1, 0))
