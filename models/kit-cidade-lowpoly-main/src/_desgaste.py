"""
Kit Cidade Low Poly - estado de conservação (desgaste) em cor chapada. Auxiliar, não é modelo (o `_` no
início faz os geradores ignorarem). Domínio público (CC0 1.0).

Os scripts de construção que aceitam `desgaste=None|'regular'|'precario'` chamam estas funções depois de montar
cada volume. Com `nivel=None` nada é criado, então o modelo padrão continua idêntico. As manchas são "decalques":
polígonos de uma face só (2 a 5 triângulos), de cor chapada, colados alguns milímetros por fora das fachadas e
das águas do telhado (sem textura, sem UV); tábuas, ripas, mato e entulho são peças de verdade.

- regular (desgaste leve): manchas escuras de umidade na base das paredes, pintura desbotada em faixas que
  escorrem do beiral e uma telha trocada (mais clara) no telhado;
- precario (abandono): tudo do regular, mais forte, e ainda reboco caído mostrando o tijolo, buracos escuros no
  telhado com as ripas à mostra, janela tapada com tábuas, mato alto e entulho no lote e portão caído.

As posições saem de um `random.Random(semente)`: a mesma semente dá sempre o mesmo modelo.
"""
import math
import os
import random
import sys

import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib as L  # noqa: E402

NIVEIS = (None, 'regular', 'precario')


# afastamento de cada camada (as janelas e portas do kit saem 0,03 a 0,045 da parede e ficam na frente)
_E_UMIDADE, _E_DESBOTADA, _E_REBOCO, _E_TIJOLO, _E_JUNTA = 0.004, 0.003, 0.006, 0.009, 0.012


def _hex(rgb):
    return '#' + ''.join(f'{max(0, min(255, round(c))):02x}' for c in rgb)


def _mistura(cor, alvo, t, sufixo):
    """Registra na PALETA (setdefault) a cor `cor` misturada com `alvo` (#rrggbb) na proporção t."""
    nome = f'{cor}_{sufixo}'
    if nome not in L.PALETA:
        a = L.PALETA[cor].lstrip('#')
        b = alvo.lstrip('#')
        ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]
        cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
        L.PALETA.setdefault(nome, _hex([x + (y - x) * t for x, y in zip(ca, cb)]))
    return nome


def desbotada(cor):
    """Versão desbotada (mais acinzentada) de uma cor de parede: `<cor>_desbotada`."""
    return _mistura(cor, '#bdb8aa', 0.55, 'desbotada')


def telha_nova(cor):
    """Telha trocada, mais clara que o telhado velho: `<cor>_nova`."""
    return _mistura(cor, '#f2b07a', 0.45, 'nova')


def poligono(pontos, cor, normal, nome='desgaste'):
    """Polígono de uma face só (pontos 3D na ordem do contorno), virado para `normal`."""
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pontos]
    f = bm.faces.new(vs)
    f.normal_update()
    if f.normal.dot(Vector(normal)) < 0:
        f.normal_flip()
    return L._objeto(bm, cor, nome)


_NORMAIS = {'frente': (0, -1, 0), 'tras': (0, 1, 0), 'direita': (1, 0, 0), 'esquerda': (-1, 0, 0)}


def decal(face, plano, pontos, cor, esp):
    """Decalque na fachada: `pontos` = contorno [(u, z), ...]; u = x na frente/trás e y nas laterais."""
    n = _NORMAIS[face]
    if face in ('frente', 'tras'):
        y = plano + n[1] * esp
        p3 = [(u, y, z) for (u, z) in pontos]
    else:
        x = plano + n[0] * esp
        p3 = [(x, u, z) for (u, z) in pontos]
    return poligono(p3, cor, n)


