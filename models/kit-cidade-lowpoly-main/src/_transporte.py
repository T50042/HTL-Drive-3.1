"""Peças comuns dos trilhos e dos modelos de transporte (src/ruas/trilho_*.py, passagem_nivel.py e
src/transporte/*.py). Domínio público (CC0 1.0).

Perfil do trilho (Blender, antes do giro de 180° da exportação), igual em todas as peças:
- Lastro de brita em dois degraus: |x| ≤ 0,40 de z 0 a 0,02 e |x| ≤ 0,30 de z 0,02 a 0,04.
- Dormentes de madeira: 0,56 × 0,07, de z 0,04 a 0,065, a cada 0,2 (meio passo nas pontas do tile).
- Dois trilhos de aço com o centro em |x| = 0,17 (bitola de 0,34), 0,035 de largura, de z 0,065 a 0,10.
Fica fora das pastas de categoria para gerar_todos.py e vitrine.py não o tratarem como modelo.
"""
import math

import lib as L
import lib_ruas as R

LASTRO = 0.40          # meia largura do degrau de baixo do lastro
LASTRO_TOPO = 0.30     # meia largura do degrau de cima
Z_LASTRO = 0.04
DORMENTE = (0.56, 0.07, 0.025)
PASSO = 0.2            # distância entre dormentes
TRILHO = 0.17          # meia bitola (centro de cada trilho)
LARG_TRILHO = 0.035
Z_TRILHO = Z_LASTRO + DORMENTE[2]          # 0.065: base do trilho
ALT_TRILHO = 0.035                         # topo do trilho em 0.10


def lastro_y(y0, y1, x=0.0):
    comp, cy = y1 - y0, (y0 + y1) / 2
    L.caixa((2 * LASTRO, comp, 0.02), (x, cy, 0), 'pedra')
    L.caixa((2 * LASTRO_TOPO, comp, 0.02), (x, cy, 0.02), 'concreto_escuro')


def trilhos_y(y0, y1, x=0.0):
    comp, cy = y1 - y0, (y0 + y1) / 2
    for s in (-1, 1):
        L.caixa((LARG_TRILHO, comp, ALT_TRILHO), (x + s * TRILHO, cy, Z_TRILHO), 'metal')


def dormentes_y(y0, y1, x=0.0, pular=None):
    """Dormentes a cada PASSO com meio passo nas pontas (y0 + 0.1, y0 + 0.3, ...); `pular(y)` omite alguns."""
    n = int(round((y1 - y0) / PASSO))
    for i in range(n):
        y = y0 + PASSO * (i + 0.5)
        if pular and pular(y):
            continue
        L.caixa(DORMENTE, (x, y, Z_LASTRO), 'madeira_escura')


def trilho_y(y0=-1.0, y1=1.0, x=0.0):
    """Trecho reto de via férrea ao longo de Y: lastro, dormentes e os dois trilhos."""
    lastro_y(y0, y1, x)
    dormentes_y(y0, y1, x)
    trilhos_y(y0, y1, x)


def trilho_arco(cx, cy, r, a0, a1, n=12, dormentes=8):
    """Via férrea em arco de raio `r` (eixo da via) com centro (cx, cy), de a0 a a1 graus."""
    R.anel(cx, cy, r - LASTRO, r + LASTRO, a0, a1, 0, 0.02, 'pedra', n=n)
    R.anel(cx, cy, r - LASTRO_TOPO, r + LASTRO_TOPO, a0, a1, 0.02, Z_LASTRO, 'concreto_escuro', n=n)
    for i in range(dormentes):
        a = math.radians(a0 + (a1 - a0) * (i + 0.5) / dormentes)
        L.caixa(DORMENTE, (cx + r * math.cos(a), cy + r * math.sin(a), Z_LASTRO), 'madeira_escura',
                rot=(0, 0, math.degrees(a)))
    for s in (-1, 1):
        rr = r + s * TRILHO
        R.anel(cx, cy, rr - LARG_TRILHO / 2, rr + LARG_TRILHO / 2, a0, a1, Z_TRILHO, Z_TRILHO + ALT_TRILHO,
               'metal', n=n)


