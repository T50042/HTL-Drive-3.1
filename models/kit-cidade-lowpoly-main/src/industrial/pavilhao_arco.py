"""Pavilhão em Arco (2×2): pavilhão alto de telhado em arco verde com nervuras, portão frontal grande aberto
mostrando o interior escuro, lanternim no topo, contrafortes laterais, pátio com caminhão carregado de sacas e paletes."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402
import _industria as I  # noqa: E402


def construir():
    L.caixa((4.0, 4.0, 0.06), (0, 0, 0), 'grama', chanfro=0.02)
    piso = 0.06
    L.caixa((3.9, 1.55, 0.01), (0, -1.15, piso), 'concreto')                    # pátio de manobra
    for i in range(4):                                                            # vagas pintadas
        L.caixa((0.03, 0.5, 0.004), (-1.75 + i * 0.4, -1.55, piso + 0.01), 'parede')

    # Corpo: mureta baixa + arco alto (eixo do arco em Y, empena virada para a frente)
    gx, gy, w, d, h, sobe = -0.15, 0.55, 2.5, 2.3, 0.32, 1.05
    L.caixa((w, d, h), (gx, gy, piso), 'creme', chanfro=0.015)
    L.caixa((w + 0.02, d + 0.02, 0.08), (gx, gy, piso), 'concreto_escuro')        # barrado
    topo = piso + h
    fora = I.arco(w + 0.1, sobe + 0.05, n=8)
    dentro = [(x * 0.96, z * 0.93) for (x, z) in reversed(I.arco(w + 0.1, sobe + 0.05, n=8))]
    L.prisma(fora + dentro, d + 0.14, (gx, gy, topo), 'telhado_verde', eixo='Y')
    L.prisma(I.arco(w, sobe, n=8), 0.04, (gx, gy - d / 2 + 0.02, topo), 'creme', eixo='Y')   # tímpano da frente
    L.prisma(I.arco(w, sobe, n=8), 0.04, (gx, gy + d / 2 - 0.02, topo), 'creme', eixo='Y')   # tímpano do fundo
    # Nervuras do arco
    nerv_f = I.arco(w + 0.14, sobe + 0.08, n=8)
    nerv_d = [(x * 0.975, z * 0.95) for (x, z) in reversed(nerv_f)]
    for dy in (-0.55, 0.0, 0.55):
        L.prisma(nerv_f + nerv_d, 0.05, (gx, gy + dy, topo), 'verde_escuro', eixo='Y')
    # Lanternim (ventilação) na cumeeira
    L.caixa((0.28, d - 0.3, 0.1), (gx, gy, topo + sobe + 0.03), 'metal', chanfro=0.01)
    L.caixa((0.34, d - 0.24, 0.03), (gx, gy, topo + sobe + 0.13), 'verde_escuro')

    # Portão grande aberto: vão escuro, folha de enrolar recolhida no alto, moldura amarela
    frente = gy - d / 2
    L.placa(1.1, 0.88, (gx, frente, piso + 0.44), 'escuro', 'frente', espessura=0.04)
    L.cilindro(0.06, 1.2, (gx - 0.6, frente - 0.06, piso + 0.96), 'metal_escuro', lados=6, rot=(0, 90, 0))
    for sx in (-1, 1):
        L.caixa((0.06, 0.06, 0.9), (gx + sx * 0.58, frente - 0.03, piso), 'amarelo')
    L.caixa((0.6, 0.02, 0.01), (gx, frente - 0.05, piso + 0.002), 'amarelo')
    # Fita de janelas no tímpano e porta de pessoal
    L.janelas('frente', frente, topo + 0.72, gx - 0.6, gx + 0.6, 4, 0.2, 0.14)
    L.placa(0.16, 0.28, (gx + 0.95, frente, piso + 0.14), 'laranja', 'frente')
    L.janelas('tras', gy + d / 2, topo + 0.6, gx - 0.5, gx + 0.5, 3, 0.2, 0.14)          # fundo
    L.placa(0.5, 0.5, (gx + 0.6, gy + d / 2, piso + 0.25), 'metal_escuro', 'tras')
    # Lateral direita: contrafortes e janelas basculantes
    lado = gx + w / 2
    for i in range(4):
        L.caixa((0.08, 0.1, h + 0.06), (lado + 0.04, gy - d / 2 + 0.2 + i * (d - 0.4) / 3, piso), 'concreto_escuro')
    L.janelas('direita', lado, piso + 0.2, gy - 0.9, gy + 0.9, 3, 0.4, 0.12)

    # Caminhão carregado de sacas no pátio
    c, zc = I.caminhao(1.45, -1.0, piso, ang=0, cabine='vermelho', carga='carroceria', cor_carga='madeira')
    for ly in (0.12,):
        I.sacas(1.45, -1.0 + ly, piso + zc, n_x=3, n_y=2, camadas=1, cor='creme', tam=(0.1, 0.15, 0.07))
    # Paletes e sacas junto ao portão, carrinho hidráulico
    z = I.palete(-0.85, -0.65, piso)
    I.sacas(-0.85, -0.65, z, n_x=2, n_y=1, camadas=2)
    z = I.palete(0.55, -0.62, piso)
    I.sacas(0.55, -0.62, z, n_x=2, n_y=1, camadas=2, cor='lona_cinza')
    L.caixa((0.12, 0.3, 0.03), (0.15, -0.6, piso), 'laranja')
    L.cano((0.15, -0.77, piso + 0.03), (0.15, -0.84, piso + 0.25), 0.012, 'escuro', lados=4)
    # Verde: árvores no canto e arbustos atrás
    L.arvore((-1.7, -1.7, piso), 0.75, 'verde_escuro')
    L.arvore((-1.68, 0.4, piso), 0.65, 'verde')
    L.arvore((1.65, 1.6, piso), 0.7, 'verde')


L.principal(__file__, construir)
