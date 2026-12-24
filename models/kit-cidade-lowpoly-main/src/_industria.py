"""Peças comuns dos modelos industriais novos (galpões, pavilhões, olaria, serraria, canteiro de obras...).

Caminhão, carro, palete, sacas, pilhas de tijolo e faixas de chapa ondulada, todos posicionáveis e giráveis em Z.
Fica fora das pastas de categoria para gerar_todos.py e vitrine.py não o tratarem como modelo.
Domínio público (CC0 1.0).
"""
import math

import lib as L


def _giro(ang, lx, ly):
    a = math.radians(ang)
    c, s = math.cos(a), math.sin(a)
    return lx * c - ly * s, lx * s + ly * c


class Local:
    """Sistema local girado em Z (ang em graus) com origem em (x, y, z); frente local = -Y."""

    def __init__(self, x, y, z, ang=0):
        self.x, self.y, self.z, self.ang = x, y, z, ang

    def p(self, lx, ly, lz=0.0):
        gx, gy = _giro(self.ang, lx, ly)
        return (self.x + gx, self.y + gy, self.z + lz)

    def caixa(self, tam, lpos, cor, chanfro=0.0, rx=0):
        return L.caixa(tam, self.p(*lpos), cor, chanfro=chanfro, rot=(rx, 0, self.ang))

    def roda(self, lx, ly, r=0.07, larg=0.05):
        """Roda com eixo em X local; lx = face externa da roda (sinal indica o lado)."""
        base = lx - larg if lx > 0 else lx
        return L.cilindro(r, larg, self.p(base, ly, r), 'escuro', lados=8, rot=(0, 90, self.ang))


def caminhao(x, y, z, ang=0, cabine='telhado_azul', carga='bau', cor_carga='parede'):
    """Caminhão médio (≈0,42 × 1,15) de frente para -Y local. carga: 'bau', 'carroceria' ou 'cacamba'.
    Devolve (sistema local, z do piso da carga) para pôr coisas em cima."""
    c = Local(x, y, z, ang)
    for ly in (-0.36, 0.22, 0.38):
        for lx in (-0.23, 0.23):
            c.roda(lx, ly)
    c.caixa((0.3, 0.95, 0.05), (0, -0.02, 0.07), 'escuro')                     # chassi
    c.caixa((0.4, 0.3, 0.3), (0, -0.42, 0.07), cabine, chanfro=0.02)
    c.caixa((0.34, 0.02, 0.11), (0, -0.575, 0.24), 'vidro_escuro')
    c.caixa((0.36, 0.02, 0.04), (0, -0.575, 0.09), 'metal_escuro')             # para-choque
    piso = 0.12
    if carga == 'bau':
        c.caixa((0.42, 0.74, 0.4), (0, 0.13, piso), cor_carga, chanfro=0.015)
        c.caixa((0.43, 0.5, 0.05), (0, 0.13, piso + 0.28), 'laranja')
        return c, piso + 0.4
    if carga == 'cacamba':
        c.caixa((0.42, 0.7, 0.2), (0, 0.14, piso), cor_carga, chanfro=0.015)
        c.caixa((0.34, 0.6, 0.01), (0, 0.14, piso + 0.2), 'escuro')
        return c, piso + 0.05
    c.caixa((0.42, 0.74, 0.03), (0, 0.13, piso), cor_carga)                      # carroceria de madeira
    for lx in (-0.2, 0.2):
        c.caixa((0.02, 0.74, 0.1), (lx, 0.13, piso + 0.03), cor_carga)
    c.caixa((0.42, 0.02, 0.1), (0, 0.49, piso + 0.03), cor_carga)
    c.caixa((0.42, 0.02, 0.16), (0, -0.23, piso + 0.03), cor_carga)
    return c, piso + 0.03


def carro(x, y, z, ang=0, cor='vermelho'):
    """Carro de passeio (≈0,36 × 0,7) de frente para -Y local."""
    c = Local(x, y, z, ang)
    for ly in (-0.2, 0.2):
        for lx in (-0.19, 0.19):
            c.roda(lx, ly, r=0.055, larg=0.04)
    c.caixa((0.36, 0.7, 0.12), (0, 0, 0.05), cor, chanfro=0.02)
    c.caixa((0.31, 0.36, 0.1), (0, 0.04, 0.17), 'vidro_escuro', chanfro=0.015)


def palete(x, y, z, larg=0.28, prof=0.28, ang=0):
    L.caixa((larg, prof, 0.04), (x, y, z), 'madeira', rot=(0, 0, ang))
    return z + 0.04


def sacas(x, y, z, n_x=2, n_y=2, camadas=2, cor='creme', ang=0, tam=(0.11, 0.17, 0.065)):
    """Pilha de sacas (cada saca uma caixa achatada), camadas alternando um pouco a posição."""
    c = Local(x, y, z, ang)
    sx, sy, sz = tam
    for k in range(camadas):
        d = 0.012 if k % 2 else -0.012
        for i in range(n_x):
            for j in range(n_y):
                lx = (i - (n_x - 1) / 2) * (sx + 0.01) + d
                ly = (j - (n_y - 1) / 2) * (sy + 0.01)
                c.caixa((sx, sy, sz), (lx, ly, k * sz), cor)
    return z + camadas * sz


def tijolos(x, y, z, larg, prof, alt, cor='telhado_vermelho', ang=0, vaos=1):
    """Pilha de tijolos/blocos: blocos com uma fresta entre eles (lê como pilha arrumada)."""
    c = Local(x, y, z, ang)
    n = vaos + 1
    w = (larg - 0.015 * vaos) / n
    for i in range(n):
        lx = -larg / 2 + w / 2 + i * (w + 0.015)
        c.caixa((w, prof, alt), (lx, 0, 0), cor)


def faixas(face, plano, z0, alt, de, ate, n, cor='metal_escuro', larg=0.025, esp=0.012):
    """n frisos verticais (chapa ondulada) numa fachada: face 'frente'/'tras' ao longo de X, 'direita'/'esquerda' em Y."""
    for i in range(n):
        c = de + (ate - de) * (i + 0.5) / n
        if face in ('frente', 'tras'):
            dy = -esp / 2 if face == 'frente' else esp / 2
            L.caixa((larg, esp, alt), (c, plano + dy, z0), cor)
        else:
            dx = esp / 2 if face == 'direita' else -esp / 2
            L.caixa((esp, larg, alt), (plano + dx, c, z0), cor)


def arco(larg, sobe, n=8, base=0.0):
    """Pontos (u, v) de meia elipse de -larg/2 a +larg/2, subindo `sobe` (perfil de telhado em arco)."""
    return [(-(larg / 2) * math.cos(math.pi * i / n), base + sobe * math.sin(math.pi * i / n)) for i in range(n + 1)]