def _mancha(rng, u, zc, w, h, irreg=0.25):
    """Contorno irregular de seis pontas em volta de (u, zc), largura w e altura h."""
    pts = []
    for k in range(6):
        a = 2 * math.pi * (k + rng.uniform(-0.2, 0.2)) / 6
        r = 1 - rng.uniform(0, irreg)
        pts.append((u + w / 2 * r * math.cos(a), zc + h / 2 * r * math.sin(a)))
    return pts


def _face(face, centro, larg, prof):
    """Plano da fachada e intervalo (u0, u1) ao longo dela."""
    cx, cy = centro
    if face == 'frente':
        return cy - prof / 2, cx - larg / 2, cx + larg / 2
    if face == 'tras':
        return cy + prof / 2, cx - larg / 2, cx + larg / 2
    if face == 'direita':
        return cx + larg / 2, cy - prof / 2, cy + prof / 2
    return cx - larg / 2, cy - prof / 2, cy + prof / 2


def _livre(r, vaos, folga=0.025):
    u0, u1, z0, z1 = r
    for (a0, a1, b0, b1) in vaos:
        if u0 < a1 + folga and u1 > a0 - folga and z0 < b1 + folga and z1 > b0 - folga:
            return False
    return True


def reboco_caido(face, plano, u, zc, larg, alt, rng=None):
    """Buraco no reboco mostrando o tijolo: borda de reboco cru, miolo de tijolo e uma junta."""
    rng = rng or random.Random(0)
    decal(face, plano, _mancha(rng, u, zc, larg + 0.04, alt + 0.035, 0.15), 'reboco', _E_REBOCO)
    decal(face, plano, _mancha(rng, u, zc, larg, alt, 0.2), 'tijolo', _E_TIJOLO)
    a, b = u - larg * 0.33, u + larg * 0.33                    # uma junta torta entre as fiadas
    decal(face, plano, [(a, zc - 0.006), (b, zc - 0.002), (b, zc + 0.008), (a, zc + 0.004)], 'reboco', _E_JUNTA)


def paredes(nivel, centro, larg, prof, z0, alt, cor, faces=('frente', 'direita', 'tras', 'esquerda'),
            vaos=None, semente=0, base=0.05, reboco=2, faixas=2, umidade=True, tam=1.0):
    """
    Desgaste das fachadas de um volume retangular (centro x/y, larg em X, prof em Y, de z0 até z0 + alt).
    `cor` = cor da parede (a desbotada é derivada dela). `vaos` = {face: [(u0, u1, z0, z1), ...]}: portas e
    janelas (com moldura) onde o reboco caído não deve cair. `base` = altura do rodapé (a umidade sobe dele).
    `reboco` = buracos de reboco por face no precário (número ou {face: número}; 1 nas faces omitidas).
    `faixas` = faixas desbotadas por face. `tam` = escala das manchas (prédios altos pedem mais que 1).
    """
    if not nivel:
        return
    vaos = vaos or {}
    forte = nivel == 'precario'
    cor_d = desbotada(cor)
    for face in faces:
        rng = random.Random(f'{semente}-{face}')
        plano, a, b = _face(face, centro, larg, prof)
        a, b = a + 0.03, b - 0.03
        comp = b - a
        if comp <= 0.1:
            continue
        # Umidade subindo do rodapé: faixa de borda superior serrilhada
        if umidade:
            h = 0.09 if forte else 0.05
            zb = z0 + base
            n = max(3, int(comp / 0.12))
            topo = []
            for i in range(n + 1):
                u = a + comp * i / n
                topo.append((u, zb + h * rng.uniform(0.6, 1.0 if i % 2 else 2.0)))
            decal(face, plano, [(a, zb), (b, zb)] + list(reversed(topo)), 'umidade', _E_UMIDADE)
        # Pintura desbotada em faixas que escorrem do beiral (ponta irregular embaixo)
        for _ in range(faixas):
            w = rng.uniform(0.07, 0.15) * tam
            u = rng.uniform(a + w / 2, b - w / 2)
            hh = alt * rng.uniform(0.35, 0.7 if forte else 0.55)
            zt = z0 + alt - 0.01
            decal(face, plano, [(u - w / 2, zt), (u - w / 2, zt - hh * 0.8), (u - w * 0.1, zt - hh),
                                (u + w / 2, zt - hh * 0.7), (u + w / 2, zt)], cor_d, _E_DESBOTADA)
        # Reboco caído (só no precário)
        if forte:
            feitos = 0
            n = reboco.get(face, 1) if isinstance(reboco, dict) else reboco
            for k in range(60):
                if feitos >= n:
                    break
                f = tam if k < 30 else 0.65              # sem lugar: tenta manchas menores
                w, hh = rng.uniform(0.12, 0.22) * f, rng.uniform(0.08, 0.14) * f
                u = rng.uniform(a + w / 2 + 0.02, b - w / 2 - 0.02)
                zc = rng.uniform(z0 + base + 0.06 + hh / 2, z0 + alt - 0.04 - hh / 2)
                if _livre((u - w / 2, u + w / 2, zc - hh / 2, zc + hh / 2), vaos.get(face, [])):
                    reboco_caido(face, plano, u, zc, w, hh, rng)
                    feitos += 1


