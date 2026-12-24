"""Casas geminadas, conservação regular (1×1): as duas casinhas coladas, amarela-clara e rosa, com desgaste
leve: manchas de umidade na base das paredes, pintura desbotada em faixas e uma telha trocada em cada telhado."""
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
    base.construir(desgaste='regular')


L.principal(__file__, construir)