def cancela(x, y, comp, rz, z=0.0, cor_poste='parede'):
    """Cancela abaixada: poste com contrapeso em (x, y) e braço listrado vermelho e branco de `comp` na direção rz
    (graus, 0 = +X)."""
    L.caixa((0.07, 0.07, 0.2), (x, y, z), cor_poste, chanfro=0.01)
    L.caixa((0.09, 0.09, 0.03), (x, y, z), 'escuro')
    c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    L.caixa((0.1, 0.05, 0.05), (x - c * 0.07, y - s * 0.07, z + 0.15), 'escuro', rot=(0, 0, rz))   # contrapeso
    n = 4
    seg = comp / n
    for i in range(n):
        d = seg * (i + 0.5) + 0.02
        L.caixa((seg, 0.03, 0.03), (x + c * d, y + s * d, z + 0.16), 'vermelho' if i % 2 == 0 else 'parede',
                rot=(0, 0, rz))


def sinal_ferroviario(x, y, rz=0.0, z=0.0):
    """Sinal de passagem de nível: poste, cruz de santo André branca e travessa com duas luzes vermelhas.
    A face fica para -Y girada de rz graus."""
    L.cilindro(0.025, 0.5, (x, y, z), 'metal_escuro', lados=6)
    L.cilindro(0.05, 0.02, (x, y, z), 'concreto_escuro', lados=6)
    c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    fx, fy = s * 0.03, -c * 0.03          # um pouco à frente do poste (para -Y girado)
    for ang in (35, -35):
        L.caixa((0.3, 0.015, 0.045), (x + fx, y + fy, z + 0.42), 'parede', rot=(0, ang, rz))
    L.caixa((0.22, 0.02, 0.03), (x + fx, y + fy, z + 0.27), 'escuro', rot=(0, 0, rz))
    for d in (-0.09, 0.09):
        L.cilindro(0.032, 0.02, (x + fx * 1.4 + c * d, y + fy * 1.4 + s * d, z + 0.26), 'vermelho', lados=6,
                   rot=(90, 0, rz))
        L.caixa((0.06, 0.012, 0.075), (x + c * d, y + s * d, z + 0.24), 'escuro', rot=(0, 0, rz))


def onibus(x, y, rz, cor='verde', comp=1.6, larg=0.46, z0=0.0):
    """Ônibus simplificado (poucos triângulos) com a frente para -Y girada de rz graus em torno de (x, y), com as
    rodas em z0: carroceria branca, faixa colorida, janelas contínuas, para-brisa e quatro rodas."""
    c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))

    def p(dx, dy):
        return (x + dx * c - dy * s, y + dx * s + dy * c)

    def bloco(tam, dx, dy, z, cor_):
        px, py = p(dx, dy)
        L.caixa(tam, (px, py, z + z0), cor_, rot=(0, 0, rz))

    bloco((larg, comp, 0.46), 0, 0, 0.07, 'parede')
    bloco((larg + 0.01, comp - 0.1, 0.06), 0, 0, 0.13, cor)                 # faixa
    bloco((larg + 0.012, comp - 0.3, 0.14), 0, 0.06, 0.33, 'vidro')          # janelas
    bloco((larg - 0.06, 0.012, 0.22), 0, -comp / 2 - 0.004, 0.27, 'vidro')   # para-brisa
    bloco((larg - 0.1, 0.014, 0.04), 0, -comp / 2 - 0.006, 0.49, 'escuro')   # letreiro (sem texto)
    bloco((0.26, 0.36, 0.05), 0, 0.25, 0.53, 'concreto')                     # ar-condicionado
    bloco((larg - 0.1, 0.012, 0.12), 0, comp / 2 + 0.004, 0.36, 'vidro_escuro')  # vidro traseiro
    for sx in (-1, 1):
        bloco((0.05, 0.012, 0.06), sx * (larg / 2 - 0.05), comp / 2 + 0.005, 0.15, 'vermelho')
    for yy in (-comp / 2 + 0.3, comp / 2 - 0.33):
        for sx in (-1, 1):
            px, py = p(sx * (larg / 2 - 0.02), yy)
            L.cilindro(0.085, 0.06, (px - c * 0.03, py - s * 0.03, z0 + 0.085), 'escuro', lados=6, rot=(0, 90, rz))
