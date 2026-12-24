"""Peças comuns de infraestrutura (torres e pórticos treliçados) usadas por energia/ e agua/.

Fica fora das pastas de categoria para gerar_todos.py e vitrine.py não o tratarem como modelo.
"""
import lib as L


def trelica(x, y, z0, z1, b0, b1, segs, cor='metal_escuro', r=0.022, rd=0.012, faces='fdte',
            cores=None, aneis=False, lados_m=4):
    """Torre treliçada de base quadrada que afina para cima: quatro montantes e um zigue-zague por face.

    (x, y) = centro; z0..z1 = altura; b0/b1 = meia largura na base/no topo; segs = número de painéis;
    faces = letras das faces com diagonais (f=frente -Y, t=trás +Y, d=direita +X, e=esquerda -X);
    cores = lista de cores por painel (faixas vermelho/branco de torre de telecom), senão `cor`.
    Barata: montantes de 4 lados e diagonais de 3 lados.
    """
    def meia(t):
        return b0 + (b1 - b0) * t

    def canto(sx, sy, t):
        h = meia(t)
        return (x + sx * h, y + sy * h, z0 + (z1 - z0) * t)

    if not cores:  # montantes inteiros (são retos): menos triângulos
        for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            L.cano(canto(sx, sy, 0), canto(sx, sy, 1), r, cor, lados=lados_m)
    for i in range(segs):
        ta, tb = i / segs, (i + 1) / segs
        c = cores[i % len(cores)] if cores else cor
        if cores:
            for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                L.cano(canto(sx, sy, ta), canto(sx, sy, tb), r, c, lados=lados_m)
        sobe = i % 2 == 0
        diag = {
            'f': ((-1, -1), (1, -1)), 't': ((1, 1), (-1, 1)),
            'd': ((1, -1), (1, 1)), 'e': ((-1, 1), (-1, -1)),
        }
        for f in faces:
            a, b = diag[f]
            if not sobe:
                a, b = b, a
            L.cano(canto(*a, ta), canto(*b, tb), rd, c, lados=3)
        if aneis and i > 0:
            for f in faces:
                a, b = diag[f]
                L.cano(canto(*a, ta), canto(*b, ta), rd, c, lados=3)


def esfera_uv(r, pos, cor, gomos=10, aneis=6, nome='esfera'):
    """Esfera de meridianos e paralelos (lê mais redonda que a icoesfera com poucos triângulos)."""
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=gomos, v_segments=aneis, radius=r)
    return L._objeto(bm, cor, nome=nome, local=pos)


def isolador(pos, n=3, r=0.045, passo=0.05, cor='parede', descendo=True, lados=5):
    """Cadeia de discos de isolador (pendurada para baixo a partir de pos, ou de pé para cima)."""
    x, y, z = pos
    s = -1 if descendo else 1
    for i in range(n):
        zz = z + s * (i + 1) * passo - (r * 0.5 if descendo else 0)
        L.cilindro(r, r * 0.45, (x, y, zz), cor, lados=lados)
    L.cano((x, y, z), (x, y, z + s * n * passo), r * 0.35, cor, lados=4)
    return (x, y, z + s * (n * passo + 0.01))
