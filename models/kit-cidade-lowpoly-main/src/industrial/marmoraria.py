"""Marmoraria (2×2): pátio de pedra com pórtico rolante amarelo sobre trilhos erguendo um bloco, blocos de granito de
várias cores empilhados, chapas polidas encostadas em cavaletes, caminhão com bloco e galpão de corte com a máquina de ponte."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def cavalete(x, y, z, comp, chapas):
    """Cavalete em A (ao longo de X) com chapas encostadas dos dois lados; chapas = lista de (lado, cor)."""
    L.prisma([(-0.12, 0), (0.12, 0), (0, 0.42)], comp, (x, y, z), 'metal_escuro', eixo='X')
    cont = {-1: 0, 1: 0}
    for (lado, cor) in chapas:
        k = cont[lado]
        cont[lado] += 1
        dy = lado * (0.13 + 0.03 * k)
        L.caixa((comp - 0.06 * k, 0.02, 0.46 - 0.03 * k), (x, y + dy, z), cor, rot=(-lado * 14, 0, 0))


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'concreto', chanfro=0.02)
    piso = 0.06
    L.caixa((2.1, 3.9, 0.01), (0.85, 0.0, piso), 'piso')                        # pátio do pórtico
    p = piso + 0.01

    # Galpão de corte (fundo à esquerda): paredes de bloco, frente aberta, telhado de uma água
    gx, gy, gw, gd, gh = -1.05, 1.1, 1.7, 1.4, 0.75
    L.caixa((gw, 0.08, gh + 0.25), (gx, gy + gd / 2 - 0.04, p), 'concreto', chanfro=0.01)
    L.caixa((0.08, gd, gh), (gx - gw / 2 + 0.04, gy, p), 'concreto', chanfro=0.01)
    L.caixa((0.08, gd, gh), (gx + gw / 2 - 0.04, gy, p), 'concreto', chanfro=0.01)
    for sx in (-1, 1):
        L.prisma([(-gd / 2, 0), (gd / 2, 0), (gd / 2, 0.25)], 0.08, (gx + sx * (gw / 2 - 0.04), gy, p + gh), 'concreto',
                 eixo='X')
    L.caixa((gw + 0.15, gd + 0.25, 0.03), (gx, gy - 0.03, p + gh + 0.11), 'telhado_azul', rot=(10, 0, 0))
    L.caixa((gw - 0.16, gd - 0.1, 0.01), (gx, gy, p), 'concreto_escuro')
    L.janelas('direita', gx + gw / 2, p + 0.55, gy - 0.4, gy + 0.4, 2, 0.3, 0.12)
    L.janelas('tras', gy + gd / 2, p + 0.72, gx - 0.6, gx + 0.6, 3, 0.3, 0.12)
    # Máquina de corte em ponte, com chapa na mesa
    L.caixa((0.9, 0.55, 0.18), (gx, gy + 0.05, p), 'metal_escuro')
    L.caixa((0.8, 0.5, 0.03), (gx, gy + 0.05, p + 0.18), 'escuro')
    for sx in (-1, 1):
        L.caixa((0.08, 0.08, 0.5), (gx + sx * 0.48, gy + 0.05, p), 'telhado_azul')
    L.caixa((1.04, 0.1, 0.08), (gx, gy + 0.05, p + 0.5), 'telhado_azul')
    L.caixa((0.14, 0.14, 0.16), (gx + 0.1, gy + 0.05, p + 0.34), 'laranja')
    L.cilindro(0.08, 0.02, (gx + 0.1, gy - 0.02, p + 0.25), 'metal', lados=8, rot=(90, 0, 0))

    # Trilhos e pórtico rolante amarelo atravessando o pátio
    for x in (0.0, 1.75):
        L.caixa((0.05, 3.7, 0.025), (x, 0.0, p), 'metal_escuro')
    py, ph = -0.15, 1.35
    for x in (0.0, 1.75):
        L.caixa((0.12, 0.7, 0.1), (x, py, p + 0.025), 'amarelo')                       # truque das rodas
        for dy in (-0.28, 0.28):
            L.cano((x, py + dy, p + 0.12), (x, py, p + ph), 0.04, 'amarelo', lados=4)
    L.caixa((1.95, 0.16, 0.16), (0.875, py, p + ph), 'amarelo', chanfro=0.01)
    L.caixa((0.22, 0.26, 0.14), (1.05, py, p + ph - 0.1), 'laranja')                    # carro do guincho
    L.caixa((0.1, 0.1, 0.08), (1.05, py, p + ph + 0.16), 'escuro')                      # cabine de comando
    L.cano((1.05, py, p + ph - 0.1), (1.05, py, p + 0.7), 0.012, 'escuro', lados=4)
    L.caixa((0.3, 0.04, 0.03), (1.05, py, p + 0.68), 'escuro')
    L.caixa((0.5, 0.32, 0.3), (1.05, py, p + 0.38), 'escuro', chanfro=0.01)              # bloco suspenso

    # Blocos de granito empilhados (cores de pedra do Espírito Santo)
    blocos = [((0.6, 0.95), 'pedra', 0), ((1.2, 0.95), 'terra', 0), ((0.9, 0.95), 'creme', 1),
              ((0.6, 1.55), 'verde_garrafa', 0), ((1.2, 1.55), 'concreto_escuro', 0), ((0.6, 1.55), 'escuro', 1),
              ((1.2, 1.55), 'marrom', 1)]
    for ((x, y), cor, nivel) in blocos:
        L.caixa((0.5, 0.42, 0.34), (x, y, p + nivel * 0.34), cor, chanfro=0.015)
    # Cavaletes com chapas polidas
    cavalete(-1.2, -0.25, p, 0.9, [(-1, 'escuro'), (-1, 'pedra'), (1, 'verde_garrafa'), (1, 'creme')])
    cavalete(-1.2, -1.15, p, 0.9, [(-1, 'telhado_vermelho'), (-1, 'parede'), (1, 'concreto_escuro'), (1, 'terra')])
    # Caminhão com bloco na carroceria
    c, z = I.caminhao(0.85, -1.25, p, ang=0, cabine='telhado_azul', carga='carroceria', cor_carga='madeira_escura')
    L.caixa((0.36, 0.5, 0.26), (0.85, -1.1, p + z), 'pedra', chanfro=0.01)
    # Verde
    L.arvore((-1.75, -1.75, piso), 0.65, 'verde')
    L.arbusto((-0.2, -1.8, piso), 0.12)


L.principal(__file__, construir)
