"""Peças comuns do comércio de cidade pequena e dos anexos de lote (src/comercial, src/anexos).

Porta de enrolar, toldo listrado, caixote de feira, guarda-sol, espreguiçadeira, escada de degraus e borda de
piscina em polígono. Fica fora das pastas de categoria para gerar_todos.py e vitrine.py não o tratarem como modelo.
"""
import math

import bmesh

import lib as L



def porta_enrolar(x, y, z, larg, alt, cor='metal', face='frente', aberta=0.0):
    """
    Porta de enrolar metálica numa fachada: chapa com frisos horizontais e a caixa do rolo em cima.
    (x, y) = ponto no plano da fachada, z = chão; aberta = fração aberta (0 fechada, 1 toda aberta),
    o vão aberto mostra o interior escuro.
    """
    lado = face in ('direita', 'esquerda')
    fechado = alt * (1 - aberta)
    if aberta > 0:
        L.placa(larg, alt, (x, y, z + alt / 2), 'escuro', face, espessura=0.02)
    if fechado > 0.02:
        L.placa(larg, fechado, (x, y, z + alt - fechado / 2), cor, face, espessura=0.03)
        n = max(1, int(fechado / 0.09))
        for i in range(n):
            zz = z + alt - fechado * (i + 0.6) / (n + 0.2)
            L.placa(larg, 0.008, (x, y, zz), 'metal_escuro', face, espessura=0.036)
    # caixa do rolo
    d = 0.03
    if lado:
        s = 1 if face == 'direita' else -1
        L.caixa((0.05, larg + 0.04, 0.05), (x + s * d, y, z + alt), 'metal_escuro')
    else:
        s = -1 if face == 'frente' else 1
        L.caixa((larg + 0.04, 0.05, 0.05), (x, y + s * d, z + alt), 'metal_escuro')


def toldo(x0, x1, y, z, prof=0.3, cores=('vermelho', 'parede'), listras=7, incl=-20):
    """Toldo listrado na frente (-Y) de uma fachada no plano y, da largura x0..x1, com a borda alta em z."""
    w = (x1 - x0) / listras
    for i in range(listras):
        L.caixa((w, prof + 0.02, 0.02), (x0 + w * (i + 0.5), y - prof / 2 + 0.01, z), cores[i % len(cores)],
                rot=(incl, 0, 0))


def caixote(x, y, z, cor, larg=0.14, prof=0.1, alt=0.06, rot=0):
    """Caixote de madeira de feira com o monte de fruta ou verdura por cima (uma caixa de cor)."""
    L.caixa((larg, prof, alt), (x, y, z), 'madeira', rot=(0, 0, rot))
    L.caixa((larg - 0.03, prof - 0.03, 0.03), (x, y, z + alt), cor, rot=(0, 0, rot))


def guarda_sol(x, y, z, r=0.28, alt=0.5, cor='vermelho', haste='parede', lados=8):
    """Guarda-sol: haste fina e copa cônica baixa com ponteira."""
    L.cilindro(0.012, alt, (x, y, z), haste, lados=4)
    L.cilindro(r, 0.02, (x, y, z + alt - 0.04), cor, lados=lados, r_topo=r * 0.92)
    L.cone(r * 0.92, 0.1, (x, y, z + alt - 0.02), cor, lados=lados)
    L.cilindro(0.015, 0.03, (x, y, z + alt + 0.07), haste, lados=4)


def espreguicadeira(x, y, z, cor='parede', rot=0):
    """Espreguiçadeira de piscina: estrado baixo com encosto inclinado (comprimento ao longo de Y, encosto em +Y)."""
    a = math.radians(rot)
    c, s = math.cos(a), math.sin(a)

    def p(dx, dy, dz=0.0):
        return (x + dx * c - dy * s, y + dx * s + dy * c, z + dz)

    L.caixa((0.15, 0.24, 0.02), p(0, -0.04, 0.05), cor, rot=(0, 0, rot))
    L.caixa((0.15, 0.13, 0.02), p(0, 0.12, 0.05), cor, rot=(28, 0, rot))
    for dx in (-0.06, 0.06):
        for dy in (-0.14, 0.06):
            L.caixa((0.015, 0.015, 0.05), p(dx, dy), 'metal_escuro', rot=(0, 0, rot))


def escada(x, y0, y1, z0, z1, larg, cor='concreto', degraus=6):
    """
    Escada de degraus subindo ao longo de +Y, de (y0, z0) até (y1, z1), centrada em x (perfil serrilhado
    extrudado em X, com a parte de baixo inclinada).
    """
    n = degraus
    dy = (y1 - y0) / n
    dz = (z1 - z0) / n
    pts = [(y0, z0)]
    for i in range(n):
        pts.append((y0 + i * dy, z0 + (i + 1) * dz))
        pts.append((y0 + (i + 1) * dy, z0 + (i + 1) * dz))
    pts.append((y1, z1 - dz * 1.5))
    pts.append((y0 + dy * 1.5, z0))
    # tira pontos repetidos (o primeiro degrau começa em y0)
    limpo = []
    for p in pts:
        if not limpo or (abs(p[0] - limpo[-1][0]) > 1e-6 or abs(p[1] - limpo[-1][1]) > 1e-6):
            limpo.append(p)
    return L.prisma(limpo, larg, (x, 0, 0), cor, eixo='X')


def poligono_z(pts, z0, alt, cor, nome='poligono'):
    """Prisma de um polígono em planta (x, y), da altura z0 até z0 + alt."""
    return L.prisma(pts, alt, (0, 0, z0), cor, eixo='Z', nome=nome)


def borda_poligono(ext, inn, z0, alt, cor, nome='borda'):
    """
    Borda (anel) entre dois polígonos em planta com o mesmo número de pontos (ext por fora, inn por dentro):
    faces de cima, de fora e de dentro. Serve para borda de pedra de piscina de formato livre.
    """
    bm = bmesh.new()
    n = len(ext)
    eb = [bm.verts.new((px, py, z0)) for px, py in ext]
    et = [bm.verts.new((px, py, z0 + alt)) for px, py in ext]
    ib = [bm.verts.new((px, py, z0)) for px, py in inn]
    it = [bm.verts.new((px, py, z0 + alt)) for px, py in inn]
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((eb[k], eb[j], et[j], et[k]))
        bm.faces.new((it[k], it[j], ib[j], ib[k]))
        bm.faces.new((et[k], et[j], it[j], it[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return L._objeto(bm, cor, nome)


def deslocar(pts, d):
    """Desloca um polígono convexo-ou-quase em planta para fora (d > 0) ou para dentro, pelos vértices."""
    n = len(pts)
    saida = []
    for k in range(n):
        ax, ay = pts[k - 1]
        bx, by = pts[k]
        cx, cy = pts[(k + 1) % n]
        # normais das duas arestas (polígono anti-horário: normal para fora = (dy, -dx))
        n1 = (by - ay, -(bx - ax))
        n2 = (cy - by, -(cx - bx))
        l1 = math.hypot(*n1) or 1
        l2 = math.hypot(*n2) or 1
        mx, my = n1[0] / l1 + n2[0] / l2, n1[1] / l1 + n2[1] / l2
        lm = math.hypot(mx, my) or 1
        mx, my = mx / lm, my / lm
        cosm = (n1[0] / l1) * mx + (n1[1] / l1) * my
        f = d / max(cosm, 0.35)
        saida.append((bx + mx * f, by + my * f))
    return saida