def _agua(lado, larg, prof, alt, pos, beiral, eixo):
    """Função (u, s, esp) → ponto 3D sobre uma água de `L.telhado`, mais a normal dela.
    u ao longo da cumeeira; s = distância ao longo da rampa a partir do beiral."""
    x, y, z = pos
    p = (prof if eixo == 'X' else larg) / 2 + beiral
    rampa = math.hypot(p, alt)
    nh, nz = alt / rampa, p / rampa

    def ponto(u, s, esp):
        t = s / rampa
        h = lado * p * (1 - t)
        if eixo == 'X':
            return (x + u, y + h + lado * nh * esp, z + alt * t + nz * esp)
        return (x + h + lado * nh * esp, y + u, z + alt * t + nz * esp)

    normal = (0, lado * nh, nz) if eixo == 'X' else (lado * nh, 0, nz)
    return ponto, normal, rampa


def telhado(nivel, larg, prof, alt, pos, cor, beiral=0.12, eixo='X', semente=0, buracos=2):
    """
    Desgaste de um telhado de duas águas feito com `L.telhado` (mesmos larg, prof, alt, pos, beiral, eixo).
    Regular: uma telha trocada, mais clara, na água que aparece de frente (a da frente no eixo X, a da direita
    no eixo Y). Precário: `buracos` buracos escuros com as ripas à mostra nessa água, um na de trás e telhas
    trocadas nas duas.
    """
    if not nivel:
        return
    rng = random.Random(f'{semente}-telhado')
    comp = (larg if eixo == 'X' else prof) + 2 * beiral
    frente = -1 if eixo == 'X' else 1
    nova = telha_nova(cor)

    def retangulo(ponto, u, s, w, d, esp):
        return [ponto(u - w / 2, s - d / 2, esp), ponto(u + w / 2, s - d / 2, esp),
                ponto(u + w / 2, s + d / 2, esp), ponto(u - w / 2, s + d / 2, esp)]

    def u_livre(w):
        return rng.uniform(-comp / 2 + w / 2 + 0.08, comp / 2 - w / 2 - 0.08)

    ponto, normal, rampa = _agua(frente, larg, prof, alt, pos, beiral, eixo)
    poligono(retangulo(ponto, u_livre(0.12), rampa * rng.uniform(0.3, 0.7), 0.12, 0.1, 0.006), nova, normal)
    if nivel != 'precario':
        return
    for i in range(buracos + 1):
        lado = frente if i < buracos else -frente
        ponto, normal, rampa = _agua(lado, larg, prof, alt, pos, beiral, eixo)
        w, d = rng.uniform(0.17, 0.25), rng.uniform(0.14, 0.2)
        if i < buracos:
            u = -comp / 2 + 0.1 + (i + 0.5) * (comp - 0.2) / buracos + rng.uniform(-0.05, 0.05)
        else:
            u = u_livre(w)
            poligono(retangulo(ponto, u_livre(0.12), rampa * 0.3, 0.12, 0.1, 0.006), nova, normal)
        s = rampa * rng.uniform(0.35, 0.65)
        contorno = _mancha(rng, u, s, w, d, 0.3)
        poligono([ponto(a, b, 0.006) for (a, b) in contorno], 'buraco', normal)
        for k in (-1, 1):                       # ripas atravessando o buraco
            ss = s + k * d * 0.22
            a0, a1 = u - w / 2 - 0.02, u + w / 2 + 0.02
            p0, p1 = ponto(a0, ss, 0.012), ponto(a1, ss, 0.012)
            L.cano(p0, p1, 0.011, 'madeira', lados=4)


