"""Casas geminadas abandonadas (1×1): as duas casinhas coladas em estado precário, com reboco caído mostrando
o tijolo, buracos no telhado, janelas tapadas com tábuas, poste apagado, lixeira tombada, mato alto e entulho."""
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
    base.construir(desgaste='precario')


L.principal(__file__, construir)
