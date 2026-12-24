"""Casas geminadas verde e azul (1×1): as duas casinhas coladas em outra combinação, uma verde-clara de telha
escura e outra azul-clara de telha vermelha, com porta colorida, janela, jardinzinho e lixeira na calçada."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


# Carrega o script base pelo caminho (o base só gera o .glb quando é o script principal)
_caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casas_geminadas.py')
_spec = importlib.util.spec_from_file_location('residencial.casas_geminadas', _caminho)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)


def construir():
    base.construir(paredes=('parede_verde_clara', 'parede_azul_clara'), telhados=('telha_escura', 'telhado_vermelho'))


L.principal(__file__, construir)