def janela_tapada(face, plano, u, zc, larg, alt, semente=0, tabuas=3):
    """Janela tapada com tábuas tortas pregadas por fora (cobre vidro e moldura). larg/alt = vão com moldura."""
    rng = random.Random(f'{semente}-tabuas')
    off = 0.065
    for i in range(tabuas):
        z = zc - alt / 2 + (i + 0.5) * alt / tabuas - 0.025
        ang = rng.uniform(-9, 9)
        if face in ('frente', 'tras'):
            y = plano - off if face == 'frente' else plano + off
            L.caixa((larg + 0.07, 0.02, 0.05), (u + rng.uniform(-0.015, 0.015), y, z), 'madeira_gasta',
                    rot=(0, ang, 0))
        else:
            x = plano + off if face == 'direita' else plano - off
            L.caixa((0.02, larg + 0.07, 0.05), (x, u + rng.uniform(-0.015, 0.015), z), 'madeira_gasta',
                    rot=(ang, 0, 0))


def mato(pos, alt=0.25, semente=0):
    """Touceira de mato alto: quatro folhas pontudas (verdes e palha), abertas para os lados."""
    rng = random.Random(f'{semente}-mato-{pos}')
    x, y, z = pos
    for k, cor in enumerate(('verde_escuro', 'cana_seca', 'verde', 'verde_escuro')):
        a = 2 * math.pi * k / 4 + rng.uniform(-0.5, 0.5)
        h = alt * rng.uniform(0.65, 1.05)
        incl = rng.uniform(10, 22)
        L.cilindro(0.04, h, (x + 0.03 * math.cos(a), y + 0.03 * math.sin(a), z), cor, lados=3, r_topo=0,
                   rot=(0, incl, math.degrees(a)))


def entulho(pos, escala=1.0, semente=0):
    """Montinho de entulho: pedaços de tijolo, bloco de concreto e uma tábua quebrada."""
    rng = random.Random(f'{semente}-entulho-{pos}')
    x, y, z = pos
    s = escala
    pecas = (((0.14, 0.1, 0.05), 'tijolo'), ((0.1, 0.08, 0.06), 'concreto'),
             ((0.08, 0.07, 0.05), 'tijolo'), ((0.2, 0.04, 0.02), 'madeira_gasta'))
    for i, (tam, cor) in enumerate(pecas):
        dx, dy = rng.uniform(-0.06, 0.06) * s, rng.uniform(-0.05, 0.05) * s
        dz = 0.03 * s if i >= 2 else 0
        L.caixa(tuple(c * s for c in tam), (x + dx, y + dy, z + dz), cor,
                rot=(rng.uniform(-12, 12), rng.uniform(-12, 12), rng.uniform(0, 180)))


def portao_caido(pos, larg, alt, rot_z=0, cor='metal_escuro'):
    """Portão caído no chão (deitado, com uma ponta levantada sobre um caco)."""
    x, y, z = pos
    L.caixa((larg, alt, 0.02), (x, y, z + 0.005), cor, rot=(6, 0, rot_z))
    L.caixa((larg * 0.9, 0.015, 0.03), (x, y, z + 0.02), cor, rot=(6, 0, rot_z))
