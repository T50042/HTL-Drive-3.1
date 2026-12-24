"""Casa simples pêssego (1×1): a casa térrea com varandinha em versão de paredes cor de pêssego e telhado de
telha de barro escura, porta de madeira, muro baixo com portão e quintal com árvore."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


# Carrega o script base pelo caminho (o base só gera o .glb quando é o script principal)
_caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casa_simples.py')
_spec = importlib.util.spec_from_file_location('residencial.casa_simples', _caminho)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)


def construir():
    base.construir(parede='parede_pessego', telhado='telha_escura')


L.principal(__file__, construir)
